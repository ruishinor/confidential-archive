# 04 — Architecture and data flow

The diagram below marks each part with how it is known: **V** verified, **D** documented by RundtNorge, **I** inferred. The Mermaid source is in `diagrams/rundtnorge-data-flow.mmd`.

```text
 UPSTREAM (server pulls or is pushed to)             SERVER, Oslo  [D E008]                       BROWSER / DESKTOP APP
 ------------------------------------------          ----------------------------------          -------------------------------
 Entur vehicles (push?) [I]  ─┐                       Source adapters, one per source [I]          web-api.js  [V]
 Ruter timetable + delays    ─┤                       │  normalise to one object model [V shape]    ├─ EventSource api/stream [V]
 Kystverket/BarentsWatch AIS ─┤                       ▼                                             │   hello · feed · status · clock
 adsb.fi ADS-B (permission)  ─┼──── polling / push ─► In-memory live state [I strong] ──SSE fan-out──┤   seq gaps → GET api/init [V]
 Avinor flight XML           ─┤                       │  ├─ codec: handles + deltas [V comment]     ├─ POST api/svc/* lookups [V]
 Vegvesen DATEX (roads,      ─┤                       │  ├─ status per source [V]                   ├─ GET api/replay/* [V]
   weather, cameras list)    ─┤                       │  └─ 30 s snapshots ─► hourly RNR1 files   │
 MET alerts, forecasts       ─┤                       │       on disk, 90 days [V index, I disk]    store.js: dead reckoning,
 NVE / varsom, NOAA, GBFS,   ─┤                       │                                             glide, staleness [V]
 Sodir, hvakosterstrommen,   ─┤                       └─ forwards lookups to Entur, Kartverket,     render.js: deck.gl overlay [V]
 NVE power, Statnett         ─┘                          MET (no user identifiers) [D]              map.js: MapLibre [V]
                                                                                                        │
 DIRECT TO BROWSER (CSP allow-list) [V E005]                                                            │
 Kartverket WMTS raster · Mapterhorn DEM · RainViewer radar · Vegvesen camera images/HLS ·  ◄───────────┘
 Planespotters photos · Wikimedia images

 Cloudflare in front of everything from rundtnorge.no [V E004]; API responses not cached at the edge [V E023]
```

## Boundaries

| Boundary | Where it sits | Basis |
| --- | --- | --- |
| Front end / back end | `window.nlApi` interface; same functions answered by Electron main process or the web server | V (`web-api.js`) |
| Ingestion / normalisation | Server; browser receives already normalised objects (one shape per kind) | V shapes, I placement |
| Live state / distribution | Server memory → SSE to all viewers; one upstream fetch serves every viewer | D (E008), V (protocol) |
| History | Server snapshots every 30 s to hourly binary files; desktop app records locally | V |
| On-demand lookups | Server proxy to Entur, Kartverket, MET | D, V |
| Heavy imagery and tiles | Straight from providers to the browser | V (CSP) |
| User preferences | Browser storage only | D, V |

## Plausible server layouts

| Option | Fits the evidence because | Against |
| --- | --- | --- |
| A. One Node.js process: adapters, state, codec, SSE, archive writer, static files | Hobby project, one server, shared code with Electron, in-memory snapshot, hourly files | Single point of failure; the high-demand banner suggests limits were reached |
| B. Ingest process(es) plus a fan-out process connected by a message bus | Would explain separate status per source | No evidence of extra components; more than a hobby project needs |
| C. Serverless or edge fan-out | — | SSE with in-memory sequence numbers and `api/init` points to a stateful process; Cloudflare reports DYNAMIC |

Option A is the most likely. The difference does not affect what Samvev should do (see `14-recommended-architecture.md`).

## Why the design works for RundtNorge

1. **One fetch, many viewers.** Upstream load does not grow with the audience; only outbound bandwidth does.
2. **Small deltas plus client motion.** Sparse position reports look smooth because the client carries objects forward and glides them.
3. **Recovery is simple.** Any doubt (gap, unknown handle, tab back from background) means "take a fresh snapshot".
4. **History is a by-product.** The same in-memory state is sampled every 30 s, so replay costs about 6.8 MB of disk per hour and no extra upstream requests.
5. **Heavy assets bypass the server.** Tiles and images go straight from providers, so the server carries only compact JSON.
