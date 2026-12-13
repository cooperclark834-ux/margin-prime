# Margin Prime city (v0.1)

Single-file Three.js page (`index.html`). Three r0.160 is loaded from jsDelivr. Data comes from `data.json`, which is inlined into the page and exported from `data/margin_prime.sqlite` and `registry/agents.json`.

- 9 buildings in the layout of the concept image: the Nexus Core HQ spire plus the 8 department buildings, the plaza hologram, canals, bridges, trees and lamps.
- 45 agents. Colour comes from the registry: **cyan** runs real pipeline code, **gold** is done by Claude in the thread and not automated yet, **grey and translucent** is planned and not built.
- Click a building or agent to see its real task history. "Replay test_001" plays back the recorded tasks of the last render job in their real order, time-compressed. It's a recording, not live.
- Not live yet: there's no backend connection, so the city doesn't update while a new job runs. That needs the local FastAPI server (next phase).

## Blender model (v0.2)

- The scenery is now `margin_prime_city.glb`, modelled in Blender 5.3 on Coop's Mac (EEVEE renders, ~108k triangles, 4.7 MB). District buildings are grouped under empties named `B_RESEARCH`, `B_HQ` and so on, which the page uses for clicking.
- On load the page merges the model's meshes by material (about 30 draw calls instead of ~780) and scales Blender emission strengths by 0.28 to suit the bloom pass.
- If the GLB fails to load, the procedural city stays as the fallback. The top bar says which one you're looking at ("City model").
- The source `.blend` files and full-size renders stay on Coop's Mac in `~/MarginPrimeCity/` and in project files under `margin-prime/city/renders/` (not in git).
