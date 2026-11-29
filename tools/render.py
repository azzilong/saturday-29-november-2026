#!/usr/bin/env python3
"""Render entry.png for news-image-20261129 — Sunday 29 November 2026.
Fresh code, drawn with Pillow only. Deterministic: fixed fonts, fixed
geometry, no timestamps, no randomness, no network.
Usage: python3 tools/render.py [out.png]  (default: entry.png beside main.ts)
"""
import sys
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
OUT = Path(sys.argv[1]) if len(sys.argv) > 1 else Path(__file__).resolve().parent.parent / "entry.png"

FB = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
FR = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
SB = "/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf"

def f(path, size):
    return ImageFont.truetype(path, size)

INK = (18, 18, 18)
MUT = (90, 90, 90)
RED = (178, 34, 34)
GOLD = (176, 132, 30)
PAPER = (250, 247, 238)
PANEL = (255, 255, 255)
LINE = (200, 192, 172)
BLUE = (30, 70, 130)
TEAL = (14, 110, 110)

img = Image.new("RGB", (W, H), PAPER)
d = ImageDraw.Draw(img)

def wrap(text, font, maxw):
    words, lines, cur = text.split(), [], ""
    for w_ in words:
        t = (cur + " " + w_).strip()
        if d.textlength(t, font=font) <= maxw:
            cur = t
        else:
            if cur:
                lines.append(cur)
            cur = w_
    if cur:
        lines.append(cur)
    return lines

def text(x, y, s, font, fill=INK, anchor="la"):
    d.text((x, y), s, font=font, fill=fill, anchor=anchor)

def trunc2(s, font, maxw):
    if d.textlength(s, font=font) <= maxw:
        return s
    while s and d.textlength(s + "…", font=font) > maxw:
        s = s[:-1].rstrip()
    return s + "…"

# ---------- masthead ----------
d.rectangle([0, 0, W, 62], fill=(16, 24, 40))
text(12, 10, "THE SUNDAY GLOBE", f(SB, 34), fill=(245, 240, 225))
text(1012, 8, "SUNDAY 29 NOVEMBER 2026", f(FB, 14), fill=(232, 196, 90), anchor="ra")
text(1012, 28, "THE WORLD IN ONE PAGE", f(FB, 12), fill=(200, 205, 215), anchor="ra")
text(1012, 46, "35 DATED STORIES · 9 REGIONS · 13 FIELDS", f(FB, 11), fill=(200, 205, 215), anchor="ra")
d.rectangle([0, 62, W, 65], fill=GOLD)

# ---------- stat strip ----------
stats = [
    ("350", "SEATS IN SPAIN'S CONGRESS"),
    ("7,434,677", "YES VOTES, TAIWAN REFERENDUM"),
    ("21", "DEAD AT MYANMAR WEDDING"),
    ("1,246", "DRONES RUSSIA CLAIMS DOWNED"),
    ("M5.0", "QUAKE OFF LOS ANGELES"),
    ("143mm", "RECORD RAIN IN PIURA, PERU"),
]
for i, (num, lab) in enumerate(stats):
    x0 = 10 + i * 169
    d.rectangle([x0, 68, x0 + 159, 104], outline=LINE, fill=PANEL)
    text(x0 + 80, 70, num, f(FB, 18), fill=RED, anchor="ma")
    text(x0 + 80, 92, lab, f(FB, 8), fill=MUT, anchor="ma")

# ---------- leads ----------
LEADS = [
    dict(tag="1 · MADRID · ELECTION · OFFICIAL", head="Spain votes in a snap election",
         banner="350 SEATS · 176 TO WIN",
         body="Polls open 09:00 CET, close 20:00. PP 31.5%, PSOE 29%, Vox ~18% in the final El País average; PP + Vox projected past 176 in nearly every poll.",
         why="WHY IT MATTERS: the first far-right party in central government since Franco if PP–Vox governs.",
         src="El País / Reuters · voting Sun 29 Nov", art="spain"),
    dict(tag="2 · STRAIT OF HORMUZ · WAR · CLAIM", head="Iran says two more tankers hit mines off Hormuz",
         banner="2 TANKERS · CLAIM",
         body="IRGC Navy: two unnamed tankers exploded after striking mines — one near Khasab, one east of the strait. No independent confirmation; CENTCOM calls it fabrication.",
         why="WHY IT MATTERS: the Gulf's oil route is shut by rumour until the tankers are named.",
         src="Reuters / IRGC via state media, 28 Nov · Brent $95.44", art="hormuz"),
    dict(tag="3 · TAIPEI · ELECTION · CONFIRMED", head="Taiwan final count: KMT 11, DPP 10; nuclear referendum passes",
         banner="7,434,677 YES · 62.0%",
         body="Final count ends 00:14 UTC: KMT 11 of 22 posts, DPP 10 (up from 5), independent 1. Referendum No. 22 passes 7,434,677 yes to 4,557,768 no, ending the nuclear-free policy.",
         why="WHY IT MATTERS: the “nuclear-free homeland” policy ends; the DPP's best local night in a decade.",
         src="Taiwan CEC, 29 Nov 00:14 UTC · Focus Taiwan / Reuters", art="taiwan"),
]

def art_spain(x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(135, 180, 220))
    d.rectangle([x, y + h - 34, x + w, y + h], fill=(90, 130, 90))  # ground
    d.rectangle([x + 18, y + 52, x + 118, y + h - 34], fill=(232, 222, 200))
    d.polygon([(x + 10, y + 52), (x + 68, y + 26), (x + 126, y + 52)], fill=(200, 60, 50))
    for i in range(4):
        d.rectangle([x + 28 + i * 22, y + 66, x + 40 + i * 22, y + h - 34], fill=(120, 100, 70))
    d.ellipse([x + w - 66, y + 10, x + w - 22, y + 54], fill=(240, 200, 60))
    d.rectangle([x + 168, y + 72, x + 268, y + h - 34], fill=(176, 132, 30))
    d.rectangle([x + 168, y + 72, x + 268, y + 84], fill=(120, 80, 20))
    d.rectangle([x + 200, y + 48, x + 236, y + 74], fill=(255, 255, 255), outline=(60, 60, 60))
    d.line([x + 206, y + 62, x + 216, y + 70, x + 230, y + 54], fill=RED, width=3)
    d.rectangle([x + 168, y + 96, x + 268, y + 104], fill=(200, 60, 50))
    d.rectangle([x + 168, y + 104, x + 268, y + 112], fill=(240, 200, 60))
    for i, cx in enumerate([150, 292, 310]):
        d.ellipse([x + cx, y + h - 52, x + cx + 12, y + h - 40], fill=(40, 40, 40))
        d.rectangle([x + cx + 1, y + h - 40, x + cx + 11, y + h - 34], fill=(30, 70, 130) if i % 2 else (150, 40, 40))

def art_hormuz(x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(200, 150, 110))  # dusk sky
    d.ellipse([x + w - 70, y + 8, x + w - 26, y + 52], fill=(240, 180, 70))
    d.rectangle([x, y + h - 52, x + w, y + h], fill=(25, 70, 110))  # sea
    d.rectangle([x, y + h - 52, x + w, y + h - 46], fill=(120, 180, 210))
    d.polygon([(x, y + 40), (x + 46, y + 70), (x, y + h - 52)], fill=(110, 85, 60))
    d.polygon([(x + w, y + 30), (x + w - 52, y + 66), (x + w, y + h - 52)], fill=(110, 85, 60))
    d.rectangle([x + 70, y + 62, x + 250, y + 92], fill=(40, 40, 40))
    d.rectangle([x + 200, y + 40, x + 232, y + 62], fill=(200, 200, 200))
    d.rectangle([x + 70, y + 88, x + 250, y + 94], fill=(178, 34, 34))
    d.polygon([(x + 96, y + 62), (x + 110, y + 30), (x + 124, y + 62)], fill=(240, 140, 30))
    d.polygon([(x + 108, y + 62), (x + 118, y + 42), (x + 128, y + 62)], fill=(240, 200, 60))
    for cx, cy, r in [(120, 18, 12), (136, 8, 10), (152, 16, 9)]:
        d.ellipse([x + cx - r, y + cy - r, x + cx + r, y + cy + r], fill=(90, 90, 90))
    d.ellipse([x + 268, y + h - 34, x + 292, y + h - 10], fill=(20, 20, 20))
    for dx in (-8, 0, 8):
        d.line([x + 280 + dx, y + h - 34, x + 280 + dx, y + h - 10], fill=(20, 20, 20), width=2)
    for wy in (y + h - 24, y + h - 12):
        d.arc([x + 10, wy - 6, x + 120, wy + 6], 0, 180, fill=(200, 220, 240), width=2)
        d.arc([x + 150, wy - 6, x + 260, wy + 6], 0, 180, fill=(200, 220, 240), width=2)

def art_taiwan(x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(20, 60, 110))  # night blue
    for sx, sy in [(30, 18), (90, 34), (180, 14), (250, 30), (300, 16)]:
        d.ellipse([x + sx, y + sy, x + sx + 3, y + sy + 3], fill=(255, 255, 255))
    bx = x + 22
    for i in range(5):
        ww = 54 - i * 7
        d.rectangle([bx + (54 - ww) // 2, y + 58 + i * 14, bx + (54 - ww) // 2 + ww, y + 72 + i * 14], fill=(10, 30, 60), outline=(240, 200, 60))
    d.rectangle([bx + 20, y + 44, bx + 34, y + 58], fill=(10, 30, 60))
    d.rectangle([x + 108, y + 26, x + w - 16, y + 92], fill=(245, 240, 225), outline=GOLD, width=2)
    text(x + 118, y + 32, "KMT 11  ·  DPP 10  ·  IND 1", f(FB, 11), fill=INK)
    text(x + 118, y + 52, "YES 7,434,677", f(FB, 15), fill=RED)
    text(x + 118, y + 72, "NO  4,557,768   ·   62.0% YES", f(FB, 10), fill=INK)
    d.rectangle([x + 150, y + 104, x + 250, y + h - 4], fill=(176, 132, 30))
    d.rectangle([x + 150, y + 104, x + 250, y + 114], fill=(120, 80, 20))
    d.rectangle([x + 182, y + 90, x + 218, y + 114], fill=(255, 255, 255), outline=(60, 60, 60))
    d.line([x + 188, y + 104, x + 196, y + 110, x + 212, y + 94], fill=(20, 120, 60), width=3)
    d.ellipse([x + 268, y + 96, x + 296, y + 120], fill=(240, 200, 60))

ART = {"spain": art_spain, "hormuz": art_hormuz, "taiwan": art_taiwan}

for i, L in enumerate(LEADS):
    x0 = 10 + i * 338
    w0 = 328
    d.rectangle([x0, 108, x0 + w0, 448], outline=LINE, fill=PANEL)
    text(x0 + 10, 113, L["tag"], f(FB, 10), fill=RED)
    hl = wrap(L["head"], f(FB, 17), w0 - 20)
    for j, ln in enumerate(hl[:3]):
        text(x0 + 10, 128 + j * 19, ln, f(FB, 17))
    ART[L["art"]](x0 + 10, 188, w0 - 20, 124)
    d.rectangle([x0 + 10, 318, x0 + w0 - 10, 342], fill=RED)
    text(x0 + w0 // 2, 324, L["banner"], f(FB, 16), fill=(255, 255, 255), anchor="ma")
    bl = wrap(L["body"], f(FR, 12), w0 - 20)
    for j, ln in enumerate(bl[:3]):
        text(x0 + 10, 347 + j * 14, ln, f(FR, 12))
    wl = wrap(L["why"], f(FB, 11), w0 - 20)
    for j, ln in enumerate(wl[:2]):
        text(x0 + 10, 392 + j * 13, ln, f(FB, 11), fill=TEAL)
    text(x0 + 10, 424, L["src"], f(FR, 10), fill=MUT)

# ---------- UTC strip ----------
d.rectangle([0, 450, W, 496], fill=(16, 24, 40))
text(12, 456, "SUNDAY IN UTC", f(FB, 13), fill=(232, 196, 90))
utc = [
    ("00:14", "Taiwan final count ends"),
    ("08:00", "Spain's polls open"),
    ("11:00", "Swiss polls close"),
    ("13:00", "OPEC+ meets online"),
    ("14:00", "Davis Cup final begins"),
    ("15:47", "Cygnus lifts off"),
    ("16:00", "Qatar GP lights out"),
]
for i, (t, lab) in enumerate(utc):
    x0 = 150 + i * 124
    text(x0, 456, t, f(FB, 15), fill=(255, 255, 255))
    text(x0, 476, trunc2(lab, f(FR, 10), 118), f(FR, 10), fill=(200, 205, 215))

# ---------- mids ----------
text(12, 500, "THE DAY'S OTHER BIG STORIES", f(FB, 12), fill=INK)
MIDS = [
    ("12 YEARS ENDED", "Coalition wins Victoria; Wilson, 36, to be premier", "Liberal–National win ends 12 years of Labor; 50 seats (45 needed). MELBOURNE · C"),
    ("24 HOURS", "Netanyahu offers Eisenkot the first turn as PM", "Eisenkot: prove it is serious in 24 hours; they meet Sun in Herzliya. JERUSALEM · R"),
    ("10 DEAD · 110 HURT", "School blast toll stands at 10 dead, 110 hurt", "Mining-explosives depot blast beside a school in Asadabad, Sat. ASADABAD · C"),
    ("21 KILLED", "Strikes kill 21 at a Myanmar wedding", "21 dead incl. 5 children; 59 dead in four strikes over three days. MOE BYE · R"),
    ("1,246 CLAIMED", "Russia claims 1,246 drones downed", "162 launched overnight, 141 downed; daytime strike hits Kyiv. KYIV · CL/O"),
    ("M5.0", "M5.0 quake rattles Los Angeles", "Off Manhattan Beach, 40+ aftershocks; ~15.8m people felt it. LOS ANGELES · C"),
    ("MSF TOLL 17", "Funerals held for two MSF watchmen killed in Gaza", "Israeli strike late Fri near an MSF clinic; funerals Sat. GAZA CITY · R"),
    ("MISSILE DOWNED", "Saudi defences stop Houthi missile over Riyadh", "Cruise missile intercepted early Sat; Sanaa strike wounds 15. RIYADH · O"),
    ("M6.7", "M6.7 quake strikes Kamchatka", "62 km NNW of Yelizovo, 188 km deep; no damage or tsunami. KAMCHATKA · C"),
    ("4 QUESTIONS", "Swiss vote on pensions, fireworks and taxes", "VAT rise, fireworks curbs, arms exports, couples' tax; polls close 12:00 CET. BERN · O"),
]
for i, (chip, head, sub) in enumerate(MIDS):
    col, row = i % 2, i // 2
    x0 = 10 + col * 507
    y0 = 516 + row * 32
    d.rectangle([x0, y0, x0 + 497, y0 + 29], outline=LINE, fill=PANEL)
    cw = d.textlength(chip, font=f(FB, 9)) + 12
    d.rectangle([x0 + 4, y0 + 4, x0 + 4 + cw, y0 + 16], fill=RED)
    text(x0 + 10, y0 + 5, chip, f(FB, 9), fill=(255, 255, 255))
    text(x0 + 12 + cw, y0 + 2, trunc2(head, f(FB, 11), 497 - 20 - cw), f(FB, 11))
    text(x0 + 10, y0 + 17, trunc2(sub, f(FR, 10), 477), f(FR, 10), fill=MUT)

# ---------- map ----------
text(12, 679, "WHERE IT HAPPENED", f(FB, 12), fill=INK)
text(1012, 679, "EUROPE 9 · MIDDLE EAST 6 · EAST ASIA 5 · S. & SE ASIA 2 · OCEANIA 2 · N. AMERICA 3 · S. AMERICA 2 · AFRICA 5 · WORLD & SPACE 1", f(FB, 9), fill=MUT, anchor="ra")
mx0, my0, mw, mh = 10, 695, 1004, 54
d.rectangle([mx0, my0, mx0 + mw, my0 + mh], fill=(190, 215, 235), outline=LINE)
def ll(lon, lat):
    return (mx0 + (lon + 180) / 360 * mw, my0 + (85 - lat) / 145 * mh)
def land(poly, fill=(210, 205, 185)):
    d.polygon([ll(a, b) for a, b in poly], fill=fill, outline=(150, 145, 130))
land([(-170, 70), (-140, 70), (-120, 72), (-95, 80), (-75, 72), (-60, 62), (-55, 48), (-70, 42), (-80, 32), (-95, 28), (-110, 22), (-125, 40), (-150, 60), (-170, 65)])
land([(-80, 10), (-60, 8), (-50, -5), (-40, -20), (-55, -35), (-70, -40), (-75, -20), (-80, -5)])
land([(-10, 36), (0, 44), (-5, 50), (5, 58), (15, 60), (25, 70), (40, 68), (30, 55), (20, 45), (10, 38), (0, 36)])
land([(35, 75), (60, 72), (90, 75), (120, 72), (150, 70), (170, 66), (160, 60), (140, 42), (120, 30), (105, 10), (95, 8), (80, 8), (70, 22), (55, 25), (42, 12), (35, 30), (30, 60), (35, 70)])
land([(-10, 35), (10, 37), (30, 32), (35, 28), (40, 12), (48, 10), (40, -5), (35, -20), (25, -30), (15, -35), (12, -18), (15, -5), (8, 4), (-8, 5), (-15, 12), (-17, 15)])
land([(113, -22), (130, -12), (142, -11), (150, -22), (153, -32), (140, -38), (130, -32), (115, -32), (113, -25)])
REG_COL = {"EU": (30, 70, 130), "ME": (178, 34, 34), "EA": (14, 110, 110), "AS": (150, 90, 10), "OC": (90, 40, 120), "NA": (20, 110, 60), "SA": (200, 120, 20), "AF": (120, 60, 20), "WS": (60, 60, 60)}
PINS = [
    (-3.7, 40.4, "EU", 1), (56.5, 26.5, "ME", 2), (121.6, 25.0, "EA", 3),
    (145.0, -37.8, "OC", 4), (35.2, 31.8, "ME", 5), (71.2, 34.8, "AS", 6),
    (96.5, 19.0, "AS", 7), (30.5, 50.4, "EU", 8), (-118.4, 33.9, "NA", 9),
    (34.5, 31.5, "ME", 10), (46.7, 24.6, "ME", 11), (158.7, 53.0, "EA", 12),
    (7.4, 46.9, "EU", 13),
]
for lon, lat, reg, n in PINS:
    px, py = ll(lon, lat)
    d.ellipse([px - 7, py - 7, px + 7, py + 7], fill=REG_COL[reg], outline=(255, 255, 255))
    text(px, py - 6, str(n), f(FB, 8), fill=(255, 255, 255), anchor="mm")
DOTS = [(-79.4, 43.7), (16.4, 48.2), (51.5, 25.3), (-80.6, 28.4), (19.8, 41.3),
        (44.8, 41.7), (-80.6, -5.2), (31.5, 51.0), (6.1, 46.2), (32.5, 15.6),
        (6.5, 5.5), (36.8, -1.3), (29.4, -3.4), (31.6, 4.9), (-78.5, -0.2),
        (2.3, 48.9), (-84.1, 9.9), (-87.5, 14.8)]
for lon, lat in DOTS:
    px, py = ll(lon, lat)
    d.ellipse([px - 2, py - 2, px + 2, py + 2], fill=(40, 40, 40))

# ---------- briefs (13px type = 10pt) ----------
text(12, 753, "IN BRIEF — VERIFICATION:  C CONFIRMED · O OFFICIAL · R REPORTED · CL CLAIM", f(FB, 12), fill=INK)
BRIEFS = [
    ("R", "Spain face Italy in today's Davis Cup final — BOLOGNA · 15:00 CET"),
    ("R", "OPEC+ meets today on 2027 supply — VIENNA · 13:00 GMT"),
    ("C", "Qatar GP today: Russell on pole — LUSAIL · 1:21.695; 19:00 local"),
    ("O", "Cygnus launches to the ISS today — CAPE CANAVERAL · 10:47 EST"),
    ("R", "Tear gas at Tirana protest demanding Rama quit — TIRANA · 30 hurt"),
    ("R", "Tens of thousands march for the EU in Tbilisi — TBILISI · 730th day"),
    ("R", "One Nation passes Labor into second in Victoria — MELBOURNE · ~20%"),
    ("C", "Yunlin decided by 173 votes; Hualien by 357 — TAIWAN · final count"),
    ("O", "China: reunification “cannot be stopped” — BEIJING · Sunday reply"),
    ("R", "El Niño floods swamp Peru and Ecuador — PIURA · 143mm; 400 rescued"),
    ("C", "Nizhyn rescue ends — seven dead — NIZHYN · 7 killed, 7 wounded"),
    ("C", "Gukesh–Sindarov Game 4 drawn; match 2–2 — GENEVA · Game 5 Sun"),
    ("O", "383,000 flee fighting in Sudan's Kordofan — KHARTOUM · UN warning"),
    ("R", "Delta rally killing: police arrest four — NIGERIA · Punch, 29 Nov"),
    ("R", "Uhuru quits Jubilee leadership; defections follow — KENYA · 29 Nov"),
    ("R", "Burundi's Rwasa barred from 2027 polls — BUJUMBURA · 28 Nov"),
    ("O", "South Sudan extends voter registration to 5 Dec — JUBA · NEC"),
    ("O", "Ecuador votes today despite the floods — QUITO · 5 provinces"),
    ("C", "Taiwan councils: KMT 341, DPP 309 of 917 — TAIPEI · CEC count"),
    ("R", "Far-right vigilantes inflamed France's unrest — PARIS · 10 towns"),
    ("R", "Costa Rica bars UN rapporteur Albanese — SAN JOSÉ · flies to Mexico"),
    ("C", "Bus plunges into ravine in Honduras; nine killed — COMAYAGUA"),
]
for i, (ltr, s) in enumerate(BRIEFS):
    col, row = i % 2, i // 2
    x0 = 10 + col * 507
    y0 = 769 + row * 15
    d.rectangle([x0, y0, x0 + 13, y0 + 13], fill=BLUE if ltr in ("C", "O") else RED)
    text(x0 + 6, y0 + 1, ltr, f(FB, 10), fill=(255, 255, 255), anchor="ma")
    text(x0 + 18, y0, trunc2(s, f(FR, 13), 479), f(FR, 13))

# ---------- DATE CHECK ----------
d.rectangle([10, 937, 1014, 1001], outline=LINE, fill=(255, 252, 240))
text(18, 940, "DATE CHECK — LEFT OUT ON PURPOSE", f(FB, 11), fill=RED)
dc = [
    "28 Nov, not pictured: Macy's parade (first-ever postponement) · UK net migration 77,000, lowest since 1997 (ONS, 26 Nov) · NZ coalition one seat short, 65 seats (27 Nov)",
    "Earlier: Kyiv “113 drones” (25–26 Nov) · Zelenskyy warning (26 Nov) · Hormuz blasts (26 Nov) · DRC Ebola (26 Nov) · Kuwait debris kills 2 (26 Nov) · ICJ Myanmar verdict (19 Nov) · Nvidia (24 Nov)",
    "Not yet: Spain's result (polls close 20:00 CET) · Davis Cup final (15:00 CET) · Qatar GP (19:00 local) · OPEC+ decision (after 13:00 GMT) · Swiss results (afternoon) · Cygnus launch (10:47 EST)",
]
for j, ln in enumerate(dc):
    text(18, 954 + j * 13, trunc2(ln, f(FR, 10), 988), f(FR, 10))

# ---------- footer ----------
text(512, 1007, "Every story here happened, or was first reported, on Sun 29 Nov 2026 (in some time zone) · Full sources: SOURCES.md", f(FR, 10), fill=MUT, anchor="ma")

img.save(OUT, format="PNG", optimize=True)
print(f"wrote {OUT} {OUT.stat().st_size} bytes")
