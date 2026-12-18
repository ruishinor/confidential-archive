# 07 — Time, history and replay

## What RundtNorge's replay does

| Question | Answer | Basis |
| --- | --- | --- |
| Which data replays | Transit vehicles, ships and aircraft only | V `replay.js` (E015) |
| Global or per layer | One clock for those three kinds; bikes and cameras stay at "now"; roads, warnings, radar and prices are not replayed | V |
| Depth | Server index: 90-day retention setting, 406 hours held on 18 Dec (since 1 Dec, no missing hours) | O (E023) |
| Granularity | 30 s snapshots | V, O |
| Choosing a time | Rewind loads the last 2 hours; archive picker by Oslo day and hour loads a 2-hour window; shared links can carry `t=` | V, O |
| Layer sync | The three moving kinds are in step; everything else shows the present, so a replayed ship can sit next to today's warning areas | V |
| Gaps | Snapshots more than 5 minutes apart: objects jump instead of gliding | V |
| Controls | Play/pause, scrubber, 10×, 60×, 300×, LIVE button, Esc | O |
| Past vs present | Clock reads replay time and "1 h 48 min ago"; LIVE pill changes | O (`v09`) |
| Performance | Each hour file is 11–15 MB decoded and loads in about 2–2.5 s here; local buffer about 15 MB of memory per hour | O (E023), settings text |

**Strengths.** Cheap to run (about 6.8 MB of disk per hour, no extra upstream requests), immutable hourly files that a CDN could cache, explicit handling of gaps.

**Weaknesses.** Layers are not synchronised. A user can read a replayed situation against current warnings or road closures without noticing. Interpolation between 30 s points is fine for ships and aircraft but can cut corners for buses in towns.

## Approaches compared for Samvev

| Approach | What it gives | Cost | Verdict for Samvev |
| --- | --- | --- | --- |
| Periodic snapshots (RundtNorge style) | Full state at fixed times | Grows with object count × frequency; 59 GB/year at RundtNorge's Norway scale | Use for slow indicators at their natural cadence (hourly, daily, weekly), not for vehicles |
| Append-only observation records | Each change once, with its valid interval | Small; needs a reader that rebuilds state at time t | **Adopt** as the core store |
| Time-series database | Fast queries | A server to run | Not needed at Samvev's volumes |
| Event sourcing | Exact history of changes | Close to the Lab's existing command replay | Already used in the Simulation Lab; keep it there |
| Time-bucketed partitions | Files per dataset per month or year | Trivial | **Adopt** for publication |
| Historical tile generation | Pre-rendered maps per time | Large; fixed styling | Only for raster-like data (land cover already does this) |
| Progressive loading | Load the window being viewed first | Small client logic | **Adopt** (RundtNorge loads 2 hours, Samvev's Timeline loads lenses lazily) |
| Interpolation with labels | Smooth playback | Risk of implying data that does not exist | Allow only within one cadence step and label it; never across gaps |
| Retention tiers | Raw bodies short-term, derived series long-term | Small | **Adopt** |
| Temporal caching | Immutable past partitions, short-lived current one | Free with any CDN | **Adopt** (RundtNorge's headers show the pattern) |

## Recommended temporal design for Samvev

1. **One time cursor for the whole map.** An app-level time value, kept in the URL hash (`t=2026-12-18` or `t=2026-12-18T17:00`), registered through the existing `app.hash.register`. Existing time features join it: Timeline lens years, Daylight date and time, land-cover 1990/2018, and new observation layers.
2. **Each layer states what time it can show.** `static`, `yearly`, `monthly`, `weekly`, `daily`, `hourly` or `events with intervals`. When the cursor falls between values, the layer shows the nearest earlier value and says "as of <date>". When there is none, it says "No data for this date" instead of showing today's.
3. **Status on every value.** `published` (official statistic), `observed` (measurement), `forecast`, `warning`, `estimated`, `modelled`, `simulated`. The map and cards use one visual and wording convention for these, in the spirit of RundtNorge's hollow vs solid arrows.
4. **Store**: append-only records from the acquisition log (see `06-data-acquisition-patterns.md`), raw bodies kept 90 days on the acquisition side, derived series kept indefinitely.
5. **Publish**: compact JSON per dataset per month (current month replaced, past months immutable), each with a manifest listing sources, hashes, coverage and gaps.
6. **Gaps are data.** The manifest lists missing intervals; charts and the map show them.

## Size estimates for Samvev series

Estimates from the sampled payload sizes; actual sizes depend on the chosen format.

| Series | Cadence | Units | Rough size per year (compact JSON, before gzip) |
| --- | --- | --- | --- |
| Day-ahead prices, 11 Scandinavian zones | hourly (15-minute where published) | 96,000–385,000 values | 1–4 MB |
| Reservoir filling, Norwegian zones | weekly | 5 × 52 | < 50 KB |
| Weather warnings by municipality | events | a few thousand alerts | 0.1–1 MB (municipality IDs, not polygons) |
| Daily public transport activity and punctuality by municipality | daily | 745 × 365 | 2–4 MB |
| Mountain pass closures | events | tens of passes | < 100 KB |

All together a few megabytes a year, against about 59 GB a year for RundtNorge's movement archive.

## Beyond map playback

| Use | How the design supports it |
| --- | --- |
| Before and after | Two cursors (or cursor plus a pinned comparison date) on the same layer |
| Seasonal and year-on-year comparison | Monthly partitions make "same week last year" a single file |
| Infrastructure disruption timelines | Event records with intervals (pass closures, rail situations) on one axis |
| Weather and transport interaction | Same day, same municipality keys; shown side by side, not as cause and effect |
| Simulation Lab baselines | A scenario can start from an observed date: copy the values with their provenance into the scenario packet and mark the run `simulated` |
| Educational reconstruction | Guided Discover journeys can set the cursor ("The week reservoirs in the south hit their lowest") |
| Scenario playback | The Lab's deterministic command replay stays; timed results per period can use the same time control |
