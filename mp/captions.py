"""Word-by-word karaoke captions as ASS (rendered by libass inside ffmpeg).
DNA v1.0: heavy sans, ALL CAPS, 1-3 words per chunk, words appear white and turn gold
as they are spoken, black outline + soft shadow, lower-middle placement (~74% height)."""

HEADER = """[Script Info]
ScriptType: v4.00+
PlayResX: 1080
PlayResY: 1920
WrapStyle: 2
ScaledBorderAndShadow: yes

[V4+ Styles]
Format: Name, Fontname, Fontsize, PrimaryColour, SecondaryColour, OutlineColour, BackColour, Bold, Italic, Underline, StrikeOut, ScaleX, ScaleY, Spacing, Angle, BorderStyle, Outline, Shadow, Alignment, MarginL, MarginR, MarginV, Encoding
Style: Karaoke,{font},{size},&H0054CDFD,&H00FFFFFF,&H00000000,&H80000000,-1,0,0,0,100,100,2,0,1,{outline},4,2,60,60,{margin_v},1

[Events]
Format: Layer, Start, End, Style, Name, MarginL, MarginR, MarginV, Effect, Text
"""

def _ts(t):
    t = max(0, t); h = int(t // 3600); m = int(t % 3600 // 60); s = t % 60
    return f"{h}:{m:02d}:{s:05.2f}"

def build_ass(chunks, out, font="Inter Black", size=92, outline=8, margin_v=470):
    """chunks: [{"start": s, "end": e, "text": "..."}]; word timing is split across the
    chunk by character length (no narration track exists yet to force-align against)."""
    lines = [HEADER.format(font=font, size=size, outline=outline, margin_v=margin_v)]
    for c in chunks:
        words = c["text"].upper().split()
        dur = max(0.2, c["end"] - c["start"]) * 0.85  # finish highlighting a bit before the cut
        weights = [len(w) + 2 for w in words]; tot = sum(weights)
        ks = [max(1, round(100 * dur * w / tot)) for w in weights]
        body = " ".join(f"{{\\k{k}}}{w}" for k, w in zip(ks, words))
        pop = "{\\fscx88\\fscy88\\t(0,90,\\fscx100\\fscy100)}"
        lines.append(f"Dialogue: 0,{_ts(c['start'])},{_ts(c['end'])},Karaoke,,0,0,0,,{pop}{body}")
    with open(out, "w") as f:
        f.write("\n".join(lines) + "\n")
    return out
