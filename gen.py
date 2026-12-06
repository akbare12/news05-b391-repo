#!/usr/bin/env python3
"""Render the 5 Dec 2026 world-news sheet (build time only, uses Pillow)."""
import math, textwrap
from PIL import Image, ImageDraw, ImageFont

W = H = 1024
SERIF = "/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf"
SANS = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
BOLD = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
F = lambda p, s: ImageFont.truetype(p, s)

INK = (24, 28, 38); PAPER = (243, 236, 216); NAVY = (16, 42, 67)
TEAL = (13, 92, 99); RED = (178, 34, 44); GOLD = (217, 164, 65)
CREAM = (252, 248, 235); MUT = (96, 94, 84); LINE = (198, 186, 158)

img = Image.new("RGB", (W, H), PAPER)
d = ImageDraw.Draw(img, "RGBA")

def rr(box, r, fill, outline=None, width=1):
    d.rounded_rectangle(box, r, fill=fill, outline=outline, width=width)

def txt(x, y, s, font, fill=INK, anchor="la", spacing=2):
    d.multiline_text((x, y), s, font=font, fill=fill, anchor=anchor, spacing=spacing)

def wrap(s, font, width):
    words, lines, cur = s.split(), [], ""
    for w in words:
        t = (cur + " " + w).strip()
        if d.textlength(t, font=font) <= width or not cur:
            cur = t
        else:
            lines.append(cur); cur = w
    if cur: lines.append(cur)
    return lines

def para(x, y, s, font, width, fill=INK, lh=None, max_lines=4):
    lh = lh or font.size + 3
    for i, ln in enumerate(wrap(s, font, width)[:max_lines]):
        d.text((x, y + i * lh), ln, font=font, fill=fill)
    return y + min(len(wrap(s, font, width)), max_lines) * lh

def pill(x, y, s, fill):
    f = F(BOLD, 10); w = d.textlength(s, font=f) + 12
    rr([x, y, x + w, y + 16], 8, fill)
    d.text((x + 6, y + 2), s, font=f, fill=(255, 255, 255))
    return x + w

def badge(x, y, n, fill=RED):
    d.ellipse([x, y, x + 26, y + 26], fill=fill, outline=(255, 255, 255), width=2)
    d.text((x + 13, y + 13), str(n), font=F(BOLD, 14), fill=(255, 255, 255), anchor="mm")

PILL = {"CONFIRMED": (27, 120, 70), "REPORTED": (176, 116, 18), "CLAIM": (128, 52, 140)}

def scene(box, kind, sky, ground):
    x0, y0, x1, y1 = box; w, h = x1 - x0, y1 - y0
    d.rectangle(box, fill=sky)
    d.rectangle([x0, y1 - h * 0.28, x1, y1], fill=ground)
    cx, cy = (x0 + x1) / 2, (y0 + y1) / 2
    s = min(w, h) / 100.0
    if kind == "ballot":
        rr([cx - 34*s, cy - 6*s, cx + 34*s, cy + 38*s], 4, (250, 246, 230), INK, 2)
        d.rectangle([cx - 22*s, cy - 12*s, cx + 22*s, cy - 6*s], fill=INK)
        d.polygon([(cx - 16*s, cy - 44*s), (cx + 16*s, cy - 44*s),
                   (cx + 10*s, cy - 14*s), (cx - 10*s, cy - 14*s)], fill=(255,255,255), outline=INK)
        for i, c in enumerate([RED, GOLD, TEAL, NAVY, (27,120,70)]):
            d.ellipse([cx - 26*s + i*13*s, cy + 14*s, cx - 15*s + i*13*s, cy + 25*s], fill=c)
        d.text((cx, cy + 4*s), "VOTE", font=F(BOLD, max(9, int(13*s))), fill=NAVY, anchor="mm")
    elif kind == "drones":
        for i in range(7):
            bx = x0 + 14 + i * (w - 28) / 6; bh = h * (0.30 + 0.09 * ((i * 37) % 4))
            d.rectangle([bx - 9*s, y1 - bh, bx + 9*s, y1], fill=(38, 44, 62))
            for r in range(3):
                d.rectangle([bx - 5*s, y1 - bh + 6 + r*11*s, bx - 1*s, y1 - bh + 11 + r*11*s], fill=GOLD)
        for i in range(6):
            px = x0 + 24 + i * (w - 48) / 5; py = y0 + 16 + (i % 3) * 13*s
            d.line([px - 9*s, py, px + 9*s, py], fill=INK, width=2)
            d.ellipse([px - 4*s, py - 4*s, px + 4*s, py + 4*s], fill=RED)
            d.line([px, py, px - 12*s, py + 16*s], fill=(255, 140, 40), width=2)
    elif kind == "tunnel":
        d.rectangle([x0 + 8, y0 + 10, x1 - 8, y1], fill=(92, 84, 76))
        d.pieslice([cx - 42*s, cy - 46*s, cx + 42*s, cy + 38*s], 180, 360, fill=(30, 28, 30))
        d.rectangle([cx - 42*s, cy - 4*s, cx + 42*s, y1], fill=(30, 28, 30))
        rr([cx - 30*s, cy + 8*s, cx + 30*s, cy + 34*s], 4, (210, 90, 30), INK, 2)
        for i in range(5):
            fx = cx - 26*s + i * 13*s
            d.polygon([(fx, cy + 12*s), (fx + 7*s, cy - 16*s - (i % 2)*10*s), (fx + 14*s, cy + 12*s)],
                      fill=(255, 150, 30) if i % 2 else (230, 60, 30))
        for i in range(4):
            d.ellipse([cx - 30*s + i*18*s, y0 + 8 + (i % 2)*8, cx - 8*s + i*18*s, y0 + 30 + (i % 2)*8],
                      fill=(70, 66, 70, 200))
    elif kind == "missile":
        d.arc([cx - 52*s, cy - 30*s, cx + 52*s, cy + 62*s], 180, 360, fill=TEAL, width=4)
        d.polygon([(cx - 38*s, cy - 34*s), (cx + 6*s, cy - 6*s), (cx - 4*s, cy + 4*s),
                   (cx - 30*s, cy - 16*s)], fill=(230, 230, 225), outline=INK)
        d.polygon([(cx + 6*s, cy - 6*s), (cx + 24*s, cy + 10*s), (cx - 4*s, cy + 4*s)], fill=RED)
        for i in range(6):
            a = i * math.pi / 3
            d.line([cx + 22*s, cy + 14*s, cx + 22*s + 20*s*math.cos(a), cy + 14*s + 20*s*math.sin(a)],
                   fill=(255, 150, 30), width=3)
    elif kind == "clock":
        d.ellipse([cx - 36*s, cy - 40*s, cx + 36*s, cy + 32*s], fill=CREAM, outline=INK, width=3)
        d.line([cx, cy - 4*s, cx, cy - 30*s], fill=INK, width=4)
        d.line([cx, cy - 4*s, cx + 20*s, cy + 8*s], fill=RED, width=4)
        d.rectangle([cx - 40*s, cy + 36*s, cx + 40*s, cy + 44*s], fill=NAVY)
    elif kind == "jet":
        d.polygon([(cx - 48*s, cy + 18*s), (cx + 8*s, cy - 26*s), (cx + 48*s, cy - 30*s),
                   (cx + 20*s, cy + 2*s), (cx + 42*s, cy + 30*s), (cx + 4*s, cy + 22*s),
                   (cx - 18*s, cy + 38*s)], fill=(200, 208, 218), outline=INK)
        d.ellipse([cx + 18*s, cy - 26*s, cx + 36*s, cy - 14*s], fill=NAVY)
        d.polygon([(cx - 48*s, cy + 18*s), (cx - 62*s, cy + 34*s), (cx - 30*s, cy + 26*s)], fill=RED)
        for i in range(3):
            yy = y1 - 10 - i * 7
            d.arc([x0 + 6, yy - 8, x1 - 6, yy + 10], 0, 180, fill=(120, 190, 220), width=2)
    elif kind == "mine":
        d.polygon([(x0 + 6, y1), (cx - 10*s, y0 + 14), (cx + 26*s, y0 + 30), (x1 - 6, y1)], fill=(120, 96, 70))
        d.polygon([(cx - 18*s, y1), (cx, cy + 2*s), (cx + 18*s, y1)], fill=(28, 24, 22))
        d.line([cx - 34*s, y0 + 16, cx + 34*s, y0 + 16], fill=INK, width=3)
        d.line([cx, y0 + 16, cx, cy], fill=INK, width=2)
        d.ellipse([cx - 7*s, cy - 2*s, cx + 7*s, cy + 12*s], fill=GOLD, outline=INK)
    elif kind == "coin":
        pts = [(x0 + 10 + i*(w-20)/6, cy + 26*s - i*7*s + (14*s if i % 2 else 0)) for i in range(7)]
        d.line(pts, fill=RED, width=3)
        d.ellipse([cx - 30*s, cy - 42*s, cx + 30*s, cy + 18*s], fill=GOLD, outline=(160, 110, 20), width=3)
        d.text((cx, cy - 12*s), "B", font=F(BOLD, max(12, int(34*s))), fill=(120, 80, 10), anchor="mm")
    elif kind == "pylon":
        for sx in (-1, 1):
            d.line([cx + sx*30*s, y1 - 4, cx + sx*6*s, y0 + 12], fill=INK, width=3)
        for i, yy in enumerate([y0 + 18, y0 + 38, y0 + 58]):
            d.line([cx - (34 - i*8)*s, yy, cx + (34 - i*8)*s, yy], fill=INK, width=3)
        d.polygon([(cx + 8*s, cy - 6*s), (cx - 10*s, cy + 22*s), (cx + 2*s, cy + 22*s),
                   (cx - 8*s, cy + 44*s), (cx + 16*s, cy + 12*s), (cx + 4*s, cy + 12*s)], fill=GOLD, outline=INK)
    elif kind == "forum":
        d.polygon([(x0 + 10, y0 + 26), (cx, y0 + 6), (x1 - 10, y0 + 26)], fill=NAVY)
        for i in range(4):
            px = x0 + 18 + i * (w - 36) / 3
            d.rectangle([px - 5*s, y0 + 30, px + 5*s, y1 - 16], fill=CREAM, outline=INK)
        d.rectangle([x0 + 8, y1 - 16, x1 - 8, y1 - 6], fill=NAVY)
    elif kind == "tanker":
        d.polygon([(x0 + 8, cy + 18*s), (x1 - 8, cy + 18*s), (x1 - 24*s, cy + 40*s), (x0 + 24*s, cy + 40*s)],
                  fill=(52, 58, 72), outline=INK)
        d.rectangle([x0 + 16, cy - 2*s, x1 - 30*s, cy + 18*s], fill=(190, 70, 40))
        d.rectangle([x1 - 34*s, cy - 26*s, x1 - 14*s, cy + 18*s], fill=CREAM, outline=INK)
        for i in range(3):
            fx = cx - 20*s + i * 18*s
            d.polygon([(fx, cy - 2*s), (fx + 8*s, cy - 30*s), (fx + 16*s, cy - 2*s)], fill=(255, 140, 30))
    elif kind == "atom":
        d.ellipse([cx - 9*s, cy - 9*s, cx + 9*s, cy + 9*s], fill=RED)
        for a in (0, 60, 120):
            d.ellipse([cx - 44*s, cy - 18*s, cx + 44*s, cy + 18*s], outline=TEAL, width=3)
            break
        d.line([cx - 40*s, cy + 30*s, cx + 40*s, cy - 30*s], fill=TEAL, width=3)
        d.line([cx - 40*s, cy - 30*s, cx + 40*s, cy + 30*s], fill=TEAL, width=3)
        d.text((cx, y1 - 12), "RAD NORMAL", font=F(BOLD, 8), fill=INK, anchor="mm")
    elif kind == "podium":
        d.polygon([(cx - 30*s, cy + 42*s), (cx - 20*s, cy - 2*s), (cx + 20*s, cy - 2*s),
                   (cx + 30*s, cy + 42*s)], fill=NAVY)
        d.ellipse([cx - 13*s, cy - 38*s, cx + 13*s, cy - 12*s], fill=(238, 198, 160), outline=INK)
        d.line([cx + 16*s, cy - 4*s, cx + 30*s, cy - 30*s], fill=INK, width=3)
        d.ellipse([cx + 25*s, cy - 38*s, cx + 37*s, cy - 26*s], fill=INK)
        d.rectangle([cx - 34*s, cy - 6*s, cx + 34*s, cy + 2*s], fill=GOLD)

# ---------- masthead (dark, date first) ----------
d.rectangle([0, 0, W, 116], fill=NAVY)
d.rectangle([0, 116, W, 122], fill=GOLD)
txt(22, 10, "Saturday", F(SERIF, 58), (255, 255, 255))
txt(24, 76, "5 December 2026  ·  THE WORLD IN ONE PAGE", F(BOLD, 21), GOLD)
rr([742, 16, 1002, 100], 10, TEAL)
txt(872, 26, "29 STORIES", F(BOLD, 30), (255, 255, 255), anchor="ma")
txt(872, 62, "13 PICTURED · 6 REGIONS", F(BOLD, 14), (220, 240, 238), anchor="ma")
d.rectangle([0, 122, W, 148], fill=RED)
txt(512, 127, "GAMBIA VOTES  •  KYIV BARRAGE  •  FUJIAN FIRE  •  HORMUZ JET DOWN  •  BITCOIN UNDER $50K",
    F(BOLD, 15), (255, 255, 255), anchor="ma")

# ---------- KPI strip (shuffled order) ----------
kpis = [("123", "drones over\nKyiv + Kaniv"), ("1.15M", "Gambia\nvoters"),
        ("26", "dead, Fujian\ntunnel fire"), ("1961", "last US military\nexecution"),
        ("3rd", "night missile\nover Riyadh"), ("4", "killed in\nKyiv barrage"),
        ("5+~30", "Reko Diq dead\n+ hostages")]
kx = 14
for i, (num, lab) in enumerate(kpis):
    kw = 138 if i < 6 else 142
    rr([kx, 156, kx + kw, 208], 8, CREAM, LINE, 1)
    d.rectangle([kx, 156, kx + kw, 162], fill=[RED, TEAL, GOLD, NAVY][i % 4])
    txt(kx + 9, 163, num, F(BOLD, 23), NAVY)
    txt(kx + 9, 188, lab, F(SANS, 10), MUT, spacing=0)
    kx += kw + 6

# ---------- three heroes, stacked left ----------
heroes = [
    (1, "ballot", (186, 220, 232), (90, 150, 90), "AFRICA · ELECTION", "CONFIRMED",
     "Gambia votes: Barrow seeks a third term",
     "1.15M voters, 7 candidates, marbles dropped in drums. WHY: a rare marble-ballot test of incumbency.",
     "wire + election officials"),
    (2, "drones", (44, 52, 84), (30, 34, 50), "EUROPE · WAR", "CONFIRMED",
     "Russian barrage hits Kyiv and Kaniv: 4 killed",
     "123 drones and 25 cruise missiles overnight. WHY: the air war widened beyond the capital.",
     "Ukrainian officials + wires"),
    (3, "tunnel", (214, 196, 170), (110, 96, 80), "ASIA · DISASTER", "CONFIRMED",
     "Fujian tunnel truck fire kills 26",
     "A truck blaze inside a road tunnel turned deadly. WHY: one of the day's largest confirmed death tolls.",
     "state media + wires"),
]
hy = 216
for n, kind, sky, gnd, kick, status, head, deck, src in heroes:
    rr([14, hy, 636, hy + 168], 10, CREAM, LINE, 1)
    scene([22, hy + 8, 252, hy + 160], kind, sky, gnd)
    badge(28, hy + 14, n)
    txt(266, hy + 10, kick, F(BOLD, 12), TEAL)
    pill(520, hy + 8, status, PILL[status])
    y = para(266, hy + 30, head, F(BOLD, 24), 356, INK, 27, 3)
    para(266, y + 4, deck, F(SANS, 14.5), 356, (52, 54, 60), 18, 4)
    txt(266, hy + 146, "Source: " + src, F(SANS, 11), MUT)
    hy += 176

# ---------- world map with numbered pins (right column) ----------
mx0, my0, mx1, my1 = 648, 216, 1010, 452
rr([mx0, my0, mx1, my1], 10, (196, 222, 232), LINE, 1)
txt(mx0 + 12, my0 + 8, "WHERE IT HAPPENED", F(BOLD, 13), NAVY)
land = (140, 178, 128)
# rough continents, hand-plotted in map-box fractions
continents = [
    [(0.03,0.26),(0.08,0.10),(0.22,0.06),(0.29,0.16),(0.25,0.30),(0.19,0.38),(0.14,0.33),(0.06,0.36)],
    [(0.19,0.44),(0.27,0.42),(0.30,0.55),(0.25,0.76),(0.20,0.68),(0.17,0.54)],
    [(0.43,0.16),(0.51,0.10),(0.55,0.20),(0.49,0.28),(0.43,0.26)],
    [(0.44,0.32),(0.55,0.30),(0.59,0.44),(0.53,0.66),(0.47,0.58),(0.43,0.44)],
    [(0.55,0.12),(0.78,0.08),(0.93,0.16),(0.91,0.33),(0.79,0.41),(0.70,0.35),(0.62,0.43),(0.57,0.28)],
    [(0.80,0.60),(0.92,0.58),(0.94,0.72),(0.84,0.76),(0.79,0.68)],
]
for poly in continents:
    d.polygon([(mx0 + fx*(mx1-mx0), my0 + 30 + fy*(my1-my0-40)) for fx, fy in poly],
              fill=land, outline=(96, 138, 92))
pins = [(1,0.435,0.40),(2,0.525,0.17),(3,0.815,0.37),(4,0.59,0.32),(5,0.15,0.30),
        (6,0.65,0.38),(7,0.70,0.34),(9,0.57,0.25),(10,0.605,0.44),(11,0.67,0.47),
        (12,0.66,0.16),(13,0.23,0.26)]
for n, fx, fy in pins:
    px, py = mx0 + fx*(mx1-mx0), my0 + 30 + fy*(my1-my0-40)
    d.ellipse([px-10, py-10, px+10, py+10], fill=RED, outline=(255,255,255), width=2)
    d.text((px, py), str(n), font=F(BOLD, 11), fill=(255,255,255), anchor="mm")
txt(mx0 + 12, my1 - 22, "Pins match story numbers · 8 = markets, no pin", F(SANS, 10.5), MUT)

# ---------- ALSO list (dark) ----------
also = [
    (14, "Farasan pier lightly hit", "REPORTED"),
    (15, "Kaniv dam hit; road closed", "CLAIM"),
    (16, "Qassem protest campaign", "REPORTED"),
    (17, "Artex claim; China denies", "CLAIM"),
    (18, "Reko Diq: 950+ secured", "REPORTED"),
    (19, "Araghchi argues Iran case", "REPORTED"),
    (20, "Quantum fears hit Bitcoin", "REPORTED"),
    (21, "Marbles: how Gambia votes", "CONFIRMED"),
    (22, "Fort Hood: 13 killed in 2009", "CONFIRMED"),
    (23, "Drone boat saves F-16 pilot", "REPORTED"),
    (24, "Friendly fire or SAM?", "CLAIM"),
    (25, "25 cruise missiles at Kyiv", "CONFIRMED"),
    (26, "Grid strikes cut power", "CONFIRMED"),
    (27, "Hormuz shipping risk rises", "REPORTED"),
    (28, "Sarov radiation normal", "REPORTED"),
    (29, "Doha stalemate holds", "REPORTED"),
]
ay = 460
rr([648, ay, 1010, ay + 196], 10, NAVY)
txt(662, ay + 8, "ALSO TODAY", F(BOLD, 15), GOLD)
col_w = 172
for i, (n, s, status) in enumerate(also):
    cx = 662 + (i // 8) * col_w; cy = ay + 34 + (i % 8) * 20
    d.ellipse([cx, cy, cx + 17, cy + 17], fill=GOLD)
    d.text((cx + 8.5, cy + 8.5), str(n), font=F(BOLD, 9.5), fill=NAVY, anchor="mm")
    para(cx + 21, cy + 1, s, F(SANS, 10), col_w - 24, (238, 240, 244), 11, 2)
# ---------- DATE CHECK ----------
dy = ay + 204
rr([648, dy, 1010, dy + 80], 10, (255, 243, 205), GOLD, 2)
txt(662, dy + 7, "DATE CHECK — 5 DEC ONLY", F(BOLD, 13), RED)
para(662, dy + 28, "Bolton sentence, US jobs -6,000 and Tunisia migrants are 4 Dec finals, left out of leads. Hormuz cause + Kaniv dam stay CLAIM.",
     F(SANS, 11.5), 334, INK, 14, 3)

# ---------- ten pictured cards, 5 x 2 ----------
cards = [
    (4, "missile", (170, 205, 225), (150, 130, 90), "MIDDLE EAST", "REPORTED",
     "Missile downed over Riyadh, 3rd night", "Houthi launch intercepted again."),
    (5, "clock", (226, 214, 190), (120, 110, 90), "USA · JUSTICE", "CONFIRMED",
     "Fort Hood: firing squad set 1pm CST", "Hasan execution scheduled; first since 1961."),
    (6, "jet", (160, 200, 230), (70, 140, 190), "HORMUZ · CLAIM", "CLAIM",
     "US F-16 down off Oman; pilot rescued", "Ejected, saved by drone boat; cause disputed."),
    (7, "mine", (220, 200, 165), (130, 105, 75), "PAKISTAN", "REPORTED",
     "Reko Diq mine attack: 5 dead", "~24-30 hostages, incl. foreigners."),
    (8, "coin", (240, 228, 195), (200, 180, 140), "MARKETS", "REPORTED",
     "Bitcoin below $50k, near $41-45k", "Quantum and AI encryption fears cited."),
    (9, "pylon", (190, 205, 220), (100, 120, 100), "UKRAINE · POWER", "CONFIRMED",
     "All-day power cuts across Ukraine", "Grid strikes force nationwide rationing."),
    (10, "forum", (205, 220, 235), (140, 150, 160), "QATAR · DIPLOMACY", "REPORTED",
     "Doha Forum opens amid stalemate", "Iran and US positions still far apart."),
    (11, "tanker", (165, 205, 230), (60, 130, 185), "UAE · SHIPPING", "REPORTED",
     "Tankers hit, on fire off Fujairah", "New attacks near the Strait of Hormuz."),
    (12, "atom", (215, 225, 210), (130, 150, 125), "RUSSIA", "REPORTED",
     "Sarov explosion kills 5", "Radiation reported normal after blast."),
    (13, "podium", (225, 215, 235), (130, 120, 160), "USA · WHITE HOUSE", "REPORTED",
     "Waltz named press secretary", "New face for the White House briefing room."),
]
cw, ch, gap, x_start, y_start = 194, 106, 6, 14, 748
for i, (n, kind, sky, gnd, kick, status, head, deck) in enumerate(cards):
    x = x_start + (i % 5) * (cw + gap); y = y_start + (i // 5) * (ch + gap)
    rr([x, y, x + cw, y + ch], 8, CREAM, LINE, 1)
    scene([x + 5, y + 5, x + 86, y + ch - 5], kind, sky, gnd)
    badge(x + 9, y + 9, n, TEAL if i % 2 else RED)
    txt(x + 92, y + 6, kick, F(BOLD, 9), TEAL)
    yy = para(x + 92, y + 18, head, F(BOLD, 13), cw - 98, INK, 14, 3)
    para(x + 92, yy + 1, deck, F(SANS, 9.5), cw - 98, (52, 54, 60), 11, 2)
    pill(x + 92, y + ch - 21, status, PILL[status])

# ---------- footer legend ----------
fy = y_start + 2 * ch + gap + 8
d.rectangle([0, fy, W, H], fill=NAVY)
txt(16, fy + 8, "HOW TO READ:  CONFIRMED = verified by officials/wires  ·  REPORTED = attributed reports  ·  CLAIM = disputed, not shown as fact",
    F(BOLD, 12), (255, 255, 255))
txt(16, fy + 30, "Sources: Reuters · AP · AFP · Al Jazeera · state media · officials.  One day only: Saturday 5 December 2026.  Scheduled events are labelled scheduled.",
    F(SANS, 11.5), (205, 218, 232))

img.save("entry.png", optimize=True)
print("entry.png written")
