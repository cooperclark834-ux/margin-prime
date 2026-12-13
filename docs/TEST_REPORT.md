# Test Report (2026-12-13)

## Directive section 61 tests
| Test | Result | Evidence |
|---|---|---|
| Import genuine footage | PASS | 3 references ingested, sha256 stored, read-only copies |
| Extract correct metadata | PASS | ffprobe values match source (1080x1920, 30 fps, AAC 48 kHz) |
| Detect scenes | PASS (limited) | scdet: 25/13/16 cuts; dissolves may be missed |
| Generate transcripts | NOT RUN | no transcription engine installed |
| Select footage by actual timestamps | PASS | 12 clips by source in/out; frames verified visually |
| Create editing timelines | PASS | productions/test_001/timeline.json |
| Render trimmed footage | PASS | 12 conformed clips |
| Combine clips | PASS | concat + xfade (dissolve, flash) |
| Add captions | PASS | 20 karaoke chunks burned in via libass, checked on frames |
| Add narration | NOT RUN | no TTS/VO |
| Mix audio | PASS | synth bed + SFX, -13.8 LUFS, -1.3 dBTP |
| Render graphics | PASS | pill, LIVE badge, end title verified on frames |
| Export playable MP4 | PASS | H.264/AAC faststart, decodes cleanly |
| Validate outputs | PASS | 13/13 QA checks |
| Preserve source footage | PASS | sha256 re-checked after render |
| Maintain persistent state | PASS | SQLite in data/; copied to project files |
| Recover failed jobs | PARTIAL | failed runs logged with stderr; clip cache lets a rerun skip finished clips; no automatic retry |
| Requesting revisions / comparing versions | NOT RUN | not built |
| Agent handoffs / city events | PARTIAL | task + event rows written per stage; no consumer yet |
| Scheduled research / daily reports | NOT RUN | no platform access |
| Credential security / permissions / resource limits | NOT RUN | no credentials in use yet |

## QA checks on productions/test_001/test_001.mp4
| Check | Result | Measured | Expected |
|---|---|---|---|
| resolution | PASS | 1080x1920 | 1080x1920 |
| video codec | PASS | h264 | h264 |
| pixel format | PASS | yuv420p | yuv420p |
| frame rate | PASS | 30/1 | 30/1 |
| audio present | PASS | aac | aac |
| A/V duration match | PASS | 0.033 | |diff| < 0.1 s |
| integrated loudness | PASS | -13.8 | -14 ±1 LUFS |
| true peak | PASS | -1.3 | <= -1.0 dBTP |
| no unintended black frames | PASS | [] | none >= 0.25 s |
| decodes without errors | PASS | clean | clean decode |
| source untouched: ref01_main_promo | PASS | sha256 match | unchanged |
| source untouched: ref02_naval | PASS | sha256 match | unchanged |
| source untouched: ref03_town | PASS | sha256 match | unchanged |

Failures found and fixed during the pass are in IMPLEMENTATION_LOG.md (xfade timebase, burned-in title in clip 1, true-peak overshoot).
