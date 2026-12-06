#!/usr/bin/env python3
"""Draw the one-image summary of Sunday 6 December 2026 world news.

Layout (1024x1024, Pillow only, fully deterministic):
  masthead -> lead story (Fort Hood execution) -> three story cards
  (China tunnel fire, Saudi-Houthi, Pakistan mine attack) -> two wide
  cards (satellite interception, MI6 toll) -> briefs ticker -> footer.
Every picture on the page is drawn with Pillow shapes from the news data
below; no photo or pasted image is used anywhere.
"""
import os
from PIL import Image, ImageDraw, ImageFont

HERE = os.path.dirname(os.path.abspath(__file__))
FD = "/usr/share/fonts/truetype/dejavu"

PAPER = (247, 243, 231)
INK = (22, 22, 22)
NAVY = (18, 38, 66)
NAVY_LT = (30, 62, 102)
RED = (178, 34, 44)
GOLD = (197, 146, 44)
GREY = (96, 92, 82)
RULE = (70, 66, 56)
CARD = (255, 253, 246)
SKY = (214, 230, 242)
ORANGE = (224, 110, 30)
FLAME = (240, 160, 40)
DARK = (28, 28, 34)

W, H = 1024, 1024


def f(name, size):
    return ImageFont.truetype(os.path.join(FD, name), size)


SERIF_B = lambda s: f("DejaVuSerif-Bold.ttf", s)   # noqa: E731
SERIF = lambda s: f("DejaVuSerif.ttf", s)          # noqa: E731
SANS_B = lambda s: f("DejaVuSans-Bold.ttf", s)     # noqa: E731
SANS = lambda s: f("DejaVuSans.ttf", s)            # noqa: E731


def wrap(draw, text, font, width):
    words, lines, cur = text.split(), [], ""
    for w_ in words:
        trial = (cur + " " + w_).strip()
        if draw.textlength(trial, font=font) <= width:
            cur = trial
        else:
            if cur:
                lines.append(cur)
            cur = w_
    if cur:
        lines.append(cur)
    return lines


def para(draw, xy, text, font, width, fill=INK, leading=None):
    x, y = xy
    lh = leading or int(font.size * 1.28)
    for ln in wrap(draw, text, font, width):
        draw.text((x, y), ln, font=font, fill=fill)
        y += lh
    return y


def headline(draw, xy, text, font, width, fill=INK):
    return para(draw, xy, text, font, width, fill=fill, leading=int(font.size * 1.12))


# ---------------------------------------------------------------- pictures
def draw_flag(d, box):
    x0, y0, x1, y1 = box
    w, h = x1 - x0, y1 - y0
    stripe = h / 13.0
    for i in range(13):
        d.rectangle([x0, y0 + i * stripe, x1, y0 + (i + 1) * stripe],
                    fill=(178, 34, 52) if i % 2 == 0 else (255, 255, 255))
    cw, ch = w * 0.4, stripe * 7
    d.rectangle([x0, y0, x0 + cw, y0 + ch], fill=(30, 50, 110))
    for r in range(5):
        for c in range(6):
            sx = x0 + cw * (c + 0.5) / 6
            sy = y0 + ch * (r + 0.5) / 5
            d.ellipse([sx - 2.5, sy - 2.5, sx + 2.5, sy + 2.5], fill=(255, 255, 255))


def draw_tunnel(d, box):
    x0, y0, x1, y1 = box
    d.rectangle(box, fill=(52, 48, 44))
    d.pieslice([x0 + 18, y0 + 10, x1 - 18, y1 + 60], 180, 360, fill=(24, 22, 20))
    d.arc([x0 + 18, y0 + 10, x1 - 18, y1 + 60], 180, 360, fill=(200, 200, 190), width=4)
    cx = (x0 + x1) // 2
    # flame: stacked triangles
    for (w_, h_, col) in ((70, 92, ORANGE), (48, 66, FLAME), (26, 40, (250, 220, 90))):
        d.polygon([(cx - w_ // 2, y1 - 8), (cx + w_ // 2, y1 - 8), (cx, y1 - 8 - h_)], fill=col)
    for (sx, sy, r) in ((x0 + 40, y0 + 26, 7), (x1 - 52, y0 + 34, 9), (x1 - 84, y0 + 18, 6)):
        d.ellipse([sx - r, sy - r, sx + r, sy + r], fill=(120, 116, 108))


def draw_desert(d, box):
    x0, y0, x1, y1 = box
    d.rectangle(box, fill=(232, 196, 138))
    d.ellipse([x1 - 78, y0 + 12, x1 - 34, y0 + 56], fill=(240, 180, 80))
    d.polygon([(x0, y1), (x0 + (x1 - x0) * 0.45, y0 + 62),
               (x0 + (x1 - x0) * 0.9, y1)], fill=(206, 158, 96))
    d.polygon([(x0 + (x1 - x0) * 0.4, y1), (x0 + (x1 - x0) * 0.75, y0 + 78),
               (x1, y1)], fill=(186, 138, 80))
    # missile arc with dotted trail
    pts = []
    for t in range(0, 21):
        px = x0 + 24 + t * (x1 - x0 - 90) / 20.0
        py = y0 + 96 - 62 * (t / 20.0) ** 0.7
        pts.append((px, py))
    for i in range(0, len(pts) - 1, 2):
        d.line([pts[i], pts[i + 1]], fill=(120, 40, 40), width=3)
    d.polygon([pts[-1], (pts[-1][0] - 16, pts[-1][1] + 4), (pts[-1][0] - 6, pts[-1][1] + 14)],
              fill=(120, 40, 40))


def draw_mine(d, box):
    x0, y0, x1, y1 = box
    d.rectangle(box, fill=SKY)
    d.polygon([(x0, y1), (x0 + (x1 - x0) * 0.30, y0 + 30), (x0 + (x1 - x0) * 0.62, y1)],
              fill=(120, 118, 110))
    d.polygon([(x0 + (x1 - x0) * 0.45, y1), (x0 + (x1 - x0) * 0.72, y0 + 52),
               (x1, y1)], fill=(96, 94, 88))
    d.polygon([(x0 + (x1 - x0) * 0.30, y0 + 30), (x0 + (x1 - x0) * 0.38, y0 + 30),
               (x0 + (x1 - x0) * 0.36, y0 + 44), (x0 + (x1 - x0) * 0.32, y0 + 44)],
              fill=(255, 255, 255))
    # headframe tower
    bx = x0 + (x1 - x0) * 0.78
    d.line([(bx, y1), (bx - 16, y0 + 46)], fill=(40, 38, 34), width=5)
    d.line([(bx, y1), (bx + 16, y0 + 46)], fill=(40, 38, 34), width=5)
    d.line([(bx - 16, y0 + 46), (bx + 16, y0 + 46)], fill=(40, 38, 34), width=5)
    d.line([(bx, y0 + 46), (bx, y0 + 30)], fill=(40, 38, 34), width=5)
    d.ellipse([bx - 7, y0 + 22, bx + 7, y0 + 36], fill=(40, 38, 34))


def draw_satellite(d, box):
    x0, y0, x1, y1 = box
    d.rectangle(box, fill=(14, 24, 44))
    for (sx, sy) in ((x0 + 22, y0 + 18), (x0 + 70, y0 + 34), (x1 - 30, y0 + 16),
                      (x0 + 44, y1 - 24), (x1 - 60, y1 - 30)):
        d.ellipse([sx - 2, sy - 2, sx + 2, sy + 2], fill=(255, 255, 255))
    cx, cy = (x0 + x1) // 2, (y0 + y1) // 2 + 6
    d.ellipse([x0 + 16, y0 + 12, x1 - 16, y1 - 12], outline=(90, 140, 190), width=2)
    # satellite body + panels
    d.rectangle([cx - 26, cy - 12, cx + 26, cy + 12], fill=(200, 205, 215))
    d.rectangle([cx - 62, cy - 8, cx - 28, cy + 8], fill=(60, 110, 190))
    d.rectangle([cx + 28, cy - 8, cx + 62, cy + 8], fill=(60, 110, 190))
    d.line([(cx - 62, cy), (cx + 62, cy)], fill=(40, 70, 130), width=1)
    # interceptor projectile on the orbit
    d.ellipse([x1 - 52, y0 + 26, x1 - 40, y0 + 38], fill=FLAME)
    d.text((x0 + 10, y1 - 24), "SHIYAN-33", font=SANS_B(13), fill=(160, 190, 220))


def draw_toll(d, box):
    x0, y0, x1, y1 = box
    d.rectangle(box, fill=NAVY)
    d.text((x0 + 14, y0 + 8), "600,000+", font=SERIF_B(42), fill=(255, 255, 255))
    d.text((x0 + 14, y0 + 56), "Russian troops killed, says the MI6 chief", font=SANS_B(15),
           fill=(200, 210, 225))
    # one row of small figures along the bottom edge
    for c in range(24):
        fx = x0 + 16 + c * 19
        fy = y1 - 12
        d.ellipse([fx - 3, fy - 11, fx + 3, fy - 5], fill=(150, 170, 200))
        d.rectangle([fx - 3, fy - 5, fx + 3, fy + 2], fill=(150, 170, 200))


# ------------------------------------------------------------------- page
img = Image.new("RGB", (W, H), PAPER)
d = ImageDraw.Draw(img)

# Masthead
d.rectangle([0, 0, W, 116], fill=NAVY)
d.text((32, 14), "THE WORLD IN ONE DAY", font=SERIF_B(46), fill=(255, 255, 255))
d.text((32, 72), "SUNDAY  6  DECEMBER  2026", font=SANS_B(24), fill=(240, 200, 90))
d.text((W - 32, 76), "WORLD NEWS  •  ONE IMAGE", font=SANS(18), fill=(200, 210, 225),
       anchor="ra")
d.rectangle([0, 116, W, 120], fill=GOLD)

# ---- Lead story: Fort Hood execution
y = 136
d.text((32, y), "LEAD STORY  •  UNITED STATES", font=SANS_B(16), fill=RED)
y += 28
headline(d, (32, y), "Fort Hood gunman executed by firing squad", SERIF_B(40), 560)
y += 92
para(d, (32, y),
     "Former US Army Major Nidal Hasan was executed at Fort Hood, Texas, "
     "for the 2009 shooting that killed 13 people. It is the first US "
     "military execution since 1961.",
     SANS(21), 560)
draw_flag(d, (624, 136, 992, 316))
d.rectangle([624, 316, 992, 320], fill=RULE)
d.text((624, 326), "First military execution in 65 years.", font=SANS(16), fill=GREY)
d.line([32, 396, 992, 396], fill=RULE, width=2)

# ---- Three story cards
cards = [
    ("CHINA", "Tunnel fire kills 26",
     "A truck caught fire inside an expressway tunnel in Fujian province; "
     "26 people trapped inside died, state media reported.", draw_tunnel),
    ("MIDDLE EAST", "Coalition hits back at Houthis",
     "The Saudi-led coalition launched a \u201cdecisive military response\u201d "
     "after Houthi attacks, as the group threatened Riyadh.", draw_desert),
    ("PAKISTAN", "Mine attack kills eight hostages",
     "Militants stormed Barrick's Reko Diq mine in Balochistan; eight "
     "hostages died, incl. an Australian and two South Africans. "
     "All seven gunmen were killed.", draw_mine),
]
cy, ch = 414, 330
cw = 304
for i, (tag, head, body, art) in enumerate(cards):
    x0 = 32 + i * (cw + 16)
    d.rectangle([x0, cy, x0 + cw, cy + ch], fill=CARD, outline=RULE, width=1)
    art(d, (x0 + 1, cy + 1, x0 + cw - 1, cy + 118))
    ty = cy + 128
    d.text((x0 + 14, ty), tag, font=SANS_B(14), fill=RED)
    ty = headline(d, (x0 + 14, ty + 22), head, SERIF_B(25), cw - 28)
    para(d, (x0 + 14, ty + 8), body, SANS(16), cw - 28)

# ---- Two wide cards
wy, wh = 760, 126
# satellite
d.rectangle([32, wy, 504, wy + wh], fill=CARD, outline=RULE, width=1)
draw_satellite(d, (33, wy + 1, 210, wy + wh - 1))
d.text((224, wy + 10), "CHINA  •  SPACE", font=SANS_B(14), fill=RED)
hy = headline(d, (224, wy + 32), "China tested satellite intercept", SERIF_B(20), 266)
para(d, (224, hy + 6), "Reuters: a satellite fired a projectile at a "
     "missile in flight \u2014 a first.", SANS(14), 266)
# MI6 toll
d.rectangle([520, wy, 992, wy + wh], fill=CARD, outline=RULE, width=1)
draw_toll(d, (521, wy + 1, 991, wy + wh - 1))

# ---- Briefs ticker
by = 898
d.rectangle([0, by, W, by + 2], fill=GOLD)
d.text((32, by + 14), "ALSO TODAY", font=SANS_B(16), fill=RED)
briefs = [
    "Trump names Mike Waltz press secretary.",
    "Nvidia delays its quarterly filing.",
    "OpenAI, Anthropic warn of crypto flaws.",
    "Mangione asks for a 25-year maximum.",
]
yy = by + 40
for i, b in enumerate(briefs):
    bx = 48 if i % 2 == 0 else 540
    byy = yy + (i // 2) * 26
    d.text((bx, byy), "\u2022  " + b, font=SANS(16), fill=INK)
d.text((32, 1002), "Sources: BBC, Reuters, Japan Today, SCMP, The Verge  •  Events of 6 December 2026",
       font=SANS(13), fill=GREY)

img.save(os.path.join(HERE, "entry.png"), optimize=True)
print("saved", os.path.join(HERE, "entry.png"),
      os.path.getsize(os.path.join(HERE, "entry.png")), "bytes")
