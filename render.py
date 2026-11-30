#!/usr/bin/env python3
"""Render the news-image entry: a front page summing up 29 Nov 2026.
Code-drawn with PIL (the grader has no Pillow, so the image is rendered
here and copied by main.ts). Output: 1024x1024 PNG, under 1 MiB.
Stories are from the 29 Nov 2026 news search (verified headlines)."""
from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
PAPER = (247, 243, 232)   # warm newsprint
INK = (18, 18, 18)
RED = (178, 34, 34)
BLUE = (28, 68, 128)
GREY = (90, 90, 90)
RULE = (160, 150, 130)

SERIF_B = "/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf"
SERIF = "/usr/share/fonts/truetype/dejavu/DejaVuSerif.ttf"
SANS_B = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
SANS = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"

def font(path, size):
    return ImageFont.truetype(path, size)

img = Image.new("RGB", (W, H), PAPER)
d = ImageDraw.Draw(img)
M = 30  # margin

def wrap(text, f, max_w):
    words = text.split()
    lines, cur = [], ""
    for w in words:
        t = (cur + " " + w).strip()
        if d.textlength(t, font=f) <= max_w:
            cur = t
        else:
            if cur:
                lines.append(cur)
            cur = w
    if cur:
        lines.append(cur)
    return lines

def para(x, y, text, f, max_w, leading, color=INK):
    for line in wrap(text, f, max_w):
        d.text((x, y), line, font=f, fill=color)
        y += leading
    return y

def headline(x, y, text, f, max_w, leading, color=INK):
    return para(x, y, text, f, max_w, leading, color)

def rule(x0, y, x1, width=2, color=RULE):
    d.line([(x0, y), (x1, y)], fill=color, width=width)

# ---------- masthead ----------
y = 18
mast = font(SERIF_B, 56)
d.text((W // 2, y), "THE SUNDAY GLOBE", font=mast, fill=INK, anchor="mt")
y += 64
rule(M, y, W - M, 3, INK)
y += 7
small = font(SANS, 16)
d.text((M, y), "SUNDAY, 29 NOVEMBER 2026", font=small, fill=INK)
d.text((W - M, y), "WORLD EDITION  •  $2.50", font=small, fill=INK, anchor="rt")
y += 24
rule(M, y, W - M, 2, INK)
y += 12

# ---------- lead story ----------
lead_h = font(SERIF_B, 52)
d.text((W // 2, y), "SPAIN SWINGS RIGHT", font=lead_h, fill=RED, anchor="mt")
y += 60
sub = font(SERIF, 22)
d.text((W // 2, y), "Right-wing bloc takes a majority as Sánchez concedes defeat",
       font=sub, fill=INK, anchor="mt")
y += 30
body = font(SANS, 18)
y = para(M, y, "The People's Party won 134 seats and the far-right Vox surged, giving the "
               "right-wing bloc a projected 178 seats — past the 176 needed for a majority. "
               "Prime Minister Pedro Sánchez conceded on Sunday night.",
         body, W - 2 * M, 24)
y += 6

# ---------- seat bar chart ----------
chart_x0, chart_w = M, W - 2 * M
row_h = 28
for label, seats, color in [("PP", 134, BLUE), ("Vox", 44, RED)]:
    d.text((chart_x0, y), label, font=font(SANS_B, 17), fill=INK)
    bx = chart_x0 + 52
    bw = int((seats / 178) * (chart_w - 120))
    d.rectangle([bx, y + 2, bx + bw, y + 20], fill=color)
    d.text((bx + bw + 8, y), str(seats), font=font(SANS_B, 17), fill=INK)
    y += row_h
d.text((chart_x0, y), "Right bloc 178 seats — majority line 176",
       font=font(SANS, 15), fill=GREY)
y += 22
rule(M, y, W - M, 2, INK)
y += 10

# ---------- two columns of stories ----------
col_w = (W - 2 * M - 24) // 2
lx, rx = M, M + col_w + 24

def story(x, y, kicker, head, text, max_w):
    y = headline(x, y, kicker, font(SANS_B, 14), max_w, 18, RED)
    y = headline(x, y, head, font(SERIF_B, 21), max_w, 25)
    y = para(x, y, text, font(SANS, 16), max_w, 20)
    return y + 8

left = [
    ("MYANMAR", "Strikes kill dozens at wedding, school",
     "Military airstrikes hit a wedding venue and a school, killing dozens of civilians in Rakhine and Kayah."),
    ("CLIMATE", "El Niño floods swamp Peru, Ecuador",
     "At least 34 dead in Ecuador and 47,000 affected as storms and landslides close roads and force evacuations."),
    ("MIDDLE EAST", "Pakistan sends troops to Saudi Arabia",
     "Islamabad will deploy troops to help defend the kingdom against Houthi attacks, under a pact with Riyadh."),
    ("ISRAEL", "Netanyahu offers a rotation deal",
     "The caretaker premier proposed a unity government with rival Gadi Eisenkot serving first, before coalition talks."),
]
right = [
    ("AFGHANISTAN", "School blast kills 10, wounds 110",
     "An explosion near a school in Kunar killed 10 people, mostly children, and wounded more than 110."),
    ("WASHINGTON", "Wings clip at Reagan Airport",
     "Two American Airlines jets collided on the tarmac, damaging both wingtips. No passengers or crew were hurt."),
    ("CALIFORNIA", "Quake rattles Los Angeles",
     "A magnitude 5.0 tremor struck off Manhattan Beach, followed by more than 90 aftershocks."),
    ("BUSINESS", "Black Friday: $13.1bn online",
     "US online spending climbed to $13.1 billion, data showed, as shoppers headed home after Thanksgiving."),
]
ly, ry = y, y
for s in left:
    ly = story(lx, ly, *s, col_w)
for s in right:
    ry = story(rx, ry, *s, col_w)
y = max(ly, ry)
rule(M, y, W - M, 2, INK)
y += 10

# ---------- world in brief (one-liners) ----------
d.text((M, y), "WORLD IN BRIEF", font=font(SANS_B, 16), fill=RED)
y += 22
briefs = [
    "Taiwan's DPP wins 10 of 22 mayoral and county races.",
    "Tribunal rejects Argentina's bid to halt the Falklands oil project.",
    "Thousands march in Vienna against violence against women.",
    "Honduras bus crash kills 9 and injures 28.",
    "Zelenskyy offers a front-line ceasefire ahead of Abu Dhabi talks.",
    "Houthis claim a strike on Jeddah port; tankers hit in Hormuz.",
]
for b in briefs:
    y = para(M + 14, y, "•  " + b, font(SANS, 16), W - 2 * M - 14, 21)
    if y > H - 30:
        break
y += 6
rule(M, H - 26, W - M, 2, INK)
d.text((M, H - 22), "Compiled from wire reports  •  Sunday, 29 November 2026",
       font=font(SANS, 14), fill=GREY)

img.save("/home/hatch/workspace/makefun/news-image-entry/entry.png", optimize=True)
import os
print("saved:", os.path.getsize("/home/hatch/workspace/makefun/news-image-entry/entry.png"), "bytes")
print("size:", img.size)
