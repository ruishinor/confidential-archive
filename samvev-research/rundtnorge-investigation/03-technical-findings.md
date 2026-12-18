# 03 — Technical findings

Labels used below:

- **Verified**: read in the public scripts and seen in recorded traffic.
- **Observed**: seen in traffic or on screen only.
- **Documented**: stated by RundtNorge or a provider.
- **Inferred**: reasoned from the above; strength given.

The protocol detail is in `evidence/client-protocol-notes.md`; measured figures are in `evidence/measurements.json`.

## Delivery

| Finding | Status | Evidence |
| --- | --- | --- |
| Served through Cloudflare (HTTP/2, zstd for HTML, gzip for API), `cache-control: no-cache` on HTML and API | Observed | E004, E023 |
| One server in Oslo fetches the sources and passes the data on to all viewers; it also forwards searches, journeys, departures and point forecasts to Entur, Kartverket and MET | Documented | E008 |
| Browser loads only from its own origin plus Kartverket tiles, Mapterhorn terrain, RainViewer radar, Vegvesen camera images and video, Planespotters photos and Wikimedia images (enforced by Content-Security-Policy) | Verified | E005 |
| No service worker; no offline mode | Observed | E022 |
| No cookies set by the site; settings and favourites in `localStorage` (`nl.settings`, `nl.mine`) | Documented and observed | E008, E022 |
| `robots.txt` disallows `/api/` | Observed | E009 |
| Server-rendered overview pages with live counts (for example "139 aircraft in the air now") | Observed | E010 |

## Front end

| Finding | Status | Evidence |
| --- | --- | --- |
| 32 plain deferred scripts sharing a global `NL` namespace, no bundler, cache-busted with `?v=<build>`; 684 KB uncompressed in total | Verified | E006 |
| MapLibre GL JS 5.24 for the basemap, terrain, radar and GeoJSON layers; deck.gl 9.4 overlay (not interleaved) for moving objects, symbols, labels and trails | Verified | E016, E017 |
| Same front end runs in an Electron desktop app; `web-api.js` stands in for the desktop bridge on the website | Verified | E019 |
| Dead reckoning with per-mode speed caps and a 1.4 s glide to new reports | Verified | client-protocol-notes |
| Themes recolour a raster basemap with MapLibre raster paint properties | Verified | client-protocol-notes |
| hls.js 1.7.4 for road camera video | Verified | E006 |
| Accessibility: keyboard shortcuts for every main view, reduced-motion setting, `role="status"` on the connection banner; map objects reachable by keyboard only through search | Observed | E024, help text |

## Real-time distribution

| Finding | Status | Evidence |
| --- | --- | --- |
| Server-Sent Events, not WebSocket or polling | Verified | E011 |
| Snapshot (`api/init`, 5.2 MB decoded) then sequence-numbered deltas; gap or unknown handle triggers a new snapshot | Verified | E011, E022 |
| Compact position rows: handle, lat and lon × 1e5, time in 100 ms steps, bitmask for changed slow fields | Verified | E011 |
| About 8.9 KB/s gzip on the wire, about 32 MB per hour per open tab | Observed | E021 |
| Background tab closes the stream after 60 s; jittered reconnect on 429/502/503 | Verified | E012 |
| Oslo vehicles placed from the timetable are resent every 4 s as full lists (1.13 MB decoded in 172 s, 27% of the stream) | Observed | E021 |

## Server side

None of the server code is public. What can be said:

| Finding | Status | Basis |
| --- | --- | --- |
| Server encodes the stream in a module named `server/codec.js` | Documented (comment in `web-api.js`) | E011 |
| Server keeps the full current state in memory to answer `api/init` at any moment | Inferred, strong | Snapshot plus `seq` design |
| Server is a Node.js process sharing source adapters with the Electron app | Inferred, moderate | Shared front end; Electron's main process answers the same `nlApi` calls; desktop app records replay locally |
| Entur vehicles arrive by push subscription | Inferred, moderate | Status text "Live push from Entur"; Entur documents a WebSocket subscription |
| Oslo vehicles are interpolated along Ruter timetable shapes using live delay predictions | Documented | /om and help text |
| Replay archive stored as hourly files on local disk, about 6.8 MB per hour | Inferred, strong | `totalMB`, hourly keys, `immutable` caching |
| Cloudflare does not cache the archive files despite `immutable` headers | Observed | `cf-cache-status: DYNAMIC` |

## Data quality handling seen in the client

- Out-of-order rows are dropped by timestamp; missing sequence numbers force a fresh snapshot.
- Speeds above a mode's limit are not trusted for extrapolation.
- Some operators report "actual" times for stops not yet reached, so the next stop is chosen by expected time (`journey.js`).
- Objects without a report for 3 minutes are drawn faded and the card explains why.
- Ships at anchor or moored are drawn faded; they can be hidden.

## What could not be established

- Server language, hosting provider beyond "a server in Oslo", process layout, database (if any), source polling intervals except the Oslo 4 s cadence.
- Whether the archive is compressed on disk (6.8 MB/hour stored against 11–15 MB/hour decoded suggests it is, or that the served files include extra metadata).
- Capacity: the high-demand banner exists, so overload has happened, but no numbers are public.

Further effort on these points would not change any recommendation in this research, so it was not pursued.
