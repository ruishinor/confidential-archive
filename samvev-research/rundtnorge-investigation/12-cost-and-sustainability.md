# 12 — Cost and sustainability

Measured inputs (E021–E023, E031–E039) and Samvev's own constraints (E042: Vercel daily deployment quota, HTTP 402 recorded). Prices of hosting services are indicative and change; check before deciding.

## What RundtNorge's model costs to run

| Item | Measured or derived |
| --- | --- |
| Outbound stream per open tab | About 8.9 KB/s gzip, 32 MB per hour |
| First load per visit | 5.2 MB snapshot decoded (gzip on the wire), plus tiles straight from Kartverket and Mapterhorn |
| Replay archive | About 6.8 MB per hour on disk, 163 MB per day, 59 GB per year; 90-day setting ≈ 15 GB |
| Replay downloads | 11–15 MB decoded per hour file; not cached by Cloudflare at observation time |
| Upstream requests | One set for all viewers; independent of audience size |
| Operations | Always-on process, a dozen-plus source adapters, registered credentials (AIS, DATEX), permissions (adsb.fi, RainViewer), moderation of user postcards |

Bandwidth grows with viewers × hours. At 100 viewers for 8 hours a day the stream alone is about 25 GB a day, roughly 770 GB a month.

## Four levels for Samvev

| Level | Set-up | Data kept | Monthly cost (indicative) | Operating burden |
| --- | --- | --- | --- | --- |
| 1. Personal development | Run `prototypes/snapshot_series.py` or a pipeline command by hand or on a local schedule | MBs | None | None |
| 2. Public prototype | Scheduled GitHub Actions job (public repository runners) acquires, normalises and writes monthly partitions to object storage with public read; the static site fetches them | A few MB a year (see `07`) | None at this size on common free tiers | Low: one job, one freshness check |
| 3. Modest recurring public use | As level 2, plus a status file per run, alerts when a series is late, and a second storage copy | Same | Low single digits of euros, if any | Low to medium: source changes need adapter fixes a few times a year |
| 4. Live tracking, wider coverage | RundtNorge-style server: always-on VM, SSE fan-out, archive disk, credentials, monitoring | Tens to hundreds of GB a year | Tens of euros for a VM with generous traffic; more on metered clouds | High: 24/7 process, adapters for many sources, capacity peaks |

## Constraints that shape the choice

- **Redeploying for data is not viable.** Samvev has hit a daily deployment quota (E042). Frequently updated data must live outside the deployment (object storage, or a separate static host) and be fetched by the client.
- **Do not commit time series to git.** Hourly or daily commits would bloat a public repository's history; use storage with immutable past partitions.
- **Public repository means public logs.** Credentials belong in Actions secrets, never in logs, URLs or files; derived outputs only.
- **Scheduled jobs are not punctual.** GitHub's scheduler can delay or skip runs. Design for "eventually complete" with gaps recorded, which the append-only log already does.
- **Rights travel with data.** adsb.fi and RainViewer permissions given to RundtNorge do not extend to Samvev. ENTSO-E needs a token; Avinor reuse is still an open question in Samvev's own docs.

## Failure isolation

- One job per source family, so a broken adapter stops only its own series.
- The client treats every observation layer as optional, as the extension loader already does with missing modules.
- Each partition carries its manifest; a layer shows "Data unavailable for this date" rather than failing the map.

## Long-term burden

Most effort goes into keeping adapters working when providers change formats (Statnett's undocumented endpoint is the highest risk; Entur and MET publish versioned APIs). Level 2 keeps that burden to a handful of adapters. Level 4 multiplies it and adds round-the-clock operations for a feature set that does not serve Samvev's exploratory purpose.

**Recommendation:** level 2 now, level 3 when a series is used in the product, level 4 only after a separate owner decision with a reason beyond imitation.
