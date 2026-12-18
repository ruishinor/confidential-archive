# 02 — Application reconnaissance

Observed on 18 December 2026, build `d03c42dd4d31`, in Chromium at 1440×900 and with an iPhone 13 profile (390×664). Evidence IDs refer to `17-evidence-register.csv`; screenshots are in `screenshots/`. Screenshots whose names start with `d` were taken before the map tile hosts were allowed, so they have no basemap.

## What it is

A free, ad-free live map of Norway built as a hobby project (E007). One map shows buses, trains, trams and ferries, ships, aircraft, road cameras, mountain passes, road works and closures, tolls and speed cameras, weather warnings, rain radar, lightning, avalanche and flood warnings, aurora outlook, electricity prices, reservoirs and the power grid, offshore oil and gas, DNT cabins and city bikes. It also exists as a Windows desktop app (E019) and has server-rendered overview pages for passes, prices, aurora, offshore, cities, cameras, ships and flights (E010).

At load it held 2,799 public transport vehicles, 3,557 ships, 143 aircraft, 423 bike stations and 926 cameras (E020).

## Layout

| Area | Desktop | Phone |
| --- | --- | --- |
| Top | Logo, search (`/`), NO/EN switch, Oslo clock with LIVE state | Search with locate button, NO/EN, clock |
| Navigation | Left rail: Layers, Now, Mine drawers (one at a time); Camera wall, Offshore, Power, Tour; Settings, Help, Fullscreen | Bottom bar: Layers, Now, Mine, Power, More (76×54 px) |
| Quick toggles | Right-hand bar: transit, ships, aircraft, cameras, passes, power, cabins, aurora, all layers | Left-hand strip of the same toggles (36×32 px) |
| Selection | Card on the right (`v03`) | Bottom sheet, 29% of screen height, "Drag up for more" (`m03`) |
| Time | Bottom centre: LIVE pill and Rewind | Same, 26 px tall pills |
| Status | Bottom-left line: counts of what is live; click for Now | Hidden in Now |
| Footer | Overview page links, "Map © Kartverket · Open data sources" | Attribution chip |

## Capability inventory

"Samvev today" uses `SAMVEV@0a7671f`. Detail is in `11-samvev-gap-analysis.md`.

| # | Capability | What it does and for whom | How it behaves | What makes it work | Limits seen | Samvev today | What Samvev can learn |
| --- | --- | --- | --- | --- | --- | --- | --- |
| C1 | Live moving objects | Shows where transit, ships and aircraft are now | Smooth motion between reports; faded after 3 min without a report; hollow arrows for Oslo vehicles placed from the timetable | One server stream with compact deltas; client dead reckoning (E011, E018) | Norway only; no aggregation at national scale (E028) | None; Samvev shows published annual flows and schematic links | Visual grammar for estimated vs observed objects; staleness fading |
| C2 | Unified search | Finds lines, ships, flights, cameras, stops, airports, passes, cabins, addresses | Typed result groups with tags (FLY, SKIP, STOPP, KAM, ADR); empty search offers city jumps | Local index of live objects plus server geocoding through Entur (`api/svc/geocode`) | — | Municipalities, regions, territories and sites | Type tags and an empty-state list of starting places |
| C3 | Object card | Explains a selected thing | Title and type, key figures in a 2-column grid, freshness line, notices, actions (Follow, Zoom, external link), favourite and share | Per-type templates over one card container | Plane card needed a second click in one test | City and region panels with tabs; separate cards for sites, shelters, uplinks | One card structure for every selectable thing |
| C4 | Vehicle journey | For a bus or train: route ahead, next stops with live times, notices | Route drawn ahead of the vehicle; up to 5 stops then "Show 66 more" | Entur journey planner lookups; handles operators that report actual times for future stops | Network lookups on demand | Simulation Lab draws one traced rail pattern (SL-03) | — |
| C5 | Now drawer | National snapshot | Counts by kind, road closures and works, pass status with temperatures, punctuality share and delay histogram, most delayed now | Aggregates computed from the live state | — | Council advisors and Discover give place-based highlights | A "what stands out today" summary built from counts |
| C6 | Mine | Personal places and favourites | Places show weather, local electricity price, closed roads, warnings and aurora; favourites across every object type; alerts (desktop notifications) | localStorage only (E008) | Browser notifications not built on the web | Compare up to four municipalities; no saved places | Saved places with a cross-layer summary |
| C7 | Context action | Right-click (long press) on the map | "Weather here", "Departures nearby", "Cameras nearby", "Save as one of my places" | Server lookups by point | — | None | A "What is here?" action |
| C8 | Replay | Watch the last hours back | Local recording while open; server archive of 406 hours; 10×, 60×, 300×; archive picker by Oslo day and hour | 30 s snapshots in hourly binary files (E014, E023) | Only moving objects replay; other layers show now (E015) | Timeline lens (2008–2026), Daylight date and time, land-cover 1990/2018, Lab replay of recorded commands | Time cursor in shared links; explicit gap handling |
| C9 | Share link | Reopen the same view | Hash with centre, zoom, pitch, bearing, layers, selected thing, follow, replay time | `web-api.js` link parser (E011) | — | Hash with lens, selection and view; share PNG with caption | Add time and selected object to Samvev links |
| C10 | Power view | Electricity situation | One-sentence summary (dearest and cheapest zone), price per zone with level words, cheapest hour, VAT toggle, reservoirs, production, plants, grid | hvakosterstrommen, NVE, Statnett (E007) | Norway only | Installed capacity and 2024 annual production by country | Plain summary sentence above detailed figures |
| C11 | Offshore view | Oil and gas | Summary sentence, production since 1971, largest fields, platforms, wells being drilled; says figures are monthly and two months behind | Sodir open data | — | 101 producing fields with production (Sodir) | State reporting lag in plain words |
| C12 | Camera wall | Many road cameras at once | Modes: this view, passes, ferries and coast, live video, surprise me; "8 of 926 cameras · images update every 30 s" | Vegvesen camera images and HLS video loaded directly | Shows road cameras | Camera uplinks: links only, road cameras excluded by policy | Nothing to adopt; Samvev's policy is deliberate |
| C13 | Mountain passes | Winter road status | Badge colour by status (open, convoy, closed); pass card with nearest road weather; alert when it closes or opens | Vegvesen traffic situations and road weather | Needs DATEX credentials | None | Seasonal accessibility as a society topic |
| C14 | Warnings and hazards | MET and NVE warnings as coloured areas | Off by default; listed under Now | MET CAP alerts, NVE varsom | Current only | NVE modelled 200-year flood extent (static pilot) | Keep warnings out of a static map unless historical |
| C15 | Sky | Day and night, aurora chance | Darkness from the sun's position; green glow where aurora could be seen | NOAA Ovation × MET cloud cover × darkness (E026) | — | Daylight extension already computes sun and twilight | Daylight engine could carry other sun-dependent layers |
| C16 | Tour / TV mode | Second-screen display | Flies between busy places, follows things, captions | Rules over live state | — | Discover journeys (guided, user-driven) | Low priority |
| C17 | Settings | Look and behaviour | Themes (recoloured raster), reduced motion, sounds, TV mode, replay length with memory note | MapLibre raster paint | — | Reduced motion respected | — |
| C18 | Overview pages | No-JS and search-engine pages | Live counts rendered on the server, links into the map with layers preset | Server-side HTML | — | Almanac inside the app | Static summary pages could be generated at build time |
| C19 | Postcards | Seasonal user content | Moderated postcards pinned to places; banner over the map | Server storage, manual moderation | Banner covers part of the map | None | Not relevant |

## Error, loading and freshness states

- Start-up: animated logo until live data arrives; ticker reads "Connecting…" first.
- Overload: banner "High demand right now – reconnecting automatically shortly…" with 5–30 s random retry (E012).
- New build: page reloads itself, at most 3 times in 10 minutes.
- Freshness: per-object "Last report 16 s ago"; faded symbols after 3 minutes; camera cadence stated; offshore reporting lag stated; status message per source with a count (E025).
- Replay: label shows replay time and "1 h 48 min ago"; across gaps over 5 minutes objects jump.

## Language

Norwegian Bokmål by default, English on request; switching reloads the page. Copy is short and conversational in both languages. English overview pages exist for the live map, aurora and mountain passes.

## Coverage

Norway. AIS and ADS-B show traffic beyond the border and offshore. The Kartverket basemap, cameras, passes, prices and warnings are Norwegian.

## Representative screenshots

| File | Shows |
| --- | --- |
| `v01-desktop-norway.jpg` | National view, all live objects as small symbols, quick-toggle bar |
| `v02-desktop-oslo.jpg` | Oslo at zoom 13: themed raster basemap, transit arrows with line labels, ships |
| `v03-desktop-bus-selected.jpg` | Bus card with delay, staleness note and notice |
| `v04-desktop-plane-selected.jpg` | Aircraft card with route and altitude |
| `v05-desktop-airport.jpg` | Road camera card with paired road weather station |
| `v06-desktop-pass.jpg` | Mountain pass card |
| `v07-desktop-radar.jpg` | Rain radar at national scale |
| `v08-desktop-terrain3d.jpg` | Tilted terrain from Mapterhorn |
| `v09-desktop-replay.jpg` | Replay of Oslo from the server archive |
| `m01`–`m03` | Phone start, layers, vehicle bottom sheet |
| `d02`–`d15` | Drawers, search, context menu, archive picker, power, offshore, camera wall, settings (no basemap) |
