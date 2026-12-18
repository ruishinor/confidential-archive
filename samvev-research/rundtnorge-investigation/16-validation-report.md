# 16 — Checks, challenges and what was removed

## What was checked, and how

| Check | Method | Result | Evidence |
| --- | --- | --- | --- |
| RundtNorge client protocol | Read public JS; recorded traffic with instrumented `EventSource` and `fetch` | Behaviour in the code matched the traffic (snapshot, `seq`, compact rows, service calls, replay files) | E011–E015, E021–E023 |
| Stream bandwidth | Chrome DevTools Protocol encoded bytes over 125 s | 1,114,604 bytes gzip (8.9 KB/s) | E021 |
| Replay storage | Archive index and two hour files | 30 s interval, 90-day setting, 406 consecutive hours, 2,752 MB | E023 |
| Upstream sources | One small request each, with caching headers recorded | 15 of 16 hosts answered; the legacy Avinor host redirected to a blocked host; the current Avinor host answered | E029–E034, E038 |
| Conditional requests | Repeat with validators | 304 from MET (2 endpoints), hvakosterstrommen, NOAA, GBFS, Kartverket; Mapterhorn ignored them | E038 |
| Acquisition prototype | 3 cycles + 1 forced conditional cycle over 4 sources | 16 polls → 12 requests, 4 skipped while fresh, 2 × 304, 3 unchanged bodies not stored again, 72 records | E039, `prototypes/run-2026-12-18/` |
| Documentation links | HTTP check on reachable hosts | 5 of 5 returned 200; three links on unreachable hosts are marked "not checked" in `05` | this report |
| History depth | One request to NVE full series; MET documentation | NVE reservoirs weekly since 1995; MET warnings archive Jan 2019 – Apr 2026 | E044, E045 |
| Samvev hooks for time-aware layers | Read source | `lonLatToMap`, `registerOverlay`, `app.hash.register`, `loadData`, on-demand redraw present | E040 |

## Limits of these checks

- One observation day (18 December 2026), one build of RundtNorge.
- Browser ran headless with software WebGL in a cloud container outside Norway, behind a proxy; frame rates were not measured and the HTTP version seen (1.1) may reflect the proxy.
- No physical phones.
- Server internals are inferred, not seen.
- The developer's statement that police helicopters, air ambulances and military aircraft appear was not checked by identifying such aircraft. The `/om` page does offer removal of a ship or aircraft on request, and the settings include a helicopter toggle.
- Terms for Avinor flight data, Statnett operating data and Mapterhorn's upstream mix were not confirmed at the provider.

## Challenges to the main recommendations

| Recommendation | Challenge | Answer | Kept? |
| --- | --- | --- | --- |
| Do not build a live server (O22) | RundtNorge's warm reception shows demand for live maps | That demand is for watching traffic now. Samvev's purpose is understanding places and systems; Entur, Avinor, Vegvesen and RundtNorge already serve live watching. Cost and rights burdens are measured in `12` | Yes |
| Snapshot acquisition (O01) | Samvev already has a fetch module; is this duplication? | No: the existing module has no conditional requests, no repeated collection and no series log (E041). The prototype adds only those | Yes |
| Object storage for partitions (O03) | Adds a runtime origin to a static site | The daily deployment quota (E042) rules out redeploying for data; storage with immutable months keeps the static model | Yes, after owner decision |
| Shared time cursor (O04) | Mixed cadences (yearly, weekly, hourly) may confuse | Each layer shows its own "as of" date or "No data for this date"; RundtNorge's unsynchronised replay shows the cost of not doing this | Yes |
| Energy prices (O07) | Prices change hourly; a static map shows yesterday | Samvev would show daily figures with dates as history and comparison, not as a live price service | Yes, Norway first |
| Transport access (O09) | Large inputs; earlier rail download exceeded 64 MiB | Bounded extraction is already practised (SL-03); this is a build-time job, run a few times a year | Yes, medium term |
| Unified inspector (O11) | Refactor risk across many panels | Adapter approach keeps panel content; migrate one kind at a time behind existing journeys | Yes |
| Punctuality aggregates (O10) | Sampling from scheduled jobs is uneven; Oslo positions are estimates | Kept as an experiment only, not a product commitment | Downgraded to experiment |
| Warning exposure (O17) | Warnings are not events; older archive months are inconsistent | History exists from 2019 (E044); test one month; wording "days with a warning" | Yes, medium term |

## Removed or merged during review

| Idea | Why removed |
| --- | --- |
| Replace or supplement Samvev's engine with MapLibre or deck.gl | No deficiency shown; different projection; extra dependency (`08`) |
| Themed raster basemap | Samvev paints its own landscape |
| Aurora layer | Live, short-lived, little societal insight; Daylight covers the sun |
| City bike availability | City-level detail with little value at Samvev's scale |
| Tolls and speed cameras | Driver information, not societal analysis |
| Tour / TV mode | Discover already guides; low value |
| Rain radar via RainViewer | Terms and zoom limits; MET radar is the primary source if ever needed |
| Departure boards and journey planning | Operational service already provided by Entur and operators |
| Separate "source status" opportunity | Merged into O05 and O15 (freshness) and O03 (manifests with gaps) |
| Separate "share link with time" opportunity | Merged into O04 |

## Feasibility experiments still to run

RX-1 to RX-5 in `08-geospatial-rendering.md` should run before O16 and before any point-based observation layer. They need the Samvev perf harness and a physical phone, which this session did not have.
