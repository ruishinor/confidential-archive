# 10 — What combining sources could add

RundtNorge combines sources mostly for one place at one moment: a pass card with the nearest road weather station, a saved place with weather, local price, closures and warnings, an aurora glow from NOAA, MET cloud cover and darkness (E026). Samvev's strength is comparison across places and time with stated definitions. The ideas below join the two: sources RundtNorge uses, collected over time, keyed to Samvev's municipalities, regions and price zones.

Every item states whether it shows **correlation** (things seen together) or relies on an **established relationship**. None of them claims cause and effect from co-occurrence.

## X1 — Energy situation by price zone

| Item | Detail |
| --- | --- |
| Sources | Day-ahead prices (SRC-25 for Norway now; SRC-26 ENTSO-E for NO, SE and DK); reservoir filling (SRC-27); production and exchange (SRC-26, or SRC-29 with care); price-zone polygons (SRC-28 for Norway; ENTSO-E zone definitions for SE and DK) |
| Transformations | Zone polygons projected to LAEA; municipalities assigned to zones by polygon overlap (record split municipalities); daily mean and range of hourly prices; weekly reservoir ratio |
| Compatibility | Zone level only; prices hourly or 15-minute, reservoirs weekly; show each at its own cadence, aligned by date |
| Method | Descriptive: price per zone by day, reservoir filling against the same week in earlier years |
| Value | Explains why electricity costs differ between Bergen and Tromsø on the same day; links to Samvev's existing hydropower and installed-capacity sites |
| Limits | Prices exclude grid fees and support schemes; zone ≠ municipality; Statnett endpoint undocumented |
| Compute | Trivial |
| Validation | Totals and zone counts per day; spot-check five days against the provider's own pages; zone assignment checked against NVE's map |
| Advances Samvev | Yes: resources and connections between regions are central to Samvev |

## X2 — Public transport service and access by municipality

| Item | Detail |
| --- | --- |
| Sources | Entur national timetable (SRC-06) for a reference week; Samvev municipalities and population grid; optional daily real-time punctuality (SRC-32) |
| Transformations | Stops assigned to municipalities; departures per day per stop and per municipality; share of population within 500 m / 1 km of a stop with at least N departures per day; daily on-time share from scheduled snapshots |
| Compatibility | Stop points to municipality polygons; reference week vs annual population (2024/2025) |
| Method | Counting and distance buffers; punctuality as a share of observed calls, not a causal score |
| Value | "How well connected is this place?" with real figures, comparable across Norway; base for the Lab's passenger exercises |
| Limits | Timetable is planned service, not capacity or ridership; Ruter real-time positions are estimates; Sweden and Denmark need their own national feeds (Trafiklab, Rejseplanen) |
| Compute | Moderate at build time (national NeTEx/GTFS); bounded extraction already prototyped in SL-03 |
| Validation | Stop counts against Entur's stop registry; departures for a few known stops against the journey planner |
| Advances Samvev | Yes, strongly: infrastructure, access and regional differences |

## X3 — Winter access: mountain passes and seasonal isolation

| Item | Detail |
| --- | --- |
| Sources | Vegvesen traffic situations (SRC-13; needs DATEX credentials); NVDB road network (SRC-16, already used); municipalities |
| Transformations | Daily status per pass (open, convoy, closed) collected over a season; affected municipality pairs by road |
| Compatibility | Events with intervals; road segments to municipalities |
| Method | Days closed or convoy-only per pass per season; listing municipalities whose main east–west road crosses the pass |
| Value | Shows how geography shapes everyday connections between east and west Norway |
| Limits | Needs a season of collection before it says anything; alternative routes not modelled; avoid ranking places by vulnerability |
| Compute | Trivial |
| Validation | Compare closure days with Vegvesen's own seasonal summaries where published |
| Advances Samvev | Yes, if kept descriptive and aggregated |

## X4 — Weather-warning exposure by municipality and season

| Item | Detail |
| --- | --- |
| Sources | MET CAP warnings (SRC-18); NVE avalanche, flood and landslide warnings (SRC-21) |
| Transformations | Warning polygons or regions intersected with municipalities; warning-days per type and level per month |
| Compatibility | Polygons to municipalities (record partial overlap); daily |
| Method | Counting days with at least one warning; no risk score |
| Value | Seasonal patterns (coastal gales, inland avalanche danger) next to Samvev's climate normals |
| Limits | Warnings reflect forecasters' thresholds and regions, which change; a warning is not an event that happened. MET's archive covers Jan 2019 – Apr 2026 and is updated yearly; older alerts use an earlier CAP profile and some lack county or coordinates (E044) |
| Compute | Light |
| Validation | Reconcile counts with a sample of archived warnings; check polygon intersections on coastal municipalities |
| Advances Samvev | Yes, as environment context; not for emergency use (Samvev's stated limitation) |

## X5 — Weather and transport, side by side

| Item | Detail |
| --- | --- |
| Sources | X2 daily punctuality; MET Frost observations (SRC-31) or warnings (X4) |
| Method | Same date, same municipality; small multiples or paired timelines. **Correlation only**; a causal claim would need controls for timetable changes, holidays and works |
| Value | Lets users notice that bad-weather days line up with delays in some places and not others |
| Limits | Many other causes; small samples per municipality |
| Advances Samvev | Moderately; good for education if worded carefully |

## X6 — Observed baselines for the Simulation Lab

| Item | Detail |
| --- | --- |
| Sources | Entur situations (SRC-05) collected over time for ferry and rail lines in Lab packets; pass closures (X3); timetable (SRC-06) |
| Transformations | Map situations to Lab connection IDs where an explicit line or service reference exists (no guessing from names or coordinates, per the Lab's own rules) |
| Method | Offer "start from an observed disruption" that pre-fills a restriction window with dates and source reference; the run stays `simulated` |
| Value | Makes exercises feel grounded while keeping observed and simulated apart |
| Limits | Situation texts vary; many cannot be matched; never infer capacity or demand |
| Advances Samvev | Yes, directly supports the Lab's typed restrictions |

## X7 — A day in Scandinavia (temporal story)

Combine X1, X2 (punctuality), X4 and Daylight for one date chosen on the shared time bar, presented as a Discover journey: "18 December 2026: prices, reservoirs, warnings, daylight". Value: educational storytelling across systems. Limits: needs the observation layer and time bar first. Compute: none beyond X1–X4.

## Ideas considered and dropped

| Idea | Why not |
| --- | --- |
| Live aircraft and ship positions combined with infrastructure | Terms (adsb.fi), sensitivity (police, military, ambulance flights), operations cost; not Samvev's purpose |
| Aurora chance per municipality | Fun but live and short-lived; adds little to understanding society; Daylight already covers the sun |
| Road camera wall | Conflicts with Samvev's uplink policy (no media, no road cameras) |
| Ranking municipalities by "dependency" or "vulnerability" from combined infrastructure layers | Disclosure risk named in Samvev's publication rules; not supported by the data |
