#!/usr/bin/env python3
"""Build the NOAA Weather Radio map marker (app/src/main/res/drawable/ic_marker_wx.png).

A weather radio transmitter is something you listen to, not a repeater you talk on,
so it must not read as one. The repeater marker is the NWCG navy diamond; this one is
a round NOAA-blue badge with a white ring, a mast and a broadcast arc either side.
Different shape and different color, the same 48 px as the repeater marker so the
map reads evenly.

    /usr/bin/python3 tools/make_wx_icon.py      # the system Python has Pillow
"""

import math
import os

from PIL import Image, ImageDraw

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "..", "app", "src", "main", "res", "drawable", "ic_marker_wx.png")
SIZE = 48
SS = 8  # draw at 8x and shrink, so the edges are smooth
BLUE = (0x00, 0x72, 0xCE, 255)
WHITE = (255, 255, 255, 255)


def build():
    n = SIZE * SS
    img = Image.new("RGBA", (n, n), (0, 0, 0, 0))
    d = ImageDraw.Draw(img)
    c = n / 2

    def px(v):
        return v * SS

    # The badge: blue disc inside a white ring, so it holds against any map color.
    d.ellipse([px(2), px(2), n - px(2), n - px(2)], fill=WHITE)
    d.ellipse([px(5), px(5), n - px(5), n - px(5)], fill=BLUE)

    # Mast: a dot at the top and a short stem, the transmitter.
    d.ellipse([c - px(3), px(15), c + px(3), px(21)], fill=WHITE)
    d.polygon([(c - px(2), px(21)), (c + px(2), px(21)), (c + px(5), px(34)), (c - px(5), px(34))],
              fill=WHITE)

    # Two broadcast arcs on each side of the dot.
    cy = px(18)
    for r in (px(8), px(13)):
        box = [c - r, cy - r, c + r, cy + r]
        d.arc(box, start=-50, end=50, fill=WHITE, width=px(2))
        d.arc(box, start=130, end=230, fill=WHITE, width=px(2))
    return img.resize((SIZE, SIZE), Image.LANCZOS)


if __name__ == "__main__":
    build().save(OUT)
    print("wrote", os.path.normpath(OUT))
