# RundtNorge client protocol and message shapes

Read from the public, unminified scripts served with build `d03c42dd4d31` on 18 December 2026, and checked against traffic recorded during ordinary use of the page. File names refer to `https://rundtnorge.no/js/<file>`. The scripts themselves are not stored here.

## Transport

| What | How (file) | Checked in traffic |
| --- | --- | --- |
| Live updates | `EventSource('api/stream')` with events `hello` (build id), `feed`, `status`, `clock` (`web-api.js`) | Yes: 1 hello, 643 feed, 91 status, 13 clock messages in 172 s |
| First state | `GET api/init` after the stream opens, so nothing in between is lost (`web-api.js`) | Yes: 5.2 MB decoded JSON, 1.1 s |
| Lookups | `POST api/svc/<name>` with a JSON body for journey, departures, stops, geocode, reverse, forecast, airport, offshore, power, aircraft, cabins, ferryQuays (`web-api.js`) | Yes: geocode, power (737 KB), offshore (607 KB), cabins (110 KB), ferryQuays (30 KB) |
| Replay archive | `GET api/replay/index`, `GET api/replay/hour?h=YYYY-MM-DDTHH` (binary) (`web-api.js`, `replay.js`) | Yes |
| Clock | `GET api/clock`; the header clock shows Oslo time and LIVE or the replay time | Yes |

## Live update encoding (`web-api.js`, comments say the server side is `server/codec.js`)

- Each moving object gets a small numeric handle. The full object is sent once; after that only what changed.
- Position rows: `[handle, lat × 1e5, lon × 1e5, t]`, where `t` counts 100 ms steps from a per-message `t0`. If slow fields changed (for example bearing, delay, altitude, last seen), a bitmask follows with only those values.
- `p` carries other field patches (next stop, status). `gone` lists removed handles.
- Every message has `seq`. A message older than the snapshot is ignored; a gap starts a fresh `api/init` snapshot. A row with a timestamp older than the stored one is dropped.
- Unknown handles also trigger a fresh snapshot.
- Slow sources (roads, disruptions, alerts, road weather, flights, radar, bikes) are sent as plain JSON.

## Client behaviour around the stream

- A tab hidden for 60 s closes the stream; it reopens and resyncs when shown.
- On HTTP 429, 502 or 503 the browser closes the stream permanently, so the page retries after a random 5–30 s and shows "High demand right now – reconnecting automatically shortly…".
- When `hello.build` differs from the page's `rn-build`, the page reloads, at most 3 times in 10 minutes.
- `?self=1` marks the owner's browser so the server counts its visits separately.

## Motion (`store.js`, `render.js`)

- Each object keeps its last fix, a velocity and a short trail (transit 300 s, ship 1,200 s, plane 300 s).
- Between reports objects are carried forward along their course and glide to a new report over 1.4 s.
- Speeds are capped per mode (for example bus 30 m/s, rail 70 m/s, ferry 18 m/s).
- Transit is drawn faded when the trip is finished or no report has arrived for 3 minutes. Oslo vehicles placed from the timetable are drawn hollow.

## Replay (`replay.js`)

- Snapshot of every moving object every 30 s.
- Website archive files (`RNR1`): 4-byte magic, uint32 metadata length, JSON array of `[id, kindCode, details]`, uint32 snapshot count, then per snapshot float64 time, uint32 count and five packed arrays: int32 object index, float32 x, float32 y, int16 heading, uint8 flags (moored, has heading). 15 bytes per object per snapshot.
- Playback interpolates linearly between two snapshots. When two snapshots are more than 5 minutes apart, objects jump instead of gliding.
- Trails come from earlier snapshots. Bikes and cameras show their current state during replay.
- Opening Rewind loads the latest 2 hours. The archive picker groups hours by Oslo day and loads a 2-hour window.
- Settings say a local replay buffer uses about 15 MB of memory per hour (1, 3 or 6 hours).
- The server index reported `intervalMs` 30,000, `keepDays` 90, 406 hours and `totalMB` 2,752.1. The script comment says 30 days, so the retention setting appears to have changed.

## Share links (`web-api.js`)

`#@lat,lon,zoom z[,pitch p][,bearing b]&lag=<layers>&vis=<selected id>&f=1&bare=1&t=<unix seconds>`. Layer keys are checked against a fixed list; `t` opens replay at that time.

## Basemap and layers (`map.js`, `theme.js`, `render.js`)

- MapLibre GL JS 5.24 with a raster basemap from Kartverket's WMTS cache (`topo`, Web Mercator, 256 px PNG).
- Themes recolour the raster with MapLibre raster paint properties (brightness, hue rotation, saturation, contrast, opacity).
- Terrain: Mapterhorn Terrarium WebP tiles as `raster-dem` (512 px, maxzoom 12, exaggeration 1.35), turned on only when the map is tilted. A separate hillshade raster.
- Rain radar: RainViewer raster frames (512 px, maxzoom 6), animated.
- Alerts, hazards, roads: MapLibre GeoJSON layers.
- Moving objects, airports, tolls, passes, labels and trails: deck.gl 9.4 layers (Icon, Text, Path, Trips, Scatterplot, Line) in a `MapboxOverlay` that is not interleaved, with device pixel ratio capped at 2.
- No marker clustering. At national zoom all objects are drawn as small symbols.

## Feed message shapes seen

| Source key | Shape | Upstream it matches |
| --- | --- | --- |
| `transit` (compact) | id, mode, line, destination, delay, bearing, status (`IN_PROGRESS`, `ASSIGNED`, `COMPLETED`), journey | Entur real-time vehicles (status text: "Live push from Entur") |
| `oslo` (compact, every 4 s) | `o:RUT:ServiceJourney:…`, line, lineName, dest, delay, `rt`, `scheduled: true`, nextStop | Ruter timetable plus delay predictions via Entur |
| `ships` (compact) | position, speed over ground, course, status, seen | Kystverket AIS via BarentsWatch |
| `planes` (compact) | position, altitude, track | adsb.fi |
| `flights` | per airport board: uid, flight id, airline, direction, other airport, scheduled, status code and time, gate, belt, delayed, international | Avinor flight data XML (same fields as `asrv.avinor.no/XmlFeed/v1.0`) |
| `radar` | 13 frames `{time, url}` | RainViewer `weather-maps.json` |
| `alerts` | GeoJSON with CAP identifiers `2.49.0.1.578.0.…`, event, level text | MET Norway MetAlerts |
| `roadweather` | station id, name, air and road temperature, wind, gust, humidity, precipitation, visibility, time | Statens vegvesen road weather (DATEX) |
| `roads` | GeoJSON lines: kind (roadworks, closure, incident, conditions), severity, text, road number, start and end | Statens vegvesen traffic situations (DATEX) |
| `disruptions` | situation id, codespace, severity, summary, validity, affected lines and journeys | Entur SIRI-SX situations |
| `bikes` | station id, capacity, bikes, docks, active | GBFS from Urban Sharing |

Status messages name the source, a state, a plain sentence and a count, for example "748 Ruter vehicles placed from the timetable, 742 with live delay predictions" and "Avinor: 980 flights at 43 airports".
