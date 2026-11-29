#!/usr/bin/env python3
"""Draw the 28 November 2026 world-news image for make.fun.

A newspaper front page: a dark masthead naming the day, then six story
blocks in a two-by-three grid, each with a small flat icon, a bold
self-contained headline and one detail line carrying the exact numbers
and names of the day. Everything is drawn with Pillow primitives, no
outside assets, so running this file twice gives byte-identical output.
"""

from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
PAPER = (251, 247, 238)
NAVY = (22, 38, 63)
GOLD = (233, 185, 73)
INK = (30, 32, 38)
GREY = (84, 80, 72)
BORDER = (216, 210, 196)

BOLD = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
PLAIN = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"


def font(path, size):
    return ImageFont.truetype(path, size)


def tint(rgb, fraction=0.88):
    """Mix a colour toward white so it works as a pale block background."""
    return tuple(round(255 * fraction + c * (1.0 - fraction)) for c in rgb)


def wrap(draw, text, fnt, width):
    """Greedy word wrap; returns a list of lines that fit `width` pixels."""
    lines, current = [], ""
    for word in text.split(" "):
        trial = word if not current else current + " " + word
        if draw.textlength(trial, font=fnt) <= width:
            current = trial
        else:
            if current:
                lines.append(current)
            current = word
    if current:
        lines.append(current)
    return lines


def draw_ballot(d, cx, cy, colour):
    # Ballot box with a paper slip going in and a tick on it.
    d.rectangle([cx - 24, cy - 4, cx + 24, cy + 24], fill=colour)
    d.rectangle([cx - 12, cy - 12, cx + 12, cy - 4], fill=(255, 255, 255),
                outline=colour, width=2)
    d.line([cx - 8, cy - 20, cx - 4, cy - 12, cx + 10, cy - 26],
           fill=colour, width=4)
    d.rectangle([cx - 24, cy - 4, cx + 24, cy + 2], fill=(255, 255, 255))


def draw_parliament(d, cx, cy, colour):
    # A pediment on three columns over a stepped base.
    d.polygon([(cx - 26, cy - 14), (cx + 26, cy - 14), (cx, cy - 30)],
              fill=colour)
    for i in (-18, 0, 18):
        d.rectangle([cx + i - 4, cy - 12, cx + i + 4, cy + 14], fill=colour)
    d.rectangle([cx - 28, cy + 16, cx + 28, cy + 22], fill=colour)
    d.rectangle([cx - 30, cy + 24, cx + 30, cy + 28], fill=colour)


def draw_blast(d, cx, cy, colour):
    # A spiky explosion burst with a hot centre.
    import math
    outer, inner, spikes = 30, 13, 10
    points = []
    for i in range(spikes * 2):
        r = outer if i % 2 == 0 else inner
        a = math.pi * i / spikes - math.pi / 2
        points.append((cx + r * math.cos(a), cy + r * math.sin(a)))
    d.polygon(points, fill=colour)
    d.ellipse([cx - 8, cy - 8, cx + 8, cy + 8], fill=(255, 214, 90))


def draw_shield(d, cx, cy, colour):
    # A shield with a tick: defences holding.
    d.polygon([(cx - 22, cy - 26), (cx + 22, cy - 26), (cx + 22, cy - 2),
               (cx, cy + 28), (cx - 22, cy - 2)], fill=colour)
    d.line([cx - 11, cy - 2, cx - 3, cy + 7, cx + 13, cy - 12],
           fill=(255, 255, 255), width=5)


def draw_quake(d, cx, cy, colour):
    # A seismograph zig-zag over two ground arcs.
    d.arc([cx - 30, cy - 30, cx + 30, cy + 30], 200, 340, fill=colour, width=4)
    d.arc([cx - 20, cy - 20, cx + 20, cy + 20], 200, 340, fill=colour, width=4)
    zig = [(cx - 30, cy + 6), (cx - 18, cy + 6), (cx - 12, cy - 12),
           (cx - 4, cy + 16), (cx + 4, cy - 16), (cx + 12, cy + 12),
           (cx + 18, cy + 6), (cx + 30, cy + 6)]
    d.line(zig, fill=colour, width=4, joint="curve")


def draw_tennis(d, cx, cy, colour):
    # A tennis ball: green disc, two white curved seams.
    d.ellipse([cx - 27, cy - 27, cx + 27, cy + 27], fill=(111, 160, 60))
    d.arc([cx - 34, cy - 20, cx + 2, cy + 20], 300, 60, fill=(255, 255, 255),
          width=4)
    d.arc([cx - 2, cy - 20, cx + 34, cy + 20], 120, 240, fill=(255, 255, 255),
          width=4)


STORIES = [
    ("TAIWAN", (14, 124, 123), draw_ballot,
     "Taiwan votes to bring back nuclear power",
     "Referendum passes 7,434,677 to 4,557,768; KMT wins 11 of 22 local posts"),
    ("VICTORIA, AUSTRALIA", (108, 74, 176), draw_parliament,
     "Victoria sweeps Labor out after 12 years",
     "Landslide win; Jess Wilson, 36, first popularly elected female premier"),
    ("AFGHANISTAN", (192, 57, 43), draw_blast,
     "Blast at Afghan school depot kills 10 pupils",
     "Blast beside Shagai Middle School in Asadabad wounds 110, mostly children"),
    ("SAUDI ARABIA", (30, 122, 52), draw_shield,
     "Saudi defences stop missile aimed at Riyadh",
     "Third weapon fired at the kingdom in 72 hours; Houthi claims unconfirmed"),
    ("LOS ANGELES, USA", (217, 119, 6), draw_quake,
     "Magnitude 5.0 quake shakes Los Angeles",
     "Off Manhattan Beach at 9:30 a.m.; windows break at LAX, 40+ aftershocks"),
    ("DAVIS CUP, BOLOGNA", (37, 99, 235), draw_tennis,
     "Alcaraz sends Spain into Davis Cup final",
     "Beats Britain's Arthur Fery 6\u20132, 6\u20131 in Bologna; Spain face Italy"),
]


def build():
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)

    # Masthead: dark band, huge date, gold subtitle, gold rule below.
    d.rectangle([0, 0, W, 150], fill=NAVY)
    title = font(BOLD, 64)
    d.text((W / 2, 30), "28 NOVEMBER 2026", font=title, fill=(255, 255, 255),
           anchor="ma")
    sub = font(BOLD, 23)
    d.text((W / 2, 108), "THE WORLD IN ONE DAY  \u00b7  SATURDAY",
           font=sub, fill=GOLD, anchor="ma")
    d.rectangle([0, 150, W, 157], fill=GOLD)

    # Six blocks: two columns, three rows.
    margin, gutter = 24, 24
    bw, bh = 476, 248
    top = 172
    tag_f = font(BOLD, 21)
    head_f = font(BOLD, 29)
    det_f = font(PLAIN, 20)

    for i, (tag, accent, icon, headline, detail) in enumerate(STORIES):
        col, row = i % 2, i // 2
        x0 = margin + col * (bw + gutter)
        y0 = top + row * (bh + 16)
        d.rectangle([x0, y0, x0 + bw, y0 + bh], fill=(255, 255, 255),
                    outline=BORDER, width=2)
        d.rectangle([x0, y0, x0 + 10, y0 + bh], fill=accent)

        # Icon in a pale disc, region tag beside it.
        cx, cy = x0 + 52, y0 + 48
        d.ellipse([cx - 34, cy - 34, cx + 34, cy + 34], fill=tint(accent))
        icon(d, cx, cy, accent)
        d.text((x0 + 102, y0 + 34), tag, font=tag_f, fill=accent)

        # Headline (two lines at most) then the detail line.
        lines = wrap(d, headline, head_f, bw - 48)
        y = y0 + 96
        for line in lines[:2]:
            d.text((x0 + 24, y), line, font=head_f, fill=NAVY)
            y += 36
        y += 6
        for line in wrap(d, detail, det_f, bw - 48)[:2]:
            d.text((x0 + 24, y), line, font=det_f, fill=GREY)
            y += 26

    # Footer band: every story is from this one day.
    d.rectangle([0, 960, W, H], fill=NAVY)
    foot = font(PLAIN, 21)
    d.text((W / 2, 978),
           "Every story above happened or was first reported on Saturday 28 November 2026.",
           font=foot, fill=(255, 255, 255), anchor="ma")
    return img


if __name__ == "__main__":
    build().save("entry.png")
    print("wrote entry.png")
