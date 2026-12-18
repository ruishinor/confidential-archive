# 11 — Samvev gap analysis

Samvev baseline: `ruishinor/SAMVEV` `main` at `0a7671f` (18 December 2026). Samvev is a static, build-time product: a Python pipeline prepares JSON and tiles, a browser app draws its own LAEA map, extensions add layers and modes, and the Simulation Lab runs bounded hypothetical models in the browser. There is no back end and no live data. That is a design choice recorded in the README ("The browser application uses prepared files rather than fetching every statistical source during a visit").

## Classification

| # | RundtNorge finding | Samvev position | Samvev evidence | Note |
| --- | --- | --- | --- | --- |
| G1 | One server collects all sources and streams them to every viewer | Requires substantial architectural change | No back end | Not recommended (see `12`) |
| G2 | Snapshot plus sequence-numbered deltas, resync on gaps | Not relevant now | — | Keep as reference if a live server is ever approved |
| G3 | Repeated acquisition with caching headers | Requires architectural extension | `pipeline/core/fetch.py` caches one download per path (E041) | Prototype shows the extension (E039) |
| G4 | Provenance of each download | Already implemented and satisfactory | Manifests with URL, SHA-256, size, time; Almanac lists every source | Samvev is ahead of RundtNorge here |
| G5 | History of changing data | Requires architectural extension | Time exists as annual series (population 2008–2026, CORINE 1990/2018) | Needs an observation store and partitions |
| G6 | One time control across layers | Partially implemented | Timeline lens years, Daylight date and time, land history, Lab replay are separate | Unify on a shared cursor |
| G7 | Time and selection in the share link | Supported architecturally, not implemented | `app.hash.register` in `app/api.js`; current hash has lens, selection, view | Add `t=` |
| G8 | Replay of moving objects | Not relevant | — | No moving-object data in Samvev |
| G9 | Gaps shown honestly in playback | Partially implemented | "Missing is not zero" rule, `null` values, boundary breaks in population series | Extend the rule to time series manifests |
| G10 | Visual convention for estimated vs observed | Partially implemented | Data status per value in the Sources tab; Lab results kept separate | Map-wide styling convention missing |
| G11 | Plain staleness wording on every object | Partially implemented | Uplinks say liveness is unknown; retrieval dates in Almanac | Add a freshness line to every card |
| G12 | One card frame for every selectable thing | Partially implemented | City and region panels share `ui/infoPanel.js`; sites, shelters, uplinks have own cards | Unified inspector (wireframe A) |
| G13 | Phone bottom sheet | Already implemented | Sheet grip in `css/style.css`; mobile journeys | Not re-tested in this research |
| G14 | Touch targets ≥ 44 px | Already implemented and satisfactory | Mobile journey 18 checks 44 px | Samvev is ahead of RundtNorge |
| G15 | Unified search with type tags | Implemented but improvable | `app/search.js` covers cities, regions, territories, sites | Add shelters, uplinks, stations, type labels |
| G16 | "What is here?" context action | Supported architecturally, not implemented | Extension API, shipped data files | Wireframe B; no network needed |
| G17 | Saved places and favourites | Supported architecturally, not implemented | Local storage already used for Lab saves | Medium priority |
| G18 | Layer counts and quick presets | Insufficient evidence | Map menu not inspected in detail in this research | Check during implementation |
| G19 | National "what is happening" summary | Partially implemented | Council advisors, Discover, "what stands out" links | Add date-based summary after G6 |
| G20 | Keyboard shortcuts for main views | Partially implemented | Held-key panning in `camera.js`; Esc leaves modes | Consider a documented shortcut set |
| G21 | Reduced motion | Already implemented and satisfactory | Opening screen and selection pulse respect it | — |
| G22 | Electricity prices, reservoirs, production | Partially implemented | Installed capacity sites; 2024 annual production by country (`nation.json`) | X1 adds time series |
| G23 | Offshore production over time | Partially implemented | Sodir fields with production | Monthly series could join the Timeline |
| G24 | Public transport routes and stops | Partially implemented | SL-03 dated F4 rail pattern; Natural Earth lines as map art | X2 adds national service figures |
| G25 | Weather and natural-hazard warnings | Requires architectural extension | Static NVE 200-year flood extent pilot only | Historical counts only (X4) |
| G26 | Road cameras with images and video | Not relevant (deliberate policy) | Uplinks: links only, road cameras excluded | Keep Samvev's policy |
| G27 | Themed raster basemap | Not relevant | Own painted landscape | — |
| G28 | 3D terrain | Implemented but improvable | WebGL terrain pilots (Bergen, Eidfjord, Ålesund, Oslo) | Coverage, not technique |
| G29 | Server-rendered overview pages | Not implemented | — | Publication decision; defer |
| G30 | Desktop app, tray, TV mode | Not relevant | — | — |
| G31 | Continuous redraw loop | Not relevant; Samvev's on-demand drawing is better for its data | `requestDraw`, `invalidate` in `main.js` | — |
| G32 | Status per source (state, count, last update) | Partially implemented | `sources.json` retrieval times; built-data checks | Needs "late" status for series |
| G33 | Comparison, filtering, scatter, CSV export | Samvev already exceeds RundtNorge | Compare, Explorer, lenses with histograms | RundtNorge has no analytical tools |

## Reusable Samvev infrastructure

| Capability | Where | Used by |
| --- | --- | --- |
| Extension loader with optional modules | `web/js/ext/index.js` | Any new observation layer |
| Overlays, modes, map toggles, hash keys | `web/js/app/api.js`, `main.js` | Observation overlay, time bar, context action |
| Lazy optional data | `app.loadData(name)` | Monthly partitions |
| Projection helpers | `web/js/util/geo.js` (`lonLatToMap`, `mapToLonLat`) | Points from WGS 84 sources |
| Acquisition with provenance and relay | `pipeline/core/fetch.py`, `tools/relay.js` | Base for snapshot acquisition |
| Scheduled and bounded acquisition jobs | `.github/workflows/*` | Level 2 publication |
| Source registry and Almanac | `web/data/sources.json`, Almanac pages | Attribution of new series |
| Browser journeys, perf harness | `tests/journeys_*.py`, `tests/perf.py`, `docs/perf/` | RX experiments and acceptance |
| Lab session, replay, typed restrictions | `web/js/ext/simulation/*` | X6 observed baselines |

## Existing decisions this research respects

- Prepared files, not live fetching during a visit (README).
- No provider media and no road cameras in uplinks; never claim a camera is live (METHODOLOGY).
- Avinor not included pending reuse permission (DATA_CONTRACTS).
- Simulation results never replace observed data; replay shows recorded commands (SIMULATION_LAB).
- Disclosure review for combined infrastructure and resilience data (AGENTS.md).
- Not for navigation or emergency decisions (README, LIMITATIONS).
