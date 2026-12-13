# Visual Architecture Specification v1.0

Source: one concept image (1672×941, isometric dusk render of a circular city with labelled buildings). It's a concept target, not a screenshot. Section 68 of the directive is the second source.

## 1. What the image establishes
- **Composition:** compact circular island city ringed by a glowing purple boundary arc and a canal. Three-quarter isometric camera at roughly 35–40° elevation looking north. Everything readable in one frame, with no wasted map.
- **Centre:** Nexus Core HQ. A tall, stepped spire of vertical gold-lit fins, a crowned silhouette, an "M" emblem plaque with "MARGIN PRIME", arched glass atrium at ground level, and a wide stair down to the plaza.
- **Heart:** circular plaza directly south of HQ with a holographic play-button fountain (blue-violet ring, hovering ▶ glyph). Concentric paving rings and radial paths.
- **Ring of 8 department buildings** (clockwise from NW): Research (satellite dish on a rounded drum), Analytics (bar-chart sign, stepped block with purple roof light), Planning (calendar sign, curved roof), Render (server-rack facade with blue lit bays), Audio (waveform sign, low studio), Screening (south, the theatre with an open front, red seats and a big ▶ screen), Editing (clapperboard sign, curved shed with monitor wall), Assets (layers sign, rounded drum).
- **Connective tissue:** arched bridges over canals, lit walkways, small lamp posts every few metres, totem signs with "M" at entrances, purple-blossom trees, dark-green shrubs, still reflective water.

## 2. Palette (sampled by eye; tokens for code)
| Token | Hex | Use |
|---|---|---|
| `night-navy` | #1B1630 | sky, water base, UI background |
| `charcoal` | #2A2833 | building shells, dark metal |
| `slate-metal` | #4A4757 | trims, roofs |
| `prime-purple` | #8E4DFF | accent lights, boundary ring, signage glow |
| `orchid` | #B57BFF | tree blossoms, soft glows |
| `cyan-signal` | #36C8FF | holograms, render bays, status "active" |
| `warm-gold` | #FFB547 | interior window light, HQ fins, path lamps |
| `ivory` | #F4EEDD | sign text |
UI rule: dark surfaces (`night-navy`/`charcoal`), purple only for focus and selection, cyan for live/working, gold for "approved / brand".

## 3. Architecture requirements per building
Every building gets: distinct silhouette, lit entrance facing the plaza, glazed lower floor with warm interior, rooftop equipment that says what it does, a dark sign panel with a white line icon + white caps label, a status light strip (idle grey / working cyan / blocked amber / failed red) wired to real job state, and an inspection point (clickable) at the entrance.

| District (directive) | Concept building | Silhouette cue | Live data it shows |
|---|---|---|---|
| Nexus Core | HQ spire | tallest, vertical gold fins, emblem | active jobs, pending approvals |
| Social Intelligence | Research | satellite dish, observatory drum | research run status, sources found today (real counts only) |
| Distribution | Analytics | stepped tower, chart sign | published posts, metrics only once connected |
| Creative | Planning | curved roof, calendar sign | scripts/storyboards in progress |
| Editing & Rendering | Editing + Render | curved shed with monitor wall / rack facade | render % from the render engine |
| Audio | Audio | low studio, waveform sign | mix jobs, loudness results |
| Quality Control | Screening | theatre, big screen | QA pass/fail, videos awaiting review |
| Footage Harbor | Assets | rounded archive drum near water | ingested assets count |

The concept has 8 labelled buildings, the directive has 8 districts, but they don't map one-to-one (no Footage Harbor or Quality building in the image). The mapping above is my proposal; Coop should confirm it.

## 4. Camera and interaction
- Default camera: the concept's isometric angle, orbit limited to ±60° yaw, 25–60° pitch, zoom from city overview to building-entrance level. Optional street-level walk later.
- Click building → side panel with department agents, current tasks, history. Click agent → inspection panel.
- HQ must stay visible from every default angle: cap other buildings at ≤45% of HQ height.

## 5. Rendering plan (browser, Three.js / React Three Fiber)
- Modular low/mid-poly kit (Blender → glTF/GLB, Draco-compressed): wall panels, fins, glass bays, roofs, dish, signage frames. Instanced lamps, trees, benches.
- Baked lightmaps for the static city at dusk; ≤4 dynamic lights; emissive materials + selective bloom for signage, windows, boundary ring.
- Planar reflections only for the canal ring (or SSR off on low settings).
- Graphics presets Low/Medium/High plus **dashboard-only mode** (no 3D). Production backend never depends on the city.
- Target: 60 fps on an M-series MacBook Air at 1440p on Medium.

## 6. Interface frame (around the viewport)
Left: persistent agent sidebar (department groups, status dots). Top: production status bar (active job, render %, approvals). Right: contextual inspector. Bottom: event ticker fed by the real `events` table. Typography Inter; restrained 1 px borders `#3A3550`; 12 px radius cards. No game-menu styling.

## 7. Anti-goals (from the directive)
No identical boxes, no neon overload (purple accent at ≤15% of lit area, gold dominates warm light), no decorative fake metrics, no empty map edges.
