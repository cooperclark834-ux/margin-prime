# Technical Architecture v0.1

```
            ┌──────────── Browser UI (later) ────────────┐
            │ City viewport (Three.js) │ Dashboard │ Editor │
            └──────────────▲───────────────────────────────┘
                           │ REST + server-sent events (events table)
┌──────────────────────────┴───────────────────────────────────┐
│ Python backend (`mp` package)                                 │
│  orchestrator → tasks assigned to agent roles (registry)      │
│  tools.run() → every FFmpeg/ffprobe call logged (tool_runs)   │
│  ingest · analyze · timeline/render · captions · graphics ·   │
│  audio · qa · (next) transcribe · tts · research · scheduler  │
│  model router (next): Claude for creative, local/deterministic│
│  for everything measurable                                    │
└───────────────┬───────────────────────────────┬──────────────┘
         SQLite: assets, jobs, tasks,     media/originals (read-only)
         events, tool_runs                productions/<id>/ timeline.json,
                                          work/, output.mp4, qa_report.json
```

Key decisions:
1. **Timeline JSON is the edit.** Sources are only ever read; every render is reproducible from `timeline.json` + hashed originals. Revisions = new timeline files.
2. **Agents are roles, not processes.** A role is a registry entry with tools and permissions. Deterministic roles run code; creative roles call a model. Every task writes start/finish events, which is what the city will animate. No event, no animation.
3. **Measured QA gates export.** A file is "done" only when `qa.check` passes.
4. **City is a view on the event log**, never a source of truth. Dashboard-only mode uses the same API.
