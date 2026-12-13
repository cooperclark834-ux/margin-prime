# Development Checklist

## Phase 0: Environment
- [x] Cloud session assessed (tools, CPU, storage)
- [x] Linked Mac identified (macOS arm64, Blender MCP)
- [ ] Mac details: RAM, disk, FFmpeg/Python/Node/Ollama (needs folder or Remote Control access)
- [ ] Decide repo vs project files (asked Coop)

## Phase 1: Core infrastructure
- [x] Project storage layout
- [x] SQLite store: assets, jobs, tasks, events, tool_runs
- [x] Agent registry (45 roles, honest status)
- [x] Tool registry with real execution counts
- [x] Logging of every tool call
- [ ] Task queue / worker process
- [ ] Model router
- [ ] Permission system

## Phase 3 (pulled forward): Genuine video production
- [x] Asset ingestion (hash, read-only copy, metadata)
- [x] Footage analysis (cuts, loudness, silences, picture stats, contact sheets)
- [ ] Transcription
- [x] Editing timeline format
- [x] Clip assembly with cuts / dissolve / flash
- [x] 9:16 reframe, push-in, speed, freeze, grade
- [x] Karaoke caption rendering
- [x] Motion graphics (pill, badge, end title)
- [x] Audio: original synth bed + SFX, loudness normalise, limiter
- [ ] Narration (TTS / recorded VO)
- [x] Playable MP4 export
- [x] Technical QA (13 checks)
- [ ] Revision diffing / version compare

## Creative DNA
- [x] Reference analysis report
- [x] Creative DNA v1.0 (immutable)
- [ ] Coop approval of v1.0
- [ ] Reference Library UI (data file exists: `references/library.json`)

## Later phases
- [ ] Research access (YouTube API key, Meta app)
- [ ] Scheduler + daily briefing
- [ ] Editing workspace UI
- [ ] Champion/Challenger system
- [ ] City (Visual Architecture Spec v1.0 written)
