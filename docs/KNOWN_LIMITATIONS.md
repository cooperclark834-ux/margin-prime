# Known Limitations (v0.1)

1. **Re-edit of finished videos.** The only footage available is the three finished promos, with captions, a badge, narration and music baked in. test_001 hides the burned-in text by punching in to a 640×1138 window (1.69× upscale, so it's softer than the source) and replaces the audio entirely. Raw gameplay recordings would remove both problems.
2. **No narration.** No TTS or voice recording, so test_001 is captions + music + SFX only. Captions are timed to a reading pace, not to a voice.
3. **Placeholder music.** The bed is synthesized in code (original, no licence issues) and sounds basic. Needs a licensed library or a composer workflow.
4. **Audio not heard.** Reference narration, voice and music character were not listened to. DNA voice fields are marked unknown.
5. **Creative roles are manual.** Hook/script/edit decisions in test_001 were written by Claude in the thread. The app doesn't call a model yet.
6. **No research.** No YouTube/Instagram access yet; nothing in the docs claims research findings.
7. **No UI.** Everything is CLI + files. The city and editing workspace are specified, not built.
8. **Ephemeral compute.** The cloud container is temporary; the project folder persists. A long-running scheduler or worker needs the Mac or a server.
