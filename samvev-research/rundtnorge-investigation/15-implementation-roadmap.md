# 15 — Implementation roadmap

Milestones are ordered by dependency and value. Opportunity IDs refer to `13-opportunity-register.csv`. Each milestone is a separate Samvev PR series with exact-head CI, following the repository's existing validation (unit tests, built-data checks, browser journeys).

```text
M0 Clarity (no new data) ──────────────┐
M1 Acquisition foundations ── M2 First series ──┐
                                   M3 Time cursor and overlay ── M5 Analysis capabilities
M4 Unified inspector (parallel) ────────────────┘                M6 Experiments (any time after M1)
```

## M0 — Clarity with the data Samvev already has

| Item | Content |
| --- | --- |
| Objective | Make the kind and age of every figure visible, and make existing data easier to reach |
| Scope | O05 status convention, O15 freshness line, O13 search types, O14 menu counts, O12 "What is here?" |
| Dependencies | None (O14: inspect current menu first) |
| Expected value | Clearer reading of every lens and card; faster exploration |
| Tasks | Define four status styles and words; add a freshness line from `sources.json`; extend `app/search.js` entries; add counts to map toggles; context menu and long-press using shipped files |
| Acceptance | Every lens legend and card names source, period and status; search finds one shelter, one uplink and one climate station by name; context action opens within 100 ms and needs no network |
| Tests | New journey steps on desktop and phone; copy review against AGENTS.md |
| Failure conditions | Long-press interferes with panning; any existing journey changes content |
| Operations | None |
| Done when | Merged with CI passing and copy reviewed |

## M1 — Acquisition foundations

| Item | Content |
| --- | --- |
| Objective | Collect changing sources repeatedly and reproducibly |
| Scope | O01 acquisition module, O02 record contract and validator, O03 partitions and manifests, O27 refresh guideline |
| Dependencies | D1 (storage) decided by the owner |
| Expected value | Every later series costs one adapter |
| Tasks | Port `prototypes/snapshot_series.py` into `pipeline/` next to `core/fetch.py`; schema doc in `docs/`; validator; scheduled workflow; publishing step with cache headers; manifest with gaps |
| Acceptance | A second run while data is fresh sends no request; 304 recorded; identical bodies stored once; manifest lists every gap; validator rejects missing unit, status or provenance |
| Tests | Unit tests with recorded responses (200, 304, 429, 503, malformed JSON); workflow dry run |
| Failure conditions | Secrets appear in logs; raw bodies published; job writes to git history |
| Operations | One scheduled job; a freshness check that fails when a series is late |
| Done when | Two weeks of unattended runs with gaps recorded and no manual fixes |

## M2 — First series

| Item | Content |
| --- | --- |
| Objective | Show history for resources Samvev already maps |
| Scope | O06 reservoirs (weekly since 1995), O26 offshore monthly production, O07 Norwegian day-ahead prices |
| Dependencies | M1 |
| Expected value | Long-run and seasonal context for hydropower and offshore sites and regions |
| Tasks | Adapters; zone polygons and municipality assignment; small charts in region and site cards; Almanac entries |
| Acceptance | Five sampled weeks, months and days match provider figures; cards say source, period and status |
| Tests | Built-data checks for totals and coverage; journey opening a hydropower site card |
| Failure conditions | Prices shown without date; zone assignment unreviewed |
| Operations | Weekly, monthly and daily runs |
| Done when | Series live in the hosted app with attribution |

## M3 — Time cursor and observation overlay

| Item | Content |
| --- | --- |
| Objective | One time control for the whole map |
| Scope | O04 time cursor and bar, O16 overlay; run RX-1 to RX-5 first |
| Dependencies | M2 for new series; existing time features can join earlier |
| Expected value | Comparison across dates; consistent "as of" behaviour |
| Tasks | Time state and `t=` hash key; layer temporal contract; Timeline, Daylight and land history adopt it; overlay with aggregation by zoom |
| Acceptance | Changing the cursor updates all time-aware layers within RX-2 limits; links reopen the same date; layers without data say so |
| Tests | Journeys for cursor, links and Back; perf runs recorded in `docs/perf/` |
| Failure conditions | RX limits missed on phones; Daylight behaviour changes unexpectedly |
| Operations | None |
| Done when | All existing time features use the cursor |

## M4 — Unified inspector (can run alongside M2–M3)

| Item | Content |
| --- | --- |
| Objective | One card frame for every selectable thing |
| Scope | O11; O20 later |
| Dependencies | M0 freshness line |
| Expected value | Consistency; less code per new layer |
| Tasks | Inspector module and adapters; migrate sites, shelters, uplinks, then city and region panels |
| Acceptance | Existing panel journeys pass with the same content; keyboard focus and Esc behave the same for all kinds |
| Tests | Existing journeys plus one per migrated kind |
| Failure conditions | Content loss in city panels |
| Operations | None |
| Done when | All kinds migrated |

## M5 — Analysis capabilities

| Item | Content |
| --- | --- |
| Objective | Combine sources into views that explain connections |
| Scope | O09 transport access, O17 warning-days, O08 energy situation, O21 date summary and stories, O19 Lab baselines |
| Dependencies | M1–M3; D5 for O09; Statnett or ENTSO-E decision for O08 |
| Expected value | New lens families and grounded Lab exercises |
| Tasks | Per item, as in `10-cross-source-opportunities.md` |
| Acceptance | Each figure has method, source and status; no causal wording for side-by-side views; Lab runs from observed baselines stay `simulated` |
| Tests | Built-data reconciliation per item; Lab regression for baseline import |
| Failure conditions | Weights change under O09; warning archive months time out without filtering |
| Operations | Few runs a year (timetable), monthly (warnings) |
| Done when | Each capability shipped with methodology text |

## M6 — Experiments (time-boxed, any time after M1)

| Item | Pass to continue |
| --- | --- |
| O10 punctuality sampling for two weeks | Sampled on-time share within 5 points of published operator statistics |
| O18 pass closures (after DATEX access, D3) | One season collected with complete daily status |
| O25 Mapterhorn vs Kartverket DTM | Agreed height tolerance met in a test area |

## Immediate engineering candidates

Sufficiently checked to start now: **M0** (no new data), **O01/O02** from M1 (prototype and contract exist), and **O06** reservoirs as the first series (source and history confirmed).
