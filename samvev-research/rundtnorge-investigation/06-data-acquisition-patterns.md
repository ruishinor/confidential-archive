# 06 — Data acquisition patterns

Samvev today downloads each source once per build, caches it with URL, SHA-256, size and retrieval time (`pipeline/core/fetch.py`), retries with backoff, and can queue blocked requests for a browser relay. That suits annual statistics. It has no way to collect a source repeatedly over time, and it does not use conditional requests (E041).

RundtNorge shows the other end: one always-on server that polls or subscribes to every source and fans the result out (E008, E011). Samvev does not need that to gain most of the value. The patterns below are ordered from the simplest to the most demanding.

## Patterns

| ID | Pattern | When to use | How | Example sources | Fit for Samvev |
| --- | --- | --- | --- | --- | --- |
| P1 | Fetch on publication schedule | Data published at known times | Poll after the stated time; stop once the new file exists | Day-ahead prices (next day's file appears after the auction), NVE reservoirs (payload gives `neste_Publiseringsdato`), Sodir monthly production | High. Cheapest way to keep slow series current |
| P2 | Freshness-aware conditional polling | Sources with `Expires`, `max-age`, `ETag` or `Last-Modified` | Skip the request while fresh; then send `If-None-Match` / `If-Modified-Since`; treat 304 as "no change" | MET (Expires, 304), hvakosterstrommen (ETag, 304), NOAA (ETag, 304), GBFS (ETag, 304), Kartverket tiles (ETag, 304) | High. Prototype `prototypes/snapshot_series.py` cut requests by a third in a short run (E039) |
| P3 | Content-addressed archive with append-only log | Any repeated acquisition | Store each distinct body once under its SHA-256; log every attempt (time, status, hash, validators) | All of the above; NVE sends no validators but identical bodies are stored once | High. Extends the existing manifest idea to time series |
| P4 | Normalise into one observation record | Mixing sources in one view or one time line | Parse each stored body into records with place, phenomenon, value, unit, valid interval, status and provenance | Prototype covers prices, reservoirs, MET alerts and GBFS | High. Basis of the observation layer in `14-recommended-architecture.md` |
| P5 | Semantic reduction for fast feeds | Sources that change every poll | Keep the aggregate you need (hourly mean, daily count, punctuality share), not each body | GBFS changes every 15 s; vehicle feeds change every second | High for any transport indicator |
| P6 | Bounded bulk extraction | Large static datasets | Download once, extract only the needed area, lines or dates, record hashes | Entur NeTEx/GTFS (SL-03 hit a 64 MiB limit), NVDB, N50 | Already used by Samvev; reuse for O07 |
| P7 | Spatially bounded queries | On-demand detail for a place | Query by bounding box or point at user request, through a server proxy | Entur vehicles by bbox, MET point forecast, Entur departures | Low for a static site. Needs a server; keep for later |
| P8 | Push subscription with snapshot and resync | Live positions for many viewers | Subscribe once, keep state in memory, stream sequence-numbered deltas, resync on gaps | Entur vehicle subscriptions; RundtNorge's own stream | Low. Only if Samvev ever runs a live server (not recommended now) |
| P9 | Server-held credentials | Sources needing registration | Keep tokens on the acquisition side only; publish derived files | BarentsWatch AIS, Vegvesen DATEX, ENTSO-E token, MET Frost client ID | Required by Samvev's rules: no secrets in browser code or URLs |
| P10 | Relay fallback | Hosts blocked in a build environment | Existing `tools/relay.js` and `relay-ingest` | All | Existing; keep |

## Cross-cutting rules

| Topic | Rule | Seen in |
| --- | --- | --- |
| Stable identifiers | Use the provider's own ID (CAP identifier, NSR stop place, MMSI, NVE region number, price zone code) plus a source prefix | RundtNorge `o:RUT:ServiceJourney:…`, `s:<mmsi>`, `p:<hex>` |
| Time | Store UTC with the provider's original string kept; display in local time. Record three times: when it was true (`valid_from`/`valid_to` or `observed_at`), when the provider published it, when it was retrieved | hvakosterstrommen uses `+01:00` offsets; Avinor uses `Z`; NVE gives dates without time zone |
| Units | Normalise once at the record level and keep the unit string (NOK/kWh, ratio, m/s, awareness level) | Prototype records |
| Coordinates | Keep WGS 84 in records; project to Samvev's LAEA frame at build time with `pyproj` or in the browser with `lonLatToMap` | `web/js/util/geo.js` |
| Out-of-order data | Drop a record older than the one held for the same object | RundtNorge drops older timestamps |
| Stale data | Record age; show it; after a set limit change the style and say why | RundtNorge fades after 3 min with a sentence |
| Outages | Log failures per attempt; publish coverage and gaps in each series manifest; never fill a gap silently | Prototype log; RundtNorge status messages |
| Retry | Exponential backoff with a random spread; do not retry 403/407 policy denials | `fetch.py` already skips 403/407; RundtNorge spreads reconnects over 5–30 s |
| Schema change | Keep raw bodies for a while so records can be rebuilt; version the record schema | Prototype `schema: samvev-observation/0-draft` |
| Provenance | URL, SHA-256, licence and attribution on every derived file | Existing Samvev manifests |
| Politeness | Identify the client (`User-Agent`, `ET-Client-Name`, `Client-Identifier`), respect rate limits and `robots.txt` | MET, Entur and Urban Sharing ask for this |

## Recommended order for Samvev

1. P1 + P2 + P3 + P4 as one small acquisition module next to `pipeline/core/fetch.py`, run by a scheduled job.
2. P5 for any transport indicator.
3. P6 for timetable-based accessibility.
4. P7 and P8 only if the owner decides Samvev should have a live server. Nothing in this research shows that is needed for Samvev's purpose.
