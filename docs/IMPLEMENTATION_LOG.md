# Implementation Log

## 2026-12-13: first build pass (thread "Build Margin Prime production studio")
- Read master directive (sections 1–64) and expanded directive (65–72).
- Environment assessed: cloud Ubuntu, 4 vCPU, no GPU, FFmpeg 6.1.1, Python 3.13 + numpy/Pillow. No Whisper, OpenCV, librosa, or TTS. Linked Mac: macOS arm64 with Blender MCP.
- Inspected all three references: 1 fps frames (162 viewed), 10 fps caption strip, scdet cuts, EBU R128, silencedetect, signalstats, spectrogram, numpy band/tempo analysis. Couldn't listen to audio or transcribe; narration taken from captions.
- Wrote reference analysis report, Creative DNA v1.0 (read-only), Visual Architecture Spec from the city image.
- Built `mp` package: db, tools (logged runs), ingest, analyze, graphics, captions, audio, render, qa, cli.
- Ingested 3 references (sha256 recorded, read-only copies).
- Rendered `test_001` (re-edit of reference footage):
  - Run 1 failed: xfade timebase mismatch → normalised every input and output to the same timebase/fps.
  - Run 2 rendered. Visual check showed the reference's own burned-in title at the first clip → moved in-point to 2.45 s, played at half speed.
  - QA then **failed true peak** (−0.3, then +1.5 dBTP after AAC). Cause: my stereo widening (Haas delay on the whole mix) put bass out of phase (L/R correlation −0.30), and AAC overshot. Fixed by keeping bass/drums/SFX mono and widening only the pad, plus a limiter at −2 dBFS. QA now passes: −13.8 LUFS, −1.3 dBTP.
- Tool runs so far: see `registry/tools.json` (2 failed ffmpeg runs are the xfade errors above).
