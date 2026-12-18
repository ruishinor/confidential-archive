"""Snapshot-series acquisition prototype for Samvev (research only, not wired into the Samvev pipeline).

What it adds to Samvev's pipeline/core/fetch.py (which caches one download per path with SHA-256 provenance):
  * repeated polling of a source over time, kept as an append-only JSON Lines log;
  * no request at all while the last answer is still fresh (Expires or Cache-Control max-age);
  * conditional requests (If-None-Match / If-Modified-Since) once it is stale;
  * content-addressed storage, so an identical body is stored once even if the server sends 200;
  * normalisation of each stored body into a shared observation record (see ../14-recommended-architecture.md).

Standard library only. Usage:
  python3 -I snapshot_series.py STORE_DIR [--cycles N] [--wait SECONDS] [--ignore-freshness]
"""
from __future__ import annotations

import argparse, email.utils, gzip, hashlib, json, os, ssl, time, urllib.error, urllib.request
from datetime import datetime, timezone

UA = "independent-research/0.1"
CAFILE = os.environ.get("SSL_CERT_FILE") or ("/root/.ccr/ca-bundle.crt" if os.path.exists("/root/.ccr/ca-bundle.crt") else None)
CTX = ssl.create_default_context(cafile=CAFILE)
TODAY = datetime.now(timezone.utc).strftime("%Y/%m-%d")

SOURCES = [
    {"id": "hvakosterstrommen_no1", "url": f"https://www.hvakosterstrommen.no/api/v1/prices/{TODAY}_NO1.json",
     "licence": "Free to use with attribution to hvakosterstrommen.no (data from ENTSO-E, exchange rate Norges Bank)", "parser": "prices"},
    {"id": "nve_reservoirs", "url": "https://biapi.nve.no/magasinstatistikk/api/Magasinstatistikk/HentOffentligDataSisteUke",
     "licence": "NLOD 2.0, NVE", "parser": "reservoirs"},
    {"id": "met_alerts", "url": "https://api.met.no/weatherapi/metalerts/2.0/current.json",
     "licence": "CC BY 4.0, MET Norway", "parser": "alerts"},
    {"id": "gbfs_oslo_status", "url": "https://gbfs.urbansharing.com/oslobysykkel.no/station_status.json",
     "headers": {"Client-Identifier": "independent-research"}, "licence": "NLOD 2.0, Oslo Bysykkel / Urban Sharing", "parser": "gbfs"},
]

now = lambda: time.time()
iso = lambda t: datetime.fromtimestamp(t, timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")


def fresh_until(headers: dict, received: float) -> float | None:
    """When the answer stops being fresh: Cache-Control max-age (minus Age) wins over Expires."""
    cc = headers.get("cache-control", "")
    for part in cc.split(","):
        part = part.strip()
        if part.startswith("max-age="):
            try:
                return received + int(part[8:]) - int(headers.get("age", "0") or 0)
            except ValueError:
                pass
    if "no-cache" in cc or "no-store" in cc:
        return None
    exp = headers.get("expires")
    if exp:
        try:
            return email.utils.parsedate_to_datetime(exp).timestamp()
        except (TypeError, ValueError):
            return None
    return None


def poll(src: dict, state: dict, store: str, ignore_freshness: bool) -> dict:
    st = state.setdefault(src["id"], {})
    t = now()
    if not ignore_freshness and st.get("fresh_until") and t < st["fresh_until"]:
        return {"source": src["id"], "at": iso(t), "outcome": "skipped-fresh", "fresh_until": iso(st["fresh_until"])}
    h = {"User-Agent": UA, "Accept-Encoding": "gzip", **src.get("headers", {})}
    if st.get("etag"):
        h["If-None-Match"] = st["etag"]
    if st.get("last_modified"):
        h["If-Modified-Since"] = st["last_modified"]
    req = urllib.request.Request(src["url"], headers=h)
    for attempt in range(4):
        try:
            with urllib.request.urlopen(req, context=CTX, timeout=40) as r:
                raw = r.read()
                hdr = {k.lower(): v for k, v in r.headers.items()}
                body = gzip.decompress(raw) if hdr.get("content-encoding") == "gzip" else raw
                status = r.status
            break
        except urllib.error.HTTPError as e:
            if e.code == 304:
                hdr = {k.lower(): v for k, v in e.headers.items()}
                st["fresh_until"] = fresh_until(hdr, now())
                return {"source": src["id"], "at": iso(t), "outcome": "not-modified-304", "wire_bytes": 0}
            if e.code in (429, 500, 502, 503, 504) and attempt < 3:
                time.sleep(2 ** attempt + (hash(src["id"]) % 1000) / 1000)  # backoff with a little spread
                continue
            return {"source": src["id"], "at": iso(t), "outcome": f"http-{e.code}"}
        except urllib.error.URLError as e:
            if attempt < 3:
                time.sleep(2 ** attempt)
                continue
            return {"source": src["id"], "at": iso(t), "outcome": "network-error", "detail": str(e.reason)[:120]}
    sha = hashlib.sha256(body).hexdigest()
    st.update(etag=hdr.get("etag"), last_modified=hdr.get("last-modified"), fresh_until=fresh_until(hdr, now()))
    rec = {"source": src["id"], "at": iso(t), "status": status, "wire_bytes": len(raw), "bytes": len(body), "sha256": sha,
           "etag": hdr.get("etag"), "last_modified": hdr.get("last-modified")}
    if sha == st.get("sha256"):
        rec["outcome"] = "unchanged-200"  # the server sent the same body again; nothing new stored
        return rec
    blob = os.path.join(store, "blobs", sha[:2], sha + ".json.gz")
    os.makedirs(os.path.dirname(blob), exist_ok=True)
    if not os.path.exists(blob):
        with gzip.open(blob, "wb") as f:
            f.write(body)
    st["sha256"] = sha
    rec["outcome"] = "changed-stored"
    obs = normalise(src, json.loads(body), rec)
    with open(os.path.join(store, "observations.jsonl"), "a", encoding="utf-8") as f:
        for o in obs:
            f.write(json.dumps(o, ensure_ascii=False) + "\n")
    rec["observations"] = len(obs)
    return rec


def envelope(src, rec, **kw):
    base = {"schema": "samvev-observation/0-draft", "source_id": src["id"], "retrieved_at": rec["at"],
            "provenance": {"url": src["url"], "sha256": rec["sha256"], "licence": src["licence"]}}
    base.update(kw)
    return base


def normalise(src: dict, data, rec: dict) -> list[dict]:
    p = src["parser"]
    out = []
    if p == "prices":
        for row in data:
            out.append(envelope(src, rec, place={"kind": "price_zone", "id": "NO1"}, phenomenon="day_ahead_price",
                                value=row["NOK_per_kWh"], unit="NOK/kWh", status="published",
                                valid_from=row["time_start"], valid_to=row["time_end"], note="excl. VAT and grid fees"))
    elif p == "reservoirs":
        for row in data:
            if row.get("omrType") != "EL":
                continue
            out.append(envelope(src, rec, place={"kind": "price_zone", "id": f"NO{row['omrnr']}"}, phenomenon="reservoir_filling",
                                value=round(row["fyllingsgrad"], 4), unit="ratio", status="published",
                                valid_from=row["dato_Id"], period=f"{row['iso_aar']}-W{row['iso_uke']:02d}",
                                capacity_twh=row["kapasitet_TWh"]))
    elif p == "alerts":
        for f in data.get("features", []):
            pr = f["properties"]
            coords = [c for ring in _rings(f["geometry"]) for c in ring]
            bbox = [min(c[0] for c in coords), min(c[1] for c in coords), max(c[0] for c in coords), max(c[1] for c in coords)] if coords else None
            out.append(envelope(src, rec, place={"kind": "area", "name": pr.get("area"), "bbox": bbox}, phenomenon=pr.get("event"),
                                value=pr.get("awareness_level"), unit="awareness level", status="warning",
                                valid_from=(f.get("when") or {}).get("interval", [None])[0], valid_to=(f.get("when") or {}).get("interval", [None, None])[-1],
                                ref=pr.get("id")))
    elif p == "gbfs":
        t = data.get("last_updated")
        bikes = sum(s.get("num_bikes_available", 0) for s in data["data"]["stations"])
        out.append(envelope(src, rec, place={"kind": "city_system", "id": "oslobysykkel.no"}, phenomenon="bikes_available_total",
                            value=bikes, unit="bikes", status="observed", observed_at=iso(t) if t else None,
                            stations=len(data["data"]["stations"])))
    return out


def _rings(g):
    if g["type"] == "Polygon":
        return g["coordinates"]
    if g["type"] == "MultiPolygon":
        return [r for poly in g["coordinates"] for r in poly]
    return []


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("store")
    ap.add_argument("--cycles", type=int, default=3)
    ap.add_argument("--wait", type=float, default=20)
    ap.add_argument("--ignore-freshness", action="store_true", help="always send a (conditional) request")
    a = ap.parse_args()
    os.makedirs(a.store, exist_ok=True)
    sp = os.path.join(a.store, "state.json")
    state = json.load(open(sp)) if os.path.exists(sp) else {}
    log = open(os.path.join(a.store, "acquisition-log.jsonl"), "a", encoding="utf-8")
    for c in range(a.cycles):
        for src in SOURCES:
            rec = poll(src, state, a.store, a.ignore_freshness)
            rec["cycle"] = c
            log.write(json.dumps(rec) + "\n")
            print(json.dumps(rec))
            time.sleep(1)
        json.dump(state, open(sp, "w"), indent=1)
        if c < a.cycles - 1:
            time.sleep(a.wait)


if __name__ == "__main__":
    main()
