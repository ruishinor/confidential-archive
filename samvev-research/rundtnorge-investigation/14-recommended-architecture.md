# 14 — Recommended architecture for Samvev

The aim is to add time and a few changing sources to Samvev without giving up what works: prepared files, a static site, its own map, and strict separation of observed and simulated values. Diagram source: `diagrams/samvev-target-architecture.mmd`.

```text
 SCHEDULED JOB (GitHub Actions, public runners; secrets in Actions only)
 ┌───────────────────────────────────────────────────────────────────────────────┐
 │ Adapters per source family (P1 publication schedule, P2 conditional, P5 reduce)│
 │   prices · reservoirs · warnings · timetable (bounded) · production · …        │
 │        │                                                                       │
 │        ▼                                                                       │
 │ Raw bodies by SHA-256 + append-only acquisition log   (kept 90 days, private)  │
 │        │                                                                       │
 │        ▼                                                                       │
 │ Observation records (contract O02)  → validator (existing check.py style)      │
 │        │                                                                       │
 │        ▼                                                                       │
 │ Derived series per dataset per month + manifest (sources, hashes, gaps)        │
 └────────┬──────────────────────────────────────────────────────────────────────┘
          │ publish (past months immutable, current month short cache)
          ▼
   OBJECT STORAGE, public read (decision D1)          EXISTING BUILD (unchanged)
          │                                            python -m pipeline → web/data, tiles
          │                                            sources.json and Almanac list the new series
          ▼                                                   │
 BROWSER (static Samvev on Vercel) ◄──────────────────────────┘
 ┌───────────────────────────────────────────────────────────────────────────────┐
 │ Dataset registry: id, geography key, cadence, temporal support, status, terms  │
 │ Time cursor (hash t=) ── Timeline lens · Daylight · land history · new series  │
 │ Loader: lazy monthly partitions for the cursor window; "Data unavailable"     │
 │ Observation overlay: region/municipality colours far out, points close in     │
 │ Inspector adapters: same card frame, freshness line, status words             │
 │ Simulation Lab: may start from observed values (copied with provenance);      │
 │                 outputs stay "simulated", never written to observed series    │
 └───────────────────────────────────────────────────────────────────────────────┘
```

## The "geographic observation layer" hypothesis

The brief asked whether one shared layer should span static entities, periodic observations, moving transport objects, events, temporal observations, statistics, derived values and simulated conditions.

| Kind | In the shared record? | Reason |
| --- | --- | --- |
| Static entities (municipalities, regions, sites, shelters) | No — referenced by key | They already have stable contracts; wrapping them adds churn |
| Periodic observations (prices, reservoirs, production) | Yes | Same questions: where, what, when, how sure, from whom |
| Events with intervals (warnings, closures, disruptions) | Yes | Valid interval plus place |
| Aggregate statistics (annual SSB, SCB, DST figures) | Not now | Existing lens and city contracts work; could map later |
| Derived values (access shares, warning-days) | Yes, with `status: estimated` or `modelled` and method reference | Makes method visible |
| Simulated values (Lab outputs) | Same shape, separate store, `status: simulated` | Enables side-by-side display without mixing |
| Moving transport objects | No | Not adopted (O22) |

So the hypothesis holds in a narrower form: **one record contract and one time model** for changing values, events, derived and simulated results — not a single store for everything.

## Observation record (draft `samvev-observation/0`)

| Field | Required | Meaning |
| --- | --- | --- |
| `dataset` | yes | Registry ID, for example `reservoir_filling_weekly` |
| `place` | yes | `{kind: municipality \| region \| price_zone \| station \| area \| point, id?, lon?, lat?, bbox?}`; IDs use Samvev's existing keys where they exist |
| `phenomenon` | yes | What is measured or stated |
| `value` | yes (may be `null`) | Number, category or text; `null` means missing, never zero |
| `unit` | yes | Unit string or `category` |
| `valid_from`, `valid_to` | one of these or `observed_at` | When the value applies (ISO 8601 with offset) |
| `observed_at` | see above | Instant of measurement |
| `published_at` | if known | When the provider published it |
| `retrieved_at` | yes | When Samvev fetched it |
| `status` | yes | `published`, `observed`, `forecast`, `warning`, `estimated`, `modelled`, `simulated` |
| `method` | for derived | Short method ID with a methodology link |
| `provenance` | yes | `{url, sha256, licence, attribution}` |

The prototype writes records close to this shape (`prototypes/run-2026-12-18/observations.sample.jsonl`).

## Dataset registry entry

```json
{
  "id": "reservoir_filling_weekly",
  "geography": "price_zone",
  "cadence": "P1W",
  "temporal_support": "weekly",
  "status": "published",
  "first": "1995-01-08",
  "partitions": "reservoir_filling_weekly/{YYYY}-{MM}.json",
  "manifest": "reservoir_filling_weekly/manifest.json",
  "source_ids": ["nve_magasinstatistikk"],
  "attribution": "NVE, NLOD 2.0"
}
```

## What this deliberately leaves out

- No live server, no streaming, no user accounts.
- No tracking of individual vehicles, ships or aircraft.
- No credentials in browser code; keyed sources are fetched by the scheduled job only.
- No change to Samvev's map engine, projection or existing data contracts.
- No new runtime library.

## Fit with existing decisions

- Prepared files remain the rule; the client fetches small prepared partitions instead of calling providers.
- Provenance extends the existing manifest model.
- Observed and simulated stay separate, now with the same record shape on both sides.
- Publication follows AGENTS.md: derived files only, attribution with each dataset, disclosure review for any infrastructure combination.
