# RundtNorge investigation for Samvev

Research on https://rundtnorge.no/ (a live map of Norway) and what Samvev can learn from it. Carried out on 18 December 2026 against RundtNorge build `d03c42dd4d31` and Samvev `main` at `0a7671f`. Kept in this private archive because it contains internal assessments and an unpublished roadmap (Samvev's AGENTS.md).

Start with `01-executive-assessment.md`. `00-research-state.md` says what was done and what is next.

## Files

| File | What it holds |
| --- | --- |
| `00-research-state.md` | Stage log, rules followed, blockers, next actions |
| `01-executive-assessment.md` | Answers to the brief, top findings and opportunities, decisions |
| `02-application-reconnaissance.md` | Layout, capability inventory, freshness and error states, screenshots index |
| `03-technical-findings.md` | Delivery, front end, real-time protocol, what is verified and what is inferred |
| `04-architecture-and-data-flow.md` | Annotated data flow, boundaries, plausible server layouts |
| `05-data-source-register.csv` | 32 sources with access, terms, format, cadence, history, volume, fit for Samvev |
| `06-data-acquisition-patterns.md` | Ten acquisition patterns and cross-cutting rules |
| `07-temporal-architecture.md` | How RundtNorge's replay works; time design for Samvev; size estimates |
| `08-geospatial-rendering.md` | Engine comparison; experiments RX-1 to RX-5 |
| `09-ux-and-interaction.md` | Interaction assessment; patterns; wireframes A–C |
| `10-cross-source-opportunities.md` | Combined-source capabilities X1–X7 and dropped ideas |
| `11-samvev-gap-analysis.md` | Samvev's position on 33 findings; reusable infrastructure |
| `12-cost-and-sustainability.md` | Four operating levels with measured inputs |
| `13-opportunity-register.csv` | 27 opportunities, scored on the brief's seven weighted criteria |
| `14-recommended-architecture.md` | Target architecture, observation record, dataset registry |
| `15-implementation-roadmap.md` | Milestones M0–M6 with acceptance and failure conditions |
| `16-validation-report.md` | Checks made, their limits, challenges, removed ideas |
| `17-evidence-register.csv` | 45 numbered observations with source and method |
| `18-outstanding-uncertainties.md` | Owner decisions D1–D7 and open questions |
| `diagrams/` | Mermaid sources for the RundtNorge data flow and the proposed Samvev architecture |
| `evidence/` | Headers, page text extracts, protocol notes, measurements, UI text capture, sample index |
| `screenshots/` | 22 JPEG screenshots (desktop and phone); names starting with `d` have no basemap |
| `sample-data/` | Small upstream samples with retrieval time, hash and terms (`sample-data/README.md`) |
| `prototypes/` | `snapshot_series.py` and its run log and sample records |

## Traceability

Observation (E… in `17`) → finding (`02`–`12`) → Samvev position (G… in `11`) → opportunity (O… in `13`) → milestone (M… in `15`) → acceptance and validation (in `15` and `16`).

## Rights and handling

- RundtNorge's scripts were read but not copied; notes describe behaviour.
- `/api/` traffic was observed only from ordinary use of the page (`robots.txt` disallows crawling it).
- Screenshots show RundtNorge's interface and Kartverket map tiles (© Kartverket, CC BY 4.0) for research reference only.
- Samples keep the provider's terms (see `sample-data/README.md`). The adsb.fi sample is reduced to a field list.
- No credentials were used or stored.

## Reproducing

- Browser sessions: Playwright Chromium, 1440×900 and iPhone 13 profile, scripts described in `00-research-state.md`.
- Source samples: one request per endpoint listed in `evidence/source-samples-index.json`.
- Prototype: `python3 -I prototypes/snapshot_series.py <store-dir> --cycles 3 --wait 15`.
