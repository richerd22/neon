"""OG image + touch icon for The Neon: a neon word glowing on a dark brick wall, drawn in code. No brand marks."""
import os, sys
from PIL import Image, ImageDraw, ImageFilter, ImageFont, ImageChops
H = os.path.dirname(os.path.abspath(__file__))
OUT = os.environ.get("NEON_OUT", "/home/claude/neon")
T = lambda n, s: ImageFont.truetype(f"{H}/ttf/{n}.ttf", s)
W, Hh = 1200, 630
BG, INK, HI, BLUE, MUTED = (11, 10, 16), (243, 238, 230), (255, 90, 54), (79, 195, 255), (163, 156, 175)


def glow(size, xy, text, font, col):
    lay = Image.new("RGB", size, (0, 0, 0)); d = ImageDraw.Draw(lay)
    d.text(xy, text, font=font, fill=col)
    out = Image.new("RGB", size, (0, 0, 0))
    for r, k in [(28, .55), (12, .8), (4, 1)]:
        out = ImageChops.add(out, Image.eval(lay.filter(ImageFilter.GaussianBlur(r)), lambda v, k=k: int(v * k)))
    core = Image.new("RGB", size, (0, 0, 0)); ImageDraw.Draw(core).text(xy, text, font=font, fill=tuple(min(255, int(c * .35 + 170)) for c in col))
    return ImageChops.lighter(out, core)


im = Image.new("RGB", (W, Hh), BG); d = ImageDraw.Draw(im)
for y in range(0, Hh, 26):
    d.line([(0, y), (W, y)], fill=(24, 18, 20), width=2)
    off = 0 if (y // 26) % 2 else 48
    for x in range(off, W, 96):
        d.line([(x, y), (x, y + 26)], fill=(24, 18, 20), width=2)
im = ImageChops.add(im, glow((W, Hh), (720, 150), "OPEN", T("tilt-neon-latin-400-normal", 150), HI))
im = ImageChops.add(im, glow((W, Hh), (760, 330), "late", T("tilt-neon-latin-400-normal", 120), BLUE))
d = ImageDraw.Draw(im)
n_src = sys.argv[1] if len(sys.argv) > 1 else ""
d.text((60, 92), "COLD.FYI DEEP DIVE NO. 20", font=T("ibm-plex-mono-latin-600-normal", 20), fill=MUTED)
im = ImageChops.add(im, glow((W, Hh), (54, 118), "The Neon", T("tilt-neon-latin-400-normal", 104), HI))
d = ImageDraw.Draw(im)
d.text((60, 412), "How signs light up the world: neon, sign painters,", font=T("source-serif-4-latin-400-italic", 30), fill=INK)
d.text((60, 452), "Vegas, Times Square, Hong Kong and the boneyards.", font=T("source-serif-4-latin-400-italic", 30), fill=INK)
d.text((60, 530), "NEON.COLD.FYI" + (f"  ·  {n_src} SOURCES" if n_src else ""), font=T("ibm-plex-mono-latin-600-normal", 20), fill=MUTED)
d.rectangle([0, Hh - 6, W, Hh], fill=HI)
im.save(f"{OUT}/og.png", optimize=True)
ic = Image.new("RGB", (180, 180), BG)
ic = ImageChops.add(ic, glow((180, 180), (52, 22), "N", T("tilt-neon-latin-400-normal", 120), HI))
ic.save(f"{OUT}/apple-touch-icon.png")
print("og ok")
