# 08 — Map rendering and runtime performance

## The two engines side by side

| Topic | RundtNorge (verified in public JS) | Samvev (`SAMVEV@0a7671f`) |
| --- | --- | --- |
| Projection | Web Mercator (MapLibre) | Lambert azimuthal equal-area centred on 63° N 15° E, in km (`world.json`) |
| Basemap | Kartverket raster tiles recoloured per theme | Own painted landscape: land cover, tree cover, hillshade, 40,828 hexes, municipal polygons |
| Terrain | Mapterhorn DEM, MapLibre terrain, only when tilted | Optional WebGL surface from bounded Copernicus tiles, close-up pilots |
| Dynamic objects | deck.gl Icon, Text, Path, Trips, Scatterplot layers in a non-interleaved overlay | `app.registerOverlay` Canvas 2D layers drawn after the cached static map |
| Redraw | Continuous `requestAnimationFrame` loop (`render.js`) | On demand (`requestDraw`, `invalidate`); static layer cached offscreen |
| Many objects | No clustering; everything drawn at every zoom | Sites decluttered per zoom bucket (`ext/layers/model.js`); shelters summarised by county and municipality far out |
| Labels | deck.gl TextLayer; some overlap in dense cities (`v02`) | Banners and names drawn by Samvev's own code (`render/banners.js`) |
| Weather raster | RainViewer tiles, animated | None |
| Device pixels | Capped at 2 | Uses `dpr` |

## What the comparison shows

- **No case for replacing Samvev's engine.** Samvev's map is its identity, uses an equal-area projection suited to statistics, and already has an overlay API, on-demand drawing and decluttering. MapLibre does not support a custom LAEA frame. Nothing observed shows a deficiency in Samvev's engine for the data Samvev would add.
- **RundtNorge's continuous loop costs battery for little gain when nothing moves.** Samvev's on-demand model is better for mostly still data; a live layer would only need redraws when data or the time cursor changes, or a capped animation rate while playing.
- **RundtNorge's national view is a cloud of points.** At zoom 4 about 6,500 symbols show density but not meaning (E028). Samvev already prefers summaries far out (shelters by county and municipality). Any time-varying layer should follow that: municipality or region colouring far out, points only close in.
- **Freshness styling is the transferable rendering idea**: faded for stale, hollow for estimated, solid for observed (E018). Samvev can apply the same convention to observed, estimated, modelled and simulated values.

## Options for Samvev

| Option | Verdict | Reason |
| --- | --- | --- |
| Improve the existing engine | Yes, small | Add a shared "observation overlay" on `registerOverlay` with zoom-dependent aggregation and status styling |
| Add a second renderer (deck.gl, MapLibre) | No | Different projection, extra dependency, no shown need |
| Better geographic asset generation | Already strong | Keep build-time generation |
| Separate static and dynamic drawing | Already done | Static cache + overlays |
| Viewport-dependent loading | Partly done (terrain tiles, lazy data) | Apply to observation partitions by time window, not by space, at Samvev's sizes |
| Reusable object abstractions | Yes | One selectable-object interface for the unified card (see `09-ux-and-interaction.md`) |
| Time-aware drawing | Yes | Layers read the shared cursor; recolouring existing municipality polygons is cheap |
| Performance instrumentation | Yes, extend | `tests/perf.py` and `docs/perf/*.json` exist; add overlay and cursor cases |

## Experiments to run before building

Run on the existing perf harness, desktop and 4× CPU throttle, release build.

| ID | Question | Method | Pass |
| --- | --- | --- | --- |
| RX-1 | How many point symbols can a Canvas overlay carry? | Synthetic overlay with 500, 2,000 and 7,000 symbols at national, regional and city zoom; record frame time over 5 s of panning | ≤ 16 ms median at 2,000 on desktop; ≤ 33 ms at 4× CPU |
| RX-2 | Does a time-cursor change stay cheap? | Recolour 745 municipality polygons from a daily series while scrubbing 30 steps | ≤ 50 ms per step at 4× CPU; static cache not rebuilt |
| RX-3 | Does aggregation beat points far out? | Same synthetic data as municipality colours vs points at zoom of the whole of Scandinavia | Aggregated view faster and passes RX-1 limits |
| RX-4 | Memory for a year of daily series | Load 12 monthly partitions of 745 × 30 values | < 20 MB JS heap increase |
| RX-5 | Phone | RX-1 and RX-2 with an iPhone 13 profile and a physical mid-range Android | No dropped input; first paint unchanged within 50 ms of current |

If RX-1 fails at 2,000 symbols, that is a reason to keep point layers close-in only, not to replace the engine.
