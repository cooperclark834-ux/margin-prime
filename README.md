# Margin Prime

Autonomous video production studio for Coop's AI projects. This folder is v0.1: a working FFmpeg production core plus the founding documents.

Start here:
- `productions/test_001/test_001.mp4`: first playable edited video (+ `timeline.json`, `qa_report.json`)
- `docs/02_reference_video_analysis.md`: what was inspected in the three references and what was found
- `brain/creative_dna/v1.0.json`: Creative DNA v1.0 (read-only baseline)
- `docs/03_visual_architecture_spec.md`: city spec from the concept image
- `docs/00_environment_assessment.md`, `docs/01_architecture.md`, `docs/04_production_workflow.md`, `docs/05_research_access_assessment.md`
- `registry/agents.json`, `registry/tools.json`
- `docs/DEVELOPMENT_CHECKLIST.md`, `docs/IMPLEMENTATION_LOG.md`, `docs/TEST_REPORT.md`, `docs/KNOWN_LIMITATIONS.md`

Run (needs ffmpeg with libass, Python 3 with numpy + Pillow):
```
python3 -m mp.cli ingest <video> <asset_id>
python3 -m mp.cli analyze <asset_id>
python3 -m mp.cli render productions/test_001/timeline.json
python3 -m mp.cli qa productions/test_001/test_001.mp4 ref01_main_promo ref02_naval ref03_town
python3 -m mp.cli events test_001
```
Note: `media/originals/` and `data/margin_prime.sqlite` hold absolute paths from the build machine; re-ingest on a new machine.
