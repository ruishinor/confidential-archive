# Research state — RundtNorge investigation for Samvev

Started and completed 18 December 2026. This file says where the work stands, so it can be picked up without repeating anything.

## Baseline

| Item | Value |
| --- | --- |
| Samvev repository | `ruishinor/SAMVEV`, public (changed from private by the owner during this session), `main` at `0a7671f` |
| Samvev live demo | https://samvev-web.vercel.app/ (static Vercel deployment) |
| Research location | `ruishinor/confidential-archive` (private), `samvev-research/rundtnorge-investigation/`, branch `charlie/eloquent-faraday-03v5nb`, draft PR #1 |
| RundtNorge build observed | `rn-build` `d03c42dd4d31` |
| Network | Allowed for this work by the owner: `rundtnorge.no`; tile hosts `cache.kartverket.no`, `tiles.mapterhorn.com`, `tilecache.rainviewer.com`, `kamera.atlas.vegvesen.no`; APIs `api.entur.io`, `api.met.no`, `www.hvakosterstrommen.no`, `driftsdata.statnett.no`, `opendata.adsb.fi`, `asrv.avinor.no`, `flydata.avinor.no`, `api01.nve.no`, `biapi.nve.no`, `services.swpc.noaa.gov`, `api.rainviewer.com`, `gbfs.urbansharing.com` |

## Rules followed

- `robots.txt` on rundtnorge.no disallows `/api/`. API traffic was observed only as produced by ordinary use of the page in a browser.
- RundtNorge's JavaScript is not stored here. Notes describe behaviour and cite file names and the build ID.
- Third-party payloads are kept only as small samples with their terms noted; adsb.fi as a field list.
- Samvev was read only. No Samvev files, branches or deployments were changed.
- `ruishinor/nordicciv-private` was read (README, AGENTS, RIGHTS, planning) to find the research location; nothing was written there.

## Stage log

| Stage | Status | Output |
| --- | --- | --- |
| R0 Orientation | Done | Baseline above; E001–E019 |
| R1 Application reconnaissance | Done | `02`; screenshots; E020–E028 |
| R2 Technical and source reconnaissance | Done | `03`, `04`, `evidence/client-protocol-notes.md` |
| R3 Source verification | Done | `05`, `sample-data/`, E029–E038, E044–E045 |
| R4 Architecture, replay, rendering, cost | Done | `04`, `07`, `08`, `12` |
| R5 Samvev reconciliation | Done | `09`, `10`, `11`; E040–E043 |
| R6 Opportunity assessment | Done | `13`, `16`, prototype run (E039) |
| R7 Roadmap and executive assessment | Done | `14`, `15`, `18`, `01`, `README.md` |

## How the browser sessions were run

Playwright with the pre-installed Chromium, headless, software WebGL. An init script wrapped `EventSource` and `fetch` to count message types and decoded bytes and keep a few samples in memory; Chrome DevTools Protocol counted encoded bytes. Selections were made with the page's own `NL.select()` after locating objects with `NL.map.project()`, which is what a click does. Desktop 1440×900 at device scale 1; phone with Playwright's iPhone 13 profile. Scripts were kept in the session scratch area and are not part of the archive; the method is fully described here and in `evidence/measurements.json`.

## Not done, and why

| Item | Reason | What would resolve it |
| --- | --- | --- |
| RX-1 to RX-5 performance experiments | Need Samvev's perf harness on a built candidate and a physical phone | Run at the start of M3 |
| BarentsWatch AIS and Vegvesen DATEX samples | Registered credentials needed | Only if D3 says so |
| ENTSO-E sample | Token needed | D3 |
| Avinor, Statnett and Mapterhorn terms at source | Provider pages not reachable or not found | D4, U3, U7 |
| Server internals of RundtNorge | Not public; would not change recommendations | None |

## Blockers

None for the research. Implementation needs owner decisions D1 (storage) and, for some items, D3–D5 (`18`).

## Next defensible action

Start M0 in a Samvev PR (status convention, freshness line, search types, menu counts, context action), and in parallel port the acquisition prototype into `pipeline/` (O01, O02) once D1 is decided.
