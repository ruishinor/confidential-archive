# Research state — RundtNorge investigation for Samvev

Started 18 December 2026. This file says where the work stands, so it can be picked up without repeating anything.

## Baseline

| Item | Value |
| --- | --- |
| Samvev repository | `ruishinor/SAMVEV`, public (changed from private by the owner during this session), `main` at `0a7671f` |
| Samvev live demo | https://samvev-web.vercel.app/ (static Vercel deployment) |
| Research location | `ruishinor/confidential-archive` (private), `samvev-research/rundtnorge-investigation/`, branch `charlie/eloquent-faraday-03v5nb` |
| RundtNorge build observed | `rn-build` `d03c42dd4d31` (18 December 2026) |
| Network | `rundtnorge.no` added to the session's allowed hosts by the owner. Upstream source hosts are not allowed in this environment unless listed in a later entry. |

## Rules followed

- `robots.txt` on rundtnorge.no disallows `/api/`. API traffic was only observed as produced by ordinary use of the page in a browser. No crawling of `/api/`.
- Raw RundtNorge JavaScript is not stored here. Notes describe behaviour and cite file names and the build id.
- Third-party payloads are kept only as small samples with their licence noted.

## Stage log

| Stage | Status | Notes |
| --- | --- | --- |
| R0 Orientation | Done | Samvev docs, data contracts, Simulation Lab, extension architecture and roadmap handoff read. RundtNorge front page, `/om`, `/personvern`, sitemap and public JS read. |
| R1 Application reconnaissance | In progress | |
| R2 Technical and source reconnaissance | In progress | Client protocol, replay format and rendering stack read from public JS (E011–E017). |
| R3 Source verification | Not started | |
| R4 Architecture, replay, rendering, cost | Not started | |
| R5 Samvev reconciliation | Not started | |
| R6 Opportunity assessment | Not started | |
| R7 Roadmap and executive assessment | Not started | |

## Blockers

- Upstream source APIs (Entur, MET, BarentsWatch, Avinor, Vegvesen, NVE, Statnett, hvakosterstrommen) are not reachable from this environment without further host approval.
- No public roadmap issues or milestones in `ruishinor/SAMVEV`. The handoff names a ChatGPT Space tracker as the live queue; it is not reachable from here.

## Next action

Run a recorded browser session on desktop and phone layouts, capture screenshots, network hosts, message sizes and the replay index.
