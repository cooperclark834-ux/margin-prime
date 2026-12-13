# Margin Prime city (v0.1)

Single-file Three.js page (`index.html`). Three r0.160 is loaded from jsDelivr. Data comes from `data.json`, which is inlined into the page and exported from `data/margin_prime.sqlite` and `registry/agents.json`.

- 9 buildings in the layout of the concept image: the Nexus Core HQ spire plus the 8 department buildings, the plaza hologram, canals, bridges, trees and lamps.
- 45 agents. Colour comes from the registry: **cyan** runs real pipeline code, **gold** is done by Claude in the thread and not automated yet, **grey and translucent** is planned and not built.
- Click a building or agent to see its real task history. "Replay test_001" plays back the recorded tasks of the last render job in their real order, time-compressed. It's a recording, not live.
- Not live yet: there's no backend connection, so the city doesn't update while a new job runs. That needs the local FastAPI server (next phase).
