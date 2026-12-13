# Reference Video Analysis Report (v1.0)

Produced 2026-12-13 for Creative DNA v1.0. Analyst roles: Reference Fidelity Specialist (A41), Audio Intelligence Analyst (A43).

## What was actually inspected

| Method | Tool | Coverage |
|---|---|---|
| Container/stream metadata | ffprobe | 100% of all three files |
| Frames | ffmpeg, 1 frame per second, contact sheets in `references/analysis/<id>/sheets/` | Every second of all three files (162 frames total), viewed by eye |
| Caption behaviour | 10 fps frame strips of the caption band (ref01 3.0–5.4 s), pixel colour sampling | One 2.4 s window, measured |
| Shot cuts | ffmpeg `scdet` (threshold 8) | 100%, automated; dissolves and flashes can be under-detected |
| Loudness | EBU R128 (`ebur128`), `silencedetect` | 100% |
| Picture stats | `signalstats` at 2 fps (luma, saturation) | 100% |
| Spectrum | `showspectrumpic` + numpy STFT (band energy, mid/side, onset-autocorrelation tempo) | 100% |

**What was not possible.** I can't listen to audio, and no speech-to-text engine is installed in this environment (no Whisper / faster-whisper). So narration wording below comes **from the burned-in captions**, which appear to be word-synced to the narration; the voice itself (gender, timbre, accent, pronunciation, emotional delivery) is **not assessed**. Music genre is **not identified**; only measurable properties are reported. Tempo estimates are low-confidence (autocorrelation of a mix that contains speech).

## Technical profile (all three share it)

1080×1920 vertical, 30 fps, H.264 yuv420p ~3.1–3.5 Mbps, AAC stereo 48 kHz ~134 kbps. Encoder tag `Lavf60.16.100` (FFmpeg-based export).

| | ref01 main promo | ref02 naval | ref03 town |
|---|---|---|---|
| Duration | 56.2 s | 50.1 s | 50.9 s |
| Detected cuts | 25 (avg shot ≈ 2.2 s) | 13 (≈ 3.6 s) | 16 (≈ 3.0 s) |
| Integrated loudness | −13.4 LUFS | −13.9 LUFS | −13.8 LUFS |
| Loudness range | 2.2 LU | 1.7 LU | 1.6 LU |
| Per-second RMS spread | ~±1.5 dB (very flat) | ~±1.5 dB | ~±2 dB |
| Silence (< −35 dB, ≥ 0.3 s) | only last 0.45 s | none | none |
| Tempo candidates (low conf.) | ~148–157 BPM | ~144 / 110 BPM | ~120 BPM |
| Avg luma body / end card | 128 / 74 | 126 / 85 | 122 / 84 |
| Avg saturation body / end card | 16.0 / 6.9 | 18.7 / 8.5 | 14.5 / 8.1 |

Audio observation: energy is concentrated 60–250 Hz (58–68%) and 250–2000 Hz (27–34%); a sustained tonal component near 1.1–1.2 kHz runs almost the full length of ref01 (visible in the spectrogram), consistent with a continuous music bed under the voice. Speech-like formant energy (200–500 Hz blobs) is present throughout. ref01/ref02 have side (L−R) energy slightly above mid (wide stereo bed); ref03 is balanced.

## Shared structure (all three)

1. **0.0–3.0 s, identical opening shot**: aerial push-in on the island fortress over bright turquoise water. Narration/caption: "THIS IS MARGIN HOLD." Same first frame in all three.
2. **Identity hook in text**: ref01 fades in a large gold serif **MARGIN HOLD** title over the first ~1.5 s. ref02/ref03 instead pin a **headline pill** at the top for ~6.5 s (black rounded box, thin gold border, cream bold sans): "Margin Hold: your agents work, you get a warship" / "Margin Hold: a town where your AI agents live".
3. **Agents in the town** (agent name tags over characters): ref01 3–7 s, ref03 3–12 s, ref02 briefly (3 s).
4. **Work becomes a boss**: rock golem in the arena ("give the team [a job] and it turns into a monster"), then shatter with particle burst.
5. **Shared brain**: domed rotunda with a glowing orb ("one brain… what one learns, every agent knows").
6. **Naval payoff**: helm POV, broadsides, cannon smoke, fleet battles, survival mode.
7. **Return to harbour** / tavern / store / hire crew.
8. **End card** (last ~4–5 s): slow aerial over town + arena, picture darkened (luma −35–40%, saturation roughly halved), gold serif **MARGIN HOLD** with white sans lines "Your agents work. You sail." / "Download the build". Music fades only in ref01 (last ~1.5 s); ref02/03 end on the card.

Persistent graphics: a small **"● LIVE GAMEPLAY"** badge (black pill, red dot, white caps) top-left during gameplay footage (ref01 from 9 s, ref02 from 4 s, ref03 from 25 s), hidden on title/end cards.

## Captions (measured)

- Heavy geometric sans, ALL CAPS, 1–4 words per chunk, centred at ~72–75% of frame height (y ≈ 1340–1460 of 1920), single line, max width ≈ 955 px.
- **Progressive word highlight**: each chunk appears with all words white; each word turns gold **#FDCD54** as it is spoken (10 fps strip, ref01 3.3–4.4 s: "AGENTS" gold → "ACTUALLY" gold at ~3.6 s → "LIVE," gold at ~4.0 s).
- Thick black outline plus soft drop shadow; no background box.
- Chunks change about every 0.6–1.1 s; estimated reading pace ≈ 2.5–3 words/s (~150–180 wpm), inferred from caption timing, not from audio.
- Minor artefacts: duplicate chunk "TRADE BROADSIDES," (ref01 27–29 s) and "CHASE THEM DOWN," (ref02 28–29 s) shown twice across a cut. Treated as **incidental**.

## Picture

- Bright daylight game footage, high-key sky, saturated teal/blue water, warm torch/fire accents, bloom on highlights. No heavy grade on the body; the deliberate grade is the darkened end card.
- Camera: in-engine moves (aerial push-ins, slow orbits around the boss and the orb, first-person helm POV, low sailing angles). Frequent slow push-in.
- Transitions: mostly hard cuts; occasional dissolve (ref01 ~9.0 s into the boss), white flash/bloom (ref01 ~14 s boss shatter; ref03 ~12 s), soft dissolve into the end card.
- UI screenshots appear briefly (ref01 45 s: in-game "Bosun's Rest" hiring menu).

## Per-video timestamped notes

### ref01, main promo (56.2 s): overall product story
- 0.0 title fades in over island; caption "THIS IS MARGIN / HOLD. / A PIRATE TOWN"
- 3.0 cut to town square, agent name tags ("Fuel Checker", "Analyst 2", "Reviewer"); "AGENTS ACTUALLY LIVE, AND WORK."
- 6.0–8.9 "DOWNLOAD THE BUILD. ADD YOUR OWN AND EVERY ONE…"; approvals building push-in
- 9.0 dissolve to golem boss + LIVE GAMEPLAY badge appears; "GIVE THE TEAM… AND IT TURNS INTO A MONSTER."
- 14.2 flash cut: boss shatters, "Analyst" tag; "THE WORK. WATCH THE WHOLE…"
- 16–21 orb rotunda: "THEY ALL SHARE ONE BRAIN. SO WHAT ONE… EVERY AGENT KNOWS."
- 21–41 naval: "YOU DON'T JUST… YOU SAIL. TAKE THE HELM… TRADE BROADSIDES… A CUTLASS… FIRST MATE STEER… EVERY CANNONBALL, EVERY SPLINTER, EVERY SINKING SHIP. IT'S ALL REAL GAMEPLAY. FLEET BATTLES. SURVIVAL. OR JUST WATCH… GO AT IT."
- 40–50 "RIGHT IN YOUR [browser] WHILE YOUR AGENTS KEEP WORKING. THEN SAIL HOME TO HOLD HARBOUR. SPEND YOUR GOLD, HIRE A CREW, AND GO AGAIN. EVERY FIGHT GETS [harder]. BY THE TIME… THE WORK IS [done]."
- 50.6 end card to 56.2 with music fade.

### ref02, naval (50.1 s): feature focus, the most cinematic of the three
- 0–6.5 headline pill "Margin Hold: your agents work, you get a warship"; same island opener
- 4–6 quick naval tease, then boss (7–9.9), harbour (10–12.9)
- 13–41 long naval run, longest average shot length: ship classes ("A FAST LITTLE… A BRIG, OR A… THE LINE."), "TAKE THE HELM, CATCH THE WIND, RIGHT NEXT TO THE ENEMY. WAIT FOR IT. EVERY GUN ON THAT SIDE FIRES AT ONCE." Build-up then release, the clearest suspense beat in the set
- 42–46 back to agents / arena "WHILE YOUR AGENTS… BY THE TIME YOU DOCK, THE WORK IS [done]"
- 46.5 "MARGIN HOLD. DOWNLOAD IT," → end card 47.5–50.1

### ref03, town (50.9 s): explainer focus
- 0–6.5 headline pill "Margin Hold: a town where your AI agents live"
- 3–12 long town section: "EVERY PERSON WALKING AROUND IN IT IS AN [agent]… EVERY AGENT GETS THEIR OWN HOUSE. DOWNLOAD THE BUILD, ADD YOUR OWN AND A NEW…"
- 13–16 approvals hall "THEY MEET IN THE SQUARE, TEAM UP"; 17–24 orb "UP THE HILL… BRAIN. EVERY AGENT READS… WHAT THEY LEARNED…"
- 25–36 boss: "AND YOUR PROJECT? IT TURNS INTO A ROCK MONSTER. EVERY STEP THEY FINISH LANDS A [hit]… JOB DONE, AND THE MONSTER SHATTERS. THAT'S YOUR REPORT," (strongest product-mechanic explanation)
- 37–47 harbour, tavern, store, fleet, "TAKE THE HELM… WHILE THE TOWN [works]… MARGIN HOLD."
- 47.5 end card to 50.9

## Comparison

**Shared, and very likely intentional:** identical opener and end card, gold-on-white karaoke captions, LIVE GAMEPLAY badge, second-person narration ("you", "your agents"), short declarative fragments, ~50–56 s length, flat loud mix around −14 LUFS with continuous bed, story arc *identity → agents → work-as-boss → shared brain → naval payoff → CTA*.

**Differences:**
- Editing rhythm: ref01 fastest (~2.2 s shots); ref02 slowest, longer naval holds with a suspense build ("wait for it"); ref03 in between with long explanatory holds on the town and orb.
- Hook graphics: ref01 big serif title; ref02/03 top headline pill.
- Narration focus: ref01 breadth (all features); ref02 sensation (combat verbs); ref03 mechanism (how agents, brain and boss relate to real work).
- Music: tempo estimates differ (≈150 vs ≈144/110 vs ≈120 BPM), low confidence, so these may be different tracks.

**Strongest techniques:** visual: reused opener as a recognisable brand signature, boss-shatter flash, helm POV. Storytelling: "your project turns into a monster; finish the job and it shatters; that's your report" (ref03 25–36 s). Audio: consistent loudness with narration-forward mix (inferred from flat RMS and continuous speech-band energy; not listened to).

**Likely incidental:** duplicated caption chunks across cuts; the exact 50–56 s duration; slightly soft footage from the source capture/compression.

**Separate style profiles?** Not needed. The three share one visual system; they differ in pacing and narrative focus, which DNA v1.0 records as three *variants* (Overview, Cinematic, Explainer) of one profile.
