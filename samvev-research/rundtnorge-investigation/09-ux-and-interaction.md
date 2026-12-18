# 09 — Interaction design

Based on the desktop and phone sessions (E024–E028) and Samvev's current interface (`SAMVEV@0a7671f`, README feature inventory, recent PRs #86 and #87 on lens picker and mobile navigation).

## Assessment of RundtNorge

| Aspect | Rating | What was seen |
| --- | --- | --- |
| Discoverability | Good | Rail labels under icons; quick-toggle bar; help lists every shortcut; empty search offers places |
| Learnability | Good | Symbols explained in help in one paragraph each; cards use the same layout everywhere |
| Efficiency | Very good | `/` search, single-key views (L, N, M, C, P, O, R, T, H, F), right-click actions, Follow |
| Cognitive load | Mixed | Calm themed basemap, but national view is a dense cloud of symbols; many layers on by default |
| Information hierarchy | Good | Card: name and type → two-column key figures → notices → actions; power view leads with one sentence |
| Progressive disclosure | Good | Five stops then "Show 66 more"; drawers one at a time; phone sheet half-open with "Drag up for more" |
| Visual consistency | Good | One card frame, one badge style, theme colours applied to the basemap too |
| Touch ergonomics | Mixed | Bottom navigation 76×54 px is good; quick toggles 36×32, language 32×32 and LIVE/Rewind 26 px tall are under 44 px (E027) |
| Accessibility | Mixed | Reduced-motion setting, status role for connection banner, keyboard shortcuts; map objects reachable by keyboard only through search |
| Map obstruction | Mixed | Card takes the right edge on desktop; a seasonal promotion banner sits over the map top on both layouts |
| Context preservation | Good | Selection, view, layers and replay time all go into the share link; drawers close without losing the map position |
| Error recovery | Good | Clear "high demand" banner and automatic retry; stale objects explained |
| Analytical use | Limited | Built to watch the present; no comparison, no charts beyond power and offshore, no export |

## Patterns worth adapting (not copying the look)

| Pattern | Samvev now | Recommendation |
| --- | --- | --- |
| One card frame for every selectable thing | City and region panels with tabs; separate cards for sites, shelters and uplinks | **Unified inspector** (wireframe A) |
| Freshness line on every card | Sources tab per municipality; Almanac lists retrieval dates | Add "Figures from <source>, <period>, retrieved <date>" line to every card |
| Estimated vs observed symbol convention | Simulation Lab keeps simulated results separate; map has no shared visual rule | **Status convention**: solid observed/published, outlined estimated/modelled, hatched simulated, faded out of date |
| Right-click / long-press "What is here?" | None | **Context action** (wireframe B) |
| Layer drawer with counts and groups "2 of 3 on" | Map menu toggles; lens picker reworked in #86 | Show counts next to layer names and on group headings |
| Quick presets ("What do you want to see?") | Lens groups | Optional; Discover already guides |
| "Now" national summary | Council advisors, Discover | "Scandinavia on this date" summary when the time cursor exists |
| Saved places with cross-layer summary | Compare up to four municipalities | **My places** (local only) — medium priority |
| Time control at the bottom with LIVE pill | Timeline lens, Daylight time controls, Lab replay | **Shared time bar** (wireframe C) |
| Type tags in search results | Icons for sites, regions | Add short type labels; include shelters, uplinks and climate stations |
| Phone bottom sheet with drag | City panel already has a sheet grip on phones (`.sheet-grip` in `style.css`) | Keep; apply to the unified inspector |
| Share link with selection and time | Hash with lens, selection and view; share PNG with caption | Add `t=` once the time cursor exists |
| No-JS overview pages | None | Defer (publication decision) |

Patterns not to adopt: unfiltered aircraft and ship tracking, road camera wall, promotional banners over the map, controls smaller than 44 px (Samvev already enforces 44 px in mobile journey 18).

## Wireframe A — unified inspector

Same frame for municipality, region, site, shelter, uplink, station, and future observation objects. Desktop: right panel. Phone: bottom sheet, half height by default.

```text
┌──────────────────────────────────────────┐
│ [icon] Name                        ☆  ⤴  ×│   ☆ only if "My places" is built
│ Type · Municipality, Region               │
├──────────────────────────────────────────┤
│ Key figure 1        │ Key figure 2        │   2–6 figures, each with unit
│ value  (status)     │ value  (status)     │   status = published / observed /
│ Key figure 3        │ Key figure 4        │   estimated / modelled / simulated
├──────────────────────────────────────────┤
│ ⓘ Figures from SSB 07459 (2026), retrieved│   freshness line: source, period,
│   12 Nov 2026. 2 values estimated.        │   retrieval date, count of non-
├──────────────────────────────────────────┤   published values
│ [Overview] [Economy] [Society] [Sources] │   tabs only where the type has them
│ …tab content…                             │
├──────────────────────────────────────────┤
│ [Show on map] [Compare] [Open in Maps]    │   actions in one row
└──────────────────────────────────────────┘
```

The source line in the box is example text, not a real retrieval record.

Implementation outline: one `inspector` module that takes `{kind, id}` and a per-kind adapter returning `{title, subtitle, figures[], freshness, tabs[], actions[]}`. Existing panels become adapters, keeping their content. Acceptance: every selectable kind opens in the same frame; existing journeys for city panel, shelters, uplinks and sites pass unchanged in content; keyboard focus moves to the title; Esc closes.

## Wireframe B — "What is here?"

Right-click on desktop, long-press on phones, or a button in the inspector.

```text
┌──────────────────────────────┐
│ 60.391° N, 5.327° E           │
│ Bergen · Vestland             │
├──────────────────────────────┤
│ ▸ Municipality profile        │
│ ▸ Nearest climate station     │   (existing climate.json)
│ ▸ Shelters within 5 km (3)    │   (existing shelters.json)
│ ▸ Camera uplinks nearby (2)   │   (existing uplinks.json; links only)
│ ▸ Daylight here today         │   (existing daylight engine)
│ ▸ Open in Maps                │   (existing)
└──────────────────────────────┘
```

All from files Samvev already ships; no network lookups. Acceptance: opens within 100 ms; every entry leads to an existing view; works with keyboard (context-menu key) and long-press without blocking map panning.

## Wireframe C — shared time bar

```text
 ◀  2026  ▶   [Year ▾]  ───────●────────────────  18 Dec 2026     Layers using time: 3   [Today]
              Year / Month / Week / Day / Hour
```

- Appears when any time-aware layer is on. Step size follows the finest layer shown.
- "Layers using time: 3" opens a list: each layer with its own "as of" date for the cursor, or "No data for this date".
- Daylight keeps its own detailed controls but reads and writes the same cursor.
- Cursor value goes into the hash as `t=`.

Acceptance: changing the cursor updates all time-aware layers in one frame budget (RX-2 in `08`); layers without data for that date say so; Back undoes cursor jumps that were made by a click, not by dragging.

## Configurable density

RundtNorge has no density setting; its national view would benefit from one. For Samvev, a simple "Fewer labels / More labels" control maps onto the existing declutter buckets. Low priority.
