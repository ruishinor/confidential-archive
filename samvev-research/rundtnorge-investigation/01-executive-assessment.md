# 01 — Executive assessment: what Samvev can learn from RundtNorge

18 December 2026. RundtNorge build `d03c42dd4d31`; Samvev `main` at `0a7671f`. Evidence IDs (E…) are in `17-evidence-register.csv`, sources (SRC-…) in `05-data-source-register.csv`, opportunities (O…) in `13-opportunity-register.csv`.

## In one paragraph

RundtNorge is a very well made live map of Norway. One server in Oslo draws on about twenty open data providers, keeps the current state in memory and streams compact updates to every viewer; the browser carries vehicles, ships and aircraft forward between reports so motion looks smooth; a 30-second snapshot of everything that moves gives a 90-day replay for about 6.8 MB of disk per hour. Samvev should not copy this. Its value for Samvev is in four things: **collecting changing sources cheaply over time**, **one time control across the map**, **plain statements of how current and how certain each figure is**, and **a single, consistent way to inspect anything on the map**. Combined with Samvev's comparison tools and municipal geography, those let Samvev show how places and systems change — prices and water reserves by zone since 1995, warning-days by municipality since 2019, public transport access by municipality — which RundtNorge does not attempt.

## Answers to the brief

**1. What does RundtNorge do particularly well?**
Breadth in one view (2,799 transit vehicles, 3,557 ships, 143 aircraft, 926 cameras, passes, prices, warnings) (E020); efficient delivery (about 8.9 KB/s per viewer) (E021); smooth motion from sparse reports; plain freshness wording ("No position report for 7 min, so it may have stopped reporting") (E025); cards with the same structure for every object; fast keyboard and search use; a cheap replay archive (E023).

**2. How does it achieve them?**
Server-side collection with Server-Sent Events, a snapshot plus sequence-numbered deltas with compact position rows, client dead reckoning, deck.gl over a MapLibre raster basemap, hourly binary snapshot files, and providers' tiles and images loaded straight from their hosts (`03`, `04`).

**3. What has actually been verified?**
The whole client side: protocol, encoding, resync rules, replay file format and playback rules, rendering stack, share-link format (read in public JS and matched with recorded traffic). Measured: object counts, stream and snapshot sizes, archive size and retention, caching headers. Documented by RundtNorge: one server in Oslo, sources and licences, privacy behaviour. Inferred only: server language and process layout, push from Entur, archive on local disk.

**4. Which sources matter most to Samvev?**
NVE reservoir statistics (weekly since 1995, SRC-27), day-ahead prices (hvakosterstrommen for Norway now, ENTSO-E for Scandinavia, SRC-25/26), MET warnings with an archive from 2019 (SRC-18) and NVE warnings (SRC-21), Entur's national timetable (SRC-06), and Entur situations for Lab baselines (SRC-05). Sources RundtNorge depends on for its live picture — adsb.fi, AIS, road cameras, RainViewer — are the least suitable for Samvev on terms, sensitivity or purpose.

**5. Which acquisition approaches should Samvev adopt?**
Fetch on the publisher's schedule; skip requests while data is fresh; conditional requests; content-addressed storage with an append-only log; normalise into one record; reduce fast feeds to the aggregates needed (`06`). The prototype shows the gain: 16 polls became 12 requests with two 304 answers and no duplicate storage (E039).

**6. Which existing Samvev capabilities could be improved?**
Time features (four separate ones), status and freshness labelling on the map and cards, search coverage, card consistency, and the acquisition module (`11`, G3, G6, G10–G12, G15).

**7. Which architectural investments unlock the most?**
The acquisition module (O01), the observation record and status vocabulary (O02), publication to object storage with manifests (O03), and the shared time cursor (O04) (`14`).

**8. What can Samvev learn from its interaction design?**
One card frame for everything, a freshness line on every card, a visual difference between observed and estimated objects, a "What is here?" context action, counts in the layer menu, and time in share links (`09`, wireframes A–C). Samvev is already ahead on touch targets and analytical tools.

**9. What new capabilities could come from combining these findings with Samvev?**
Energy situation by price zone (X1), public transport service and access by municipality (X2), winter pass closures as an access story (X3), warning-days by municipality and season (X4), weather and transport side by side (X5, correlation only), observed starting points for Lab exercises (X6), and dated stories across systems (X7) (`10`).

**10. Which improvements are quick?**
M0: status convention (O05), freshness line (O15), search types (O13), menu counts (O14), context action from shipped data (O12). None needs new data.

**11. Which need foundational engineering?**
O01–O04 and the observation overlay (O16), then the unified inspector (O11).

**12. Which should be deferred or rejected?**
Rejected: a live server with streamed vehicles, ships and aircraft (O22); unfiltered aircraft tracking, a road camera wall and RainViewer radar (O23). Deferred: saved places (O20), build-time overview pages (O24). Experimental: punctuality sampling (O10), Mapterhorn terrain comparison (O25).

**13. Where could Samvev go beyond RundtNorge?**
History and comparison: RundtNorge replays at most 90 days of movement and does not synchronise other layers; Samvev can show decades of resource and warning data on one time axis across Norway, Sweden and Denmark, compare municipalities, and keep observed, estimated and simulated values visibly apart, including in the Simulation Lab.

**14. What remains uncertain?**
Avinor and Statnett reuse terms, Swedish and Danish equivalents for reservoirs and timetables, phone performance of point overlays, and the storage choice (`18`).

**15. What should be done first, and why?**
M0, because it needs no new data and improves every existing view. In parallel, O01 and O02, because every time-based feature depends on them and the prototype already exists. Then O06 reservoirs as the first series: official, weekly, 30 years of history, tiny, and tied to hydropower sites Samvev already shows.

## Ten most useful findings

1. One server-side collector serves every viewer; upstream load does not grow with the audience (E008, E011).
2. A snapshot plus sequence-numbered deltas with "resync on any doubt" keeps the client simple and correct (E011, E012).
3. Live streaming costs about 32 MB per hour per open tab; the movement archive about 59 GB per year (E021, E023). Samvev's equivalent series fit in a few MB a year (`07`).
4. RundtNorge's replay leaves non-moving layers at the present, so past and present can be mixed without notice (E015).
5. Plain freshness and certainty wording, with matching symbol styles, is the most transferable idea (E018, E025).
6. One card frame and type-tagged search make many object kinds manageable (E024).
7. Most open providers support conditional requests; Entur, Avinor, Statnett and NVE APIs do not, so content hashing is still needed (E038).
8. NVE reservoir history goes back to 1995 and MET keeps a warnings archive from 2019 (E044, E045).
9. Several of RundtNorge's sources are not reusable by Samvev: adsb.fi (personal, non-commercial), RainViewer (limited free tier), DATEX and AIS (registered credentials) (E035–E037).
10. Samvev's engine already has the hooks a time-aware layer needs; no new renderer is justified (E040, `08`).

## Ten most valuable actionable opportunities

| Rank | ID | Opportunity | Score | Class |
| --- | --- | --- | --- | --- |
| 1 | O05 | Status and freshness convention | 4.5 | Immediate |
| 2 | O15 | Freshness line on every card | 4.5 | Immediate |
| 3 | O02 | Observation record and status vocabulary | 4.2 | Foundational |
| 4 | O04 | Shared time cursor with `t=` | 4.2 | Foundational |
| 5 | O06 | Reservoir filling by zone since 1995 | 4.2 | Low effort, high value |
| 6 | O09 | Public transport service and access by municipality | 4.2 | Medium term |
| 7 | O12 | "What is here?" context action | 4.2 | Low effort, high value |
| 8 | O13 | Search across more object types | 4.1 | Immediate |
| 9 | O01 | Snapshot acquisition module | 4.0 | Foundational |
| 10 | O11 | Unified inspector card | 4.0 | Medium term |

Scores use the brief's weights on a 0–5 scale; differences under about 0.3 are not meaningful. Enablers such as O03 (3.6) score lower than the value they unlock.

## Foundational investments

O01 acquisition module → O02 record contract → O03 published partitions (after decision D1) → O04 time cursor → O16 observation overlay (after RX experiments).

## Immediate engineering candidates

M0 (O05, O15, O13, O14, O12), O01 and O02, then O06.

## Roadmap (summary of `15`)

M0 clarity → M1 acquisition foundations → M2 first series (reservoirs, offshore monthly, Norwegian prices) → M3 time cursor and overlay → M5 analysis capabilities; M4 unified inspector alongside; M6 time-boxed experiments.

## Decisions for the owner

D1 storage for series; D2 confirm no live server; D3 ENTSO-E token (and DATEX only if pass closures are wanted); D4 Avinor terms; D5 population weights before O09; D6 overview pages; D7 keep this research private and transfer only reviewed findings (`18`).

## Where everything is

`ruishinor/confidential-archive`, branch `charlie/eloquent-faraday-03v5nb`, folder `samvev-research/rundtnorge-investigation/` — see `README.md` for the file list.
