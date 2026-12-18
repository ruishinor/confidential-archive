# 18 — Open questions and owner decisions

## Owner decisions needed

| ID | Decision | Options | Recommendation | Blocks |
| --- | --- | --- | --- | --- |
| D1 | Where time series are published | Object storage with public read (for example a bucket on an existing account); GitHub release assets; a separate static host | Object storage with immutable monthly files | O03, then O06, O07, O17 |
| D2 | Should Samvev ever run a live server? | No (static only); later, for a specific purpose | No, for now | O22 stays rejected |
| D3 | Register for keyed sources | ENTSO-E token (prices and generation for SE and DK); Vegvesen DATEX credentials (passes); BarentsWatch (not recommended) | ENTSO-E yes; DATEX only if O18 is wanted | O07 (SE/DK), O18 |
| D4 | Avinor flight data reuse | Confirm Avinor's terms for the XML feed; Samvev's docs still list Avinor as pending | Confirm before any airport punctuality series | Possible airport extension of O10 |
| D5 | Population weights for access analysis | Current weights vs the GISCO/census replacement planned in `nordicciv-private` | Follow the existing replacement plan; do not start O09 on weights that may change | O09 |
| D6 | Build-time overview pages | Publish per-municipality HTML or not | Defer | O24 |
| D7 | Research location | This research is in the private `confidential-archive` at the owner's request; Samvev's repository is now public | Keep here; transfer only named findings to public docs after review | Any public write-up |

## Open questions

| ID | Question | Why it matters | How to resolve |
| --- | --- | --- | --- |
| U1 | ~~Does MET keep a queryable archive of past warnings?~~ Resolved: yes, monthly archive Jan 2019 – Apr 2026, updated yearly (E044) | O17 can start with history | Test one month; large months need filtering |
| U2 | ~~How far back does NVE's reservoir series go?~~ Resolved: weekly from 8 Jan 1995 to 13 Dec 2026 (E045) | O06 can compare with 30 years | — |
| U3 | Are Statnett's `driftsdata` endpoints meant for reuse? | O08 stability | Look for terms; prefer ENTSO-E if none |
| U4 | Do Nordic day-ahead files now carry 15-minute values everywhere? | hvakosterstrommen's file had 24 hourly values; ENTSO-E may have 15-minute resolution | Compare one day across both sources |
| U5 | Swedish and Danish equivalents for reservoirs and timetables | Scandinavian scope of O06 and O09 | Check Energiföretagen and Trafiklab / Rejseplanen terms |
| U6 | Canvas overlay limits on phones | Whether point layers are viable beyond close-up | RX-1 and RX-5 |
| U7 | Mapterhorn upstream for Norway | Whether it adds detail over Samvev's current terrain sources | O25 bounded comparison |
| U8 | RundtNorge server design | No effect on recommendations | None; stopped deliberately |
| U9 | Whether Cloudflare will cache RundtNorge's immutable archive files | No effect on Samvev | None |
| U10 | Police, ambulance and military aircraft on RundtNorge | Only relevant as a reason Samvev should not show unfiltered ADS-B, which stands on terms alone | None |
| U11 | Repository visibility history | AGENTS.md says the repository is public by owner decision; at session start the API reported private, later public | Owner to confirm intended state |
