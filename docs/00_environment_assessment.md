# Development Environment Assessment (2026-12-13)

## A. This cloud session (where the pipeline was built and run)
- Ubuntu 24.04, x86-64 Intel Xeon 2.1 GHz, 4 vCPU, 15 GB RAM, ~60 GB free disk, **no GPU**.
- Installed and verified: FFmpeg/ffprobe 6.1.1 (libx264, libass, freetype, fontconfig; filters scdet, ebur128, loudnorm, xfade, zoompan, signalstats), Python 3.13 with numpy + Pillow, SQLite (Python module), Node 22, Inter + Liberation fonts.
- **Not installed:** OpenCV, librosa, scipy, PySceneDetect, Whisper/faster-whisper, any TTS, Blender, Godot. I didn't install anything this pass. The pipeline uses only what was already there.
- Storage: the project's shared folder (`/mnt/project-files/margin-prime/`) persists between threads. This container's disk does not.
- Limits: no persistent background process, no cron of its own. Sessions end; scheduled work needs a scheduler (see below).

## B. Coop's linked computer (read via the Claude desktop app)
- macOS, Apple Silicon (arm64). Device name suggests a MacBook Air. Claude desktop app with a **Blender MCP server connected**. Home folder includes `mh_blender_assets`, `.vscode`, `.streamlit`.
- Not yet checked: RAM, disk, whether FFmpeg/Python/Godot/Ollama are installed. Needs a folder grant or a Remote Control session.

## C. AI providers / integrations available right now
- Claude (this session) for creative and planning work. No API key for programmatic model calls from the pipeline yet.
- Connectors present on the account: Gmail, Google Docs/Sheets, Claude Docs, Artifacts. **No YouTube Data API key, no Instagram/Meta access, no TTS provider.**

## D. What can run where
| Capability | Now in cloud session | Needs local Mac | Needs API key / credentials | Needs persistent runner |
|---|---|---|---|---|
| Ingest, metadata, scene cuts, loudness | ✅ working | runs there too | none | no |
| Timeline render, captions, graphics, mix, QA | ✅ working | runs there too | none | no |
| Transcription | ❌ (Whisper not installed) | ✅ whisper.cpp on Apple Silicon is fast | none | no |
| Narration (TTS) | ❌ | macOS `say` (placeholder quality) | ElevenLabs or similar for quality | no |
| Licensed music | ❌ (synth placeholder only) | — | music library licence | no |
| YouTube Shorts research | ❌ | — | YouTube Data API v3 key | yes, daily |
| Instagram Reels research | ❌ | — | Meta Graph API (Business/Creator acct; limited to own + business discovery) | yes, daily |
| Daily scheduler | partial (Claude scheduled triggers) | launchd/cron | — | yes |
| 3D city UI | build in browser (Three.js) | Blender for assets | none | web server for live events |

## E. Recommended architecture
Local-first on the Mac: Python backend (FastAPI) + SQLite + FFmpeg + whisper.cpp, a job queue worker, and a browser UI (React + Three.js) served locally. The same `mp` package already runs in this cloud session, so cloud threads can keep producing renders into the shared folder while the local app is set up. Cloud scheduled tasks can run the daily research job once API keys exist.
