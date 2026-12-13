# Production Workflow Specification v0.1

1. **Brief** (Executive Director): instruction, platform, duration, mode (Reference Fidelity default), DNA version.
2. **Ingest** (A10): `python -m mp.cli ingest <file> <asset_id>`. Originals are hashed and stored read-only.
3. **Analyze** (A11/A13/A43): `python -m mp.cli analyze <asset_id>`. Cuts, loudness, silences, picture stats, contact sheets.
4. **Transcribe** (A15): *not yet available*.
5. **Hook + script + storyboard** (A05/A06/A07): currently written by Claude in the thread into `timeline.json` captions + clip notes.
6. **Timeline** (A16/A17/A18): `productions/<id>/timeline.json`. Clips reference assets by id with in/out, reframe, push, speed, freeze, grade, transition; captions and overlays reference clips by id + offset so retiming a clip moves its captions with it.
7. **Render** (A16→A20→A21→A25): `python -m mp.cli render productions/<id>/timeline.json`. Conformed clips are cached by spec hash, so a revision re-renders only what changed.
8. **QA** (A26): `python -m mp.cli qa <mp4> <asset ids…>` → `qa_report.json`. Export only if all checks pass.
9. **Review** (A27 + Coop): watch, give notes; a revision is a new timeline file (`timeline.v2.json`), never an edit in place of an approved one.
10. **Approve / publish** (A29): manual only. Nothing is published without Coop's approval.

Every step writes `task.started` / `task.done|failed` events and every tool call is in `tool_runs`. `python -m mp.cli events <job>` prints them.
