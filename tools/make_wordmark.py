#!/usr/bin/env python3
"""Make a gradient wordmark or numeral PNG in the Gradient Studio style.

Usage:
  python3 tools/make_wordmark.py "PITCH DECK" out.png
  python3 tools/make_wordmark.py "60" sixty.png --short
  python3 tools/make_wordmark.py "THANK YOU" out.png --font path/to/Black.otf

--short uses the 5-stop gradient made for numbers and single letters.
Needs Pillow (pip install pillow) and a heavy grotesk font file
(Inter Display Black works well; any Black/ExtraBold sans will do).
"""
import argparse
from PIL import Image, ImageDraw, ImageFont

LONG = [(0.00, "#FFE9D6"), (0.12, "#FF7A1A"), (0.28, "#FF2222"), (0.42, "#FF1493"),
        (0.56, "#FF8AC8"), (0.70, "#A7A4EE"), (0.85, "#4F8EFF"), (1.00, "#F0F6FF")]
SHORT = [(0.00, "#FF7A1A"), (0.35, "#FF2222"), (0.60, "#FF1493"),
         (0.80, "#A7A4EE"), (1.00, "#4F8EFF")]
DEFAULT_FONT = "/usr/share/fonts/opentype/inter/InterDisplay-Black.otf"


def rgb(h):
    h = h.lstrip("#")
    return tuple(int(h[i:i + 2], 16) for i in (0, 2, 4))


def gradient(w, h, stops):
    row = Image.new("RGB", (w, 1))
    px = row.load()
    pts = [(p, rgb(c)) for p, c in stops]
    for x in range(w):
        t = x / max(w - 1, 1)
        for (p0, c0), (p1, c1) in zip(pts, pts[1:]):
            if p0 <= t <= p1:
                u = (t - p0) / (p1 - p0)
                px[x, 0] = tuple(int(c0[k] + (c1[k] - c0[k]) * u) for k in range(3))
                break
    return row.resize((w, h))


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("text")
    ap.add_argument("out")
    ap.add_argument("--font", default=DEFAULT_FONT)
    ap.add_argument("--size", type=int, default=520, help="render size in px")
    ap.add_argument("--tracking", type=float, default=-0.025, help="letter spacing in em")
    ap.add_argument("--short", action="store_true", help="5-stop gradient for numerals")
    a = ap.parse_args()

    font = ImageFont.truetype(a.font, a.size)
    xs, x = [], 0.0
    for ch in a.text:
        xs.append(x)
        x += font.getlength(ch) + a.tracking * a.size
    asc, desc = font.getmetrics()
    mask = Image.new("L", (int(x) + 40, asc + desc + 20), 0)
    d = ImageDraw.Draw(mask)
    for ch, x0 in zip(a.text, xs):
        d.text((x0 + 10, 10), ch, font=font, fill=255)
    mask = mask.crop(mask.getbbox())
    out = gradient(mask.width, mask.height, SHORT if a.short else LONG).convert("RGBA")
    out.putalpha(mask)
    out.save(a.out)
    print(f"{a.out}: {out.width}x{out.height}")


if __name__ == "__main__":
    main()
