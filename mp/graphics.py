"""Motion-graphics stills rendered with Pillow as full-frame transparent PNGs.
Styles follow Creative DNA v1.0 (headline pill, LIVE GAMEPLAY badge, serif gold end title)."""
from PIL import Image, ImageDraw, ImageFont, ImageFilter
from .config import W, H, FONT_UI, FONT_TITLE

GOLD = (253, 205, 84)
CREAM = (255, 246, 224)

def _wrap(draw, text, font, max_w):
    words, lines, cur = text.split(), [], ""
    for w in words:
        t = (cur + " " + w).strip()
        if draw.textlength(t, font=font) <= max_w: cur = t
        else: lines.append(cur); cur = w
    lines.append(cur); return lines

def headline_pill(text, out, top=210, size=50):
    im = Image.new("RGBA", (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    f = ImageFont.truetype(FONT_UI, size)
    lines = _wrap(d, text, f, 860)
    lh = int(size * 1.28); bw = max(d.textlength(l, font=f) for l in lines) + 70
    bh = lh * len(lines) + 56; x0 = (W - bw) // 2
    d.rounded_rectangle([x0, top, x0 + bw, top + bh], radius=26, fill=(12, 10, 8, 245),
                        outline=(201, 162, 74, 255), width=3)
    for i, l in enumerate(lines):
        tw = d.textlength(l, font=f)
        d.text(((W - tw) / 2, top + 26 + i * lh), l, font=f, fill=CREAM)
    im.save(out); return out

def live_badge(out, text="LIVE GAMEPLAY", x=40, y=96):
    im = Image.new("RGBA", (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    f = ImageFont.truetype(FONT_UI, 30)
    tw = d.textlength(text, font=f)
    d.rounded_rectangle([x, y, x + tw + 64, y + 46], radius=23, fill=(10, 10, 10, 215))
    d.ellipse([x + 18, y + 16, x + 32, y + 30], fill=(230, 40, 40, 255))
    d.text((x + 44, y + 8), text, font=f, fill=(255, 255, 255))
    im.save(out); return out

def title_card(title_lines, sub_lines, out, top=560, size=172):
    """Gold-gradient serif title with soft shadow, white sans sub-lines."""
    im = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    f = ImageFont.truetype(FONT_TITLE, size); fs = ImageFont.truetype(FONT_UI, 46)
    mask = Image.new("L", (W, H), 0); dm = ImageDraw.Draw(mask)
    y = top
    for l in title_lines:
        tw = dm.textlength(l, font=f); dm.text(((W - tw) / 2, y), l, font=f, fill=255); y += int(size * 1.02)
    grad = Image.new("RGBA", (W, H))
    gd = ImageDraw.Draw(grad)
    for yy in range(H):
        k = min(1, max(0, (yy - top) / max(1, y - top)))
        c = tuple(int(a + (b - a) * k) for a, b in zip((250, 222, 140), (214, 160, 62)))
        gd.line([(0, yy), (W, yy)], fill=c + (255,))
    sh = Image.new("RGBA", (W, H), (0, 0, 0, 255)); sh.putalpha(mask.filter(ImageFilter.GaussianBlur(9)).point(lambda v: int(v * 0.75)))
    im = Image.alpha_composite(im, sh.transform((W, H), Image.AFFINE, (1, 0, -4, 0, 1, -6)))
    grad.putalpha(mask); im = Image.alpha_composite(im, grad)
    d = ImageDraw.Draw(im); y += 30
    for l in sub_lines:
        tw = d.textlength(l, font=fs)
        d.text(((W - tw) / 2 + 2, y + 2), l, font=fs, fill=(0, 0, 0, 160))
        d.text(((W - tw) / 2, y), l, font=fs, fill=(255, 255, 255, 255)); y += 56
    im.save(out); return out
