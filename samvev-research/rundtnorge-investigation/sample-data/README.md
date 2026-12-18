# Sample data

Small samples taken on 18 December 2026 to check schemas, sizes and caching headers. Hashes are of the full response as received (before any truncation noted in the file). Full request headers and response headers are in `../evidence/source-samples-index.json`.

| File | Request | Retrieved (UTC) | Bytes | SHA-256 | Terms |
| --- | --- | --- | --- | --- | --- |
| `entur-jp-departures-oslo-s` | https://api.entur.io/journey-planner/v3/graphql | 2026-12-18T16:57:09Z | 2,084 | `ecb13ab56b3e4bf5…` | NLOD 2.0, Entur |
| `entur-vehicles-oslo-bbox` | https://api.entur.io/realtime/v2/vehicles/graphql | 2026-12-18T16:57:10Z | 7,790 | `7181497181e7123b…` | NLOD 2.0, Entur |
| `entur-situations-sky` | https://api.entur.io/journey-planner/v3/graphql | 2026-12-18T16:57:11Z | 11,835 | `64e1ee4fb4c3ac57…` | NLOD 2.0, Entur |
| `met-locationforecast-bergen` | https://api.met.no/weatherapi/locationforecast/2.0/compact?lat=60.39&lon=5.32 | 2026-12-18T16:57:13Z | 37,056 | `7a971128c4f34aad…` | CC BY 4.0, MET Norway |
| `met-metalerts-current` | https://api.met.no/weatherapi/metalerts/2.0/current.json | 2026-12-18T16:57:15Z | 70,830 | `a9a0ce181b31aded…` | CC BY 4.0, MET Norway |
| `hvakosterstrommen-no1-today` | https://www.hvakosterstrommen.no/api/v1/prices/2026/12-18_NO1.json | 2026-12-18T16:57:18Z | 3,352 | `a1f2108e93c9a59b…` | Free use with attribution to hvakosterstrommen.no; underlying data ENTSO-E and Norges Bank |
| `statnett-overview` | https://driftsdata.statnett.no/restapi/ProductionConsumption/GetLatestDetailedOverview | 2026-12-18T16:57:22Z | 21,655 | `e271ab590abd012f…` | Statnett driftsdata; terms not found in this session (treat as unverified) |
| `nve-reservoir-statistics` | https://biapi.nve.no/magasinstatistikk/api/Magasinstatistikk/HentOffentligDataSisteUke | 2026-12-18T16:57:23Z | 2,462 | `e2dd2b897e20507c…` | NLOD 2.0, NVE |
| `nve-avalanche-regions-today` | https://api01.nve.no/hydrology/forecast/avalanche/v6.3.0/api/RegionSummary/Simple/1/2026-12-18/2026-12-18 | 2026-12-18T16:57:25Z | 22,769 | `73999ee3f50b58f9…` | NLOD 2.0, NVE |
| `avinor-flydata-bgo` | https://asrv.avinor.no/XmlFeed/v1.0?TimeFrom=1&TimeTo=4&airport=BGO&direction=D | 2026-12-18T16:57:27Z | 8,738 | `776884bf0dcf86d6…` | Stated as NLOD by RundtNorge; Avinor terms not checked in this session |
| `rainviewer-weather-maps` | https://api.rainviewer.com/public/weather-maps.json | 2026-12-18T16:57:35Z | 818 | `1a67cda2285319bb…` | RainViewer API terms (personal, educational and small community use) |
| `gbfs-oslo-discovery` | https://gbfs.urbansharing.com/oslobysykkel.no/gbfs.json | 2026-12-18T16:57:36Z | 634 | `7dc94e2df95c7e5f…` | NLOD 2.0, Urban Sharing |
| `gbfs-oslo-station-status` | https://gbfs.urbansharing.com/oslobysykkel.no/station_status.json | 2026-12-18T16:57:37Z | 77,913 | `b965e738336e845e…` | NLOD 2.0, Urban Sharing |
| `noaa-ovation-aurora` | https://services.swpc.noaa.gov/json/ovation_aurora_latest.json | 2026-12-18T16:57:32Z | 919,230 | `b476b4ae937cfddf…` | US Government work, public domain |
| `adsbfi-opendata-oslo-50nm` | https://opendata.adsb.fi/api/v2/lat/60.0/lon/10.8/dist/50 | 2026-12-18T16:57:31Z | 11,002 | `536a80aad0214032…` | adsb.fi open data terms: personal, non-commercial, attribution |

Not sampled: BarentsWatch AIS and Statens vegvesen DATEX (both need registered credentials), Sodir (already used by Samvev), Kartverket and Mapterhorn tiles (headers recorded only).
