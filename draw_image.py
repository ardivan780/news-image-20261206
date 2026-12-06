"""The Sunday Globe — rev2: one page summing up Sunday 6 December 2026.

Draws news.png (1024x1024) from the platform's official 6 December edition
plus four extra stories verified as 6 December items. Every story on the page
happened, or was first reported, on 6 December 2026; stories from other days
are named only inside the red DATE CHECK frame, as left-out items.
Build-time script only: the graded entrypoint (main.py) just copies news.png.
"""
import os
from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
M = 14                      # side margin
CW = W - 2 * M              # content width = 996
PAPER = (251, 250, 245)
INK = (18, 18, 18)
GREY = (90, 90, 88)
LIGHT = (232, 230, 222)
RED = (184, 16, 46)
RED_DK = (140, 10, 34)
BLUE_BG = (220, 233, 242)
LAND = (232, 224, 200)
BANNER = (184, 16, 46)

FDIR = "/usr/share/fonts/truetype/dejavu"


def font(name, size):
    try:
        return ImageFont.truetype(os.path.join(FDIR, name), size)
    except OSError:
        return ImageFont.load_default()


def F(size):
    return font("DejaVuSerif-Bold.ttf", size)


def Fs(size):
    return font("DejaVuSerif.ttf", size)


def S(size):
    return font("DejaVuSans.ttf", size)


def Sb(size):
    return font("DejaVuSans-Bold.ttf", size)


def wrap(draw, text, fnt, maxw):
    """Greedy word wrap by pixel width; returns list of lines."""
    words = text.split()
    lines, cur = [], ""
    for w in words:
        trial = (cur + " " + w).strip()
        if draw.textlength(trial, font=fnt) <= maxw or not cur:
            cur = trial
        else:
            lines.append(cur)
            cur = w
    if cur:
        lines.append(cur)
    return lines


def text_block(draw, x, y, text, fnt, maxw, fill=INK, leading=None, max_lines=None):
    """Draw wrapped text; returns y just below the last line."""
    if leading is None:
        leading = int(fnt.size * 1.22)
    lines = wrap(draw, text, fnt, maxw)
    if max_lines:
        lines = lines[:max_lines]
    for ln in lines:
        draw.text((x, y), ln, font=fnt, fill=fill)
        y += leading
    return y


def one_line(draw, text, fnt, maxw):
    """Shorten with an ellipsis until it fits on one line."""
    t = text
    while draw.textlength(t, font=fnt) > maxw and len(t) > 4:
        t = t[:-4] + "…"
    return t


# ---------------------------------------------------------------- data
# 13 pictured stories. headline/summary/why are written fresh from the
# edition facts; numbers, names and dates are the edition's own.
CARDS = [
    dict(n=1, banner="22 INJURED", scene="quake",
         head="M5.7 quake shakes central Japan at 01:04",
         summ="A 5.7-magnitude quake struck at 1:04 a.m., injuring 22 and halting trains in Aichi and Shizuoka.",
         why="Alerts faced a first big winter test.",
         conf="OFFICIAL", src="JMA", lat=36.20, lon=138.25),
    dict(n=2, banner="1 MISSILE DOWNED", scene="missile",
         head="Coalition downs missile bound for Riyadh",
         summ="A Saudi-led coalition intercepted a missile aimed at Riyadh, the latest exchange in a region on edge.",
         why="A capital intercept raises Gulf stakes.",
         conf="REPORTED", src="AP", lat=24.71, lon=46.68),
    dict(n=3, banner="NEW PRESS CHIEF", scene="podium",
         head="Trump picks Waltz as White House press secretary",
         summ="President Trump named UN Ambassador Mike Waltz as his next press secretary, starting 1 January 2027.",
         why="White House voice changes in January.",
         conf="REPORTED", src="Guardian / AP", lat=38.91, lon=-77.04),
    dict(n=4, banner="LARGEST DRILL", scene="jets",
         head="China stages largest air force exercise",
         summ="Beijing's air force put on its biggest show of strength.",
         conf="REPORTED", src="Sunday Guardian", lat=35.86, lon=104.20),
    dict(n=5, banner="13 KILLED", scene="desert",
         head="Armed group kills 13 soldiers in Niger",
         summ="An attack in western Niger killed 13 soldiers, injured 20.",
         conf="REPORTED", src="NY Editorial", lat=17.61, lon=8.08),
    dict(n=6, banner="TENTS FLOODED", scene="flood",
         head="Gaza flooding raises health risks in camps",
         summ="Rain flooded tent camps sheltering 1.4m displaced people.",
         conf="REPORTED", src="AP", lat=31.50, lon=34.47),
    dict(n=7, banner="61ST CONFERENCE", scene="hall",
         head="Modi meets police chiefs in Tirupati",
         summ="Modi attended the 61st police chiefs' conference in Tirupati.",
         conf="REPORTED", src="Daily Jagran", lat=13.63, lon=79.42),
    dict(n=8, banner="17 FOR INDIA", scene="henna",
         head="Henna wins UNESCO heritage listing",
         summ="Henna joined UNESCO's heritage list; India's total is now 17.",
         conf="CONFIRMED", src="UNESCO", lat=20.59, lon=78.96),
    dict(n=9, banner="19 LIGHT WORKS", scene="lights",
         head="Stockholm glows for Nobel's 125th year",
         summ="Nineteen light works lit city landmarks before the Nobels.",
         conf="CONFIRMED", src="Euronews", lat=59.33, lon=18.07),
    dict(n=10, banner="$194BN PIPELINE", scene="pipes",
         head="Indonesia pitches $194bn pipeline",
         summ="Indonesia pitched a $194bn pipeline at a Bali forum.",
         conf="REPORTED", src="Daily Jagran", lat=-8.41, lon=115.19),
    dict(n=11, banner="$576M SOLAR", scene="solar",
         head="Kenya solar imports hit $576m",
         summ="Kenya imported $576m of Chinese solar cells in ten months.",
         conf="REPORTED", src="NY Editorial", lat=-0.02, lon=37.91),
    dict(n=12, banner="GAME 8: DRAW", scene="chess",
         head="Gukesh draws eighth game of title match",
         summ="Gukesh drew game eight of the title match vs Sindarov.",
         conf="REPORTED", src="Daily Jagran", lat=41.38, lon=64.59),
    dict(n=13, banner="$150M LOAN", scene="bank",
         head="ADB lends PNG $150m for reforms",
         summ="ADB approved a $150m loan for public-sector reforms.",
         conf="REPORTED", src="ADB", lat=-6.31, lon=143.96),
]

# 20 more stories, numbered 14-33. First 16 are the edition's briefs;
# last 4 are extra stories verified as 6 December items (St Nicholas Day
# falls on 6 Dec; INEC warning and cash report published 6 Dec; SK hynix
# unit's plant pull-out dated 6 Dec in the weekly recap).
BRIEFS = [
    (14, "LONDON", "Corgis in Christmas jumpers stroll for the late Queen"),
    (15, "BRITAIN", "Government picks Quantinuum to advance quantum computing"),
    (16, "SPAIN", "Row grows over where the 2030 World Cup final is staged"),
    (17, "UKRAINE", "Zelenskyy warns Black Sea food exports are at risk"),
    (18, "UKRAINE", "Strikes reported as Russia criticises Britain and France"),
    (19, "WEST BANK", "UN chief Guterres condemns attacks on church and Yemen"),
    (20, "YEMEN", "Water crisis deepens for civilians, UN agencies warn"),
    (21, "MADAGASCAR", "Arrest warrants issued for ex-president Rajoelina"),
    (22, "CHINA", "Joint 'Karakoram' air exercise with Pakistan showcased"),
    (23, "INDIA", "KL Rahul named ODI vice-captain for Sri Lanka series"),
    (24, "INDIA", "Angola: seven MoUs signed after joint commission meeting"),
    (25, "PAKISTAN", "UN envoy urges fairer veto power in global institutions"),
    (26, "CALIFORNIA", "Trump defends foreign policy in raucous speech"),
    (27, "TEXAS", "Four deputies wounded, suspect dead after standoff"),
    (28, "UNITED STATES", "Flu surges on holiday gatherings, doctors warn"),
    (29, "BRAZIL", "Lula 'very happy' at Trump, Netanyahu electoral defeats"),
    (30, "CZECHIA", "St Nicholas Day marked across the country"),
    (31, "NIGERIA", "INEC warns parties over untrained election agents"),
    (32, "SOUTH KOREA", "SK hynix unit reportedly drops $45bn New York plant"),
    (33, "NIGERIA", "Cash outside banks rises to NGN 5.12 trillion"),
]

REGIONS = [("EAST ASIA", 4), ("SOUTH ASIA", 6), ("SE ASIA", 1),
           ("MIDDLE EAST", 4), ("WEST AFRICA", 3), ("EAST AFRICA", 2),
           ("EUROPE", 5), ("E. EUROPE", 2), ("N. AMERICA", 4),
           ("LATIN AMERICA", 1), ("OCEANIA", 1)]

NUMBERS = [("22", "INJURED · JAPAN #1"),
           ("1", "DOWNED · RIYADH #2"),
           ("13", "KILLED · NIGER #5"),
           ("$194BN", "PIPELINE · BALI #10"),
           ("$576M", "SOLAR · KENYA #11"),
           ("$150M", "LOAN · PNG #13")]

UTC_LINE = ("01:04 JST — M5.7 QUAKE, JAPAN · 04:31 PKT — PAKISTAN UN CALL · "
            "RIYADH INTERCEPT · CHINA AIR DRILL · "
            "NIGER: 13 KILLED · WALTZ NAMED PRESS CHIEF")

DATE_CHECK = ("F-16 down over Hormuz (4 Dec) · Fujian tunnel fire, 26 killed (4 Dec) · "
              "Gambia vote (5 Dec) · Taiwan elections (5 Dec) · Japan same-sex marriage ruling (5 Dec) · "
              "WEF names Lagarde (4 Dec) · Fiji M6.4 quake (4 Dec) · Nepal flood toll (3 Dec) · "
              "Fort Hood execution (5 Dec) · Reko Diq siege (5 Dec) · MI6 600,000 claim (5 Dec) · "
              "Epstein bill 419-4 (1 Dec) · Hormuz tankers claim (1–4 Dec, unverified).  "
              "NOT YET: Nobel ceremony (10 Dec) · Modi in Canada (11–12 Dec) · India CEC pleas (8 Dec).")

HOW_SURE = ("HOW SURE — OFFICIAL: on the official record · CONFIRMED: two or more independent reports · "
            "REPORTED: one wire or outlet · CLAIM: one side's account, unverified.")

SOURCES = ("Sources: AP, JMA, UNESCO, ADB, Dawn, Daily Jagran, Sunday Guardian, Manila Times, "
           "Africanews, NY Editorial, UN News, Punch, Argus, CGTN Europe. Original drawings.")


# ---------------------------------------------------------------- scenes
# Small procedural scene drawings, one per pictured story. Each draws
# inside box (x, y, w, h) with flat colours and simple shapes.

def _sky(d, x, y, w, h, top, bottom):
    for i in range(h):
        t = i / max(1, h - 1)
        c = tuple(int(top[k] + (bottom[k] - top[k]) * t) for k in range(3))
        d.line([(x, y + i), (x + w, y + i)], fill=c)


def _building(d, x, y, w, h, col):
    d.rectangle([x, y, x + w, y + h], fill=col, outline=(40, 40, 40))
    for wy in range(y + 8, y + h - 6, 12):
        for wx in range(x + 5, x + w - 5, 11):
            d.rectangle([wx, wy, wx + 5, wy + 7], fill=(255, 220, 120))


def scene_quake(d, x, y, w, h):
    _sky(d, x, y, w, h, (70, 90, 120), (150, 160, 175))
    d.polygon([(x, y + h), (x + w * 0.45, y + h * 0.45), (x + w * 0.55, y + h),
               (x + w, y + h)], fill=(60, 55, 50))
    _building(d, x + 8, y + h - 62, 34, 62, (120, 110, 100))
    _building(d, x + 48, y + h - 78, 30, 78, (100, 95, 88))
    d.line([(x + 78, y + h - 78), (x + 96, y + h - 40), (x + 88, y + h - 18),
            (x + 104, y + h)], fill=(30, 30, 30), width=3)
    d.ellipse([x + w - 46, y + 10, x + w - 16, y + 40], fill=(235, 225, 200))


def scene_missile(d, x, y, w, h):
    _sky(d, x, y, w, h, (25, 40, 70), (90, 110, 150))
    for sx, sy in [(20, 12), (60, 22), (110, 8), (150, 26), (190, 14)]:
        d.ellipse([x + sx, y + sy, x + sx + 3, y + sy + 3], fill=(255, 255, 255))
    d.polygon([(x + 10, y + h), (x + 60, y + h), (x + 55, y + h - 26),
               (x + 15, y + h - 26)], fill=(70, 70, 72))
    d.rectangle([x + 28, y + h - 34, x + 42, y + h - 26], fill=(50, 50, 52))
    d.line([(x + 60, y + 18), (x + 130, y + 58)], fill=(255, 180, 60), width=4)
    d.line([(x + 130, y + 58), (x + 175, y + 46)], fill=(255, 120, 40), width=3)
    d.ellipse([x + 168, y + 38, x + 182, y + 52], fill=(255, 220, 120))
    d.ellipse([x + 96, y + 30, x + 108, y + 42], fill=(255, 255, 255))


def scene_podium(d, x, y, w, h):
    _sky(d, x, y, w, h, (60, 80, 110), (120, 140, 170))
    d.rectangle([x, y + h - 22, x + w, y + h], fill=(90, 40, 50))
    for i in range(6):
        d.rectangle([x + 14 + i * 30, y + 8, x + 26 + i * 30, y + 20],
                    fill=(255, 255, 255))
    d.polygon([(x + w // 2 - 34, y + h), (x + w // 2 - 22, y + h - 52),
               (x + w // 2 + 22, y + h - 52), (x + w // 2 + 34, y + h)],
              fill=(40, 40, 46))
    d.ellipse([x + w // 2 - 11, y + h - 72, x + w // 2 + 11, y + h - 50],
              fill=(232, 200, 170))
    d.rectangle([x + w // 2 - 14, y + h - 52, x + w // 2 + 14, y + h - 40],
                fill=(30, 30, 38))


def scene_jets(d, x, y, w, h):
    _sky(d, x, y, w, h, (120, 160, 200), (210, 225, 235))
    d.ellipse([x + w - 52, y + 8, x + w - 12, y + 48], fill=(255, 245, 210))
    for jx, jy, s in [(30, 26, 1.0), (80, 44, 0.8), (130, 20, 1.1), (60, 66, 0.7)]:
        d.polygon([(x + jx, y + jy), (x + jx + 26 * s, y + jy + 6 * s),
                   (x + jx + 4 * s, y + jy + 10 * s)], fill=(60, 70, 85))
        d.line([(x + jx - 18, y + jy + 4), (x + jx, y + jy + 4)],
               fill=(255, 255, 255), width=2)
    d.polygon([(x, y + h), (x + w, y + h), (x + w, y + h - 16), (x, y + h - 10)],
              fill=(110, 130, 90))


def scene_desert(d, x, y, w, h):
    _sky(d, x, y, w, h, (240, 200, 120), (245, 220, 170))
    d.ellipse([x + w - 54, y + 8, x + w - 14, y + 48], fill=(255, 220, 90))
    d.polygon([(x, y + h), (x + w * 0.35, y + h - 34), (x + w * 0.7, y + h),
               (x + w, y + h - 20), (x + w, y + h)], fill=(215, 170, 100))
    d.polygon([(x, y + h), (x + w * 0.5, y + h - 18), (x + w, y + h)],
              fill=(200, 150, 85))
    for tx in (30, 90, 150):
        d.line([(x + tx, y + h - 30), (x + tx, y + h - 52)], fill=(120, 80, 40),
               width=3)
        d.ellipse([x + tx - 10, y + h - 62, x + tx + 10, y + h - 44],
                  fill=(90, 130, 70))


def scene_flood(d, x, y, w, h):
    _sky(d, x, y, w, h, (110, 130, 150), (170, 185, 200))
    d.rectangle([x, y + h - 34, x + w, y + h], fill=(80, 120, 160))
    for i in range(5):
        d.line([(x + 8 + i * 40, y + h - 20), (x + 30 + i * 40, y + h - 20)],
               fill=(200, 225, 245), width=2)
    for tx in (26, 86, 146):
        d.polygon([(x + tx, y + h - 34), (x + tx + 22, y + h - 62),
                   (x + tx + 44, y + h - 34)], fill=(235, 225, 200),
                  outline=(120, 110, 90))
        d.line([(x + tx + 22, y + h - 62), (x + tx + 22, y + h - 72)],
               fill=(120, 110, 90), width=2)
    d.line([(x + 10, y + 16), (x + 60, y + 16), (x + 110, y + 22)],
           fill=(255, 255, 255), width=3)


def scene_hall(d, x, y, w, h):
    _sky(d, x, y, w, h, (150, 120, 90), (200, 175, 140))
    d.polygon([(x, y + h - 40), (x + w // 2, y + 8), (x + w, y + h - 40)],
              fill=(120, 90, 60))
    d.rectangle([x + w // 2 - 16, y + h - 40, x + w // 2 + 16, y + h],
                fill=(70, 50, 35))
    for r in range(3):
        for c in range(6):
            cx = x + 16 + c * 30
            cy = y + h - 34 + r * 12
            d.ellipse([cx, cy, cx + 9, cy + 9], fill=(60, 55, 50))
    d.ellipse([x + w - 34, y + 10, x + w - 12, y + 32], fill=(255, 230, 130))


def scene_henna(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(146, 60, 40))
    cx, cy = x + w // 2, y + h // 2
    rmax = min(w, h) // 2 - 2
    for f, col in [(1.0, (255, 200, 120)), (0.75, (255, 230, 180)),
                   (0.5, (146, 60, 40)), (0.28, (255, 210, 140))]:
        r = int(rmax * f)
        d.ellipse([cx - r, cy - r, cx + r, cy + r], outline=col, width=3)
    for a in range(0, 360, 45):
        import math
        ax = cx + (rmax + 6) * math.cos(math.radians(a))
        ay = cy + (rmax + 6) * math.sin(math.radians(a))
        d.ellipse([ax - 5, ay - 5, ax + 5, ay + 5], fill=(255, 220, 150))
    d.rectangle([x, y, x + w, y + 6], fill=(255, 200, 120))
    d.rectangle([x, y + h - 6, x + w, y + h], fill=(255, 200, 120))


def scene_lights(d, x, y, w, h):
    _sky(d, x, y, w, h, (20, 25, 60), (50, 70, 110))
    for bx in (10, 52, 94, 136, 172):
        bh = 26 + (bx % 3) * 10
        d.rectangle([x + bx, y + h - bh - 18, x + bx + 30, y + h - 18],
                    fill=(30, 35, 60), outline=(90, 100, 140))
        for wy in range(y + h - bh - 12, y + h - 22, 10):
            d.rectangle([x + bx + 5, wy, x + bx + 10, wy + 5],
                        fill=(255, 220, 120))
    d.rectangle([x, y + h - 18, x + w, y + h], fill=(25, 30, 55))
    for lx, col in [(40, (255, 80, 120)), (100, (80, 200, 255)),
                    (160, (255, 220, 90))]:
        d.polygon([(x + lx, y + h - 18), (x + lx - 14, y + 6),
                   (x + lx + 14, y + 6)], fill=col)


def scene_pipes(d, x, y, w, h):
    _sky(d, x, y, w, h, (130, 180, 210), (200, 220, 230))
    d.rectangle([x, y + h - 26, x + w, y + h], fill=(120, 140, 110))
    for px in (12, 66, 120, 174):
        d.rectangle([x + px, y + h - 62, x + px + 12, y + h - 26],
                    fill=(90, 100, 110))
        d.rectangle([x + px - 4, y + h - 68, x + px + 16, y + h - 62],
                    fill=(70, 80, 90))
    d.line([(x + 8, y + 34), (x + w - 8, y + 30)], fill=(60, 70, 80), width=6)
    d.line([(x + 8, y + 48), (x + w - 8, y + 44)], fill=(80, 90, 100), width=6)
    d.ellipse([x + w - 44, y + 6, x + w - 16, y + 34], fill=(255, 240, 180))


def scene_solar(d, x, y, w, h):
    _sky(d, x, y, w, h, (140, 190, 230), (215, 230, 240))
    d.ellipse([x + 14, y + 8, x + 46, y + 40], fill=(255, 215, 80))
    d.polygon([(x, y + h), (x + w, y + h), (x + w, y + h - 14), (x, y + h - 8)],
              fill=(110, 150, 90))
    for px in (16, 76, 136):
        d.polygon([(x + px, y + h - 34), (x + px + 44, y + h - 34),
                   (x + px + 50, y + h - 14), (x + px + 6, y + h - 14)],
                  fill=(30, 60, 110), outline=(200, 220, 240))
        d.line([(x + px + 8, y + h - 28), (x + px + 42, y + h - 28)],
               fill=(150, 190, 230), width=1)
        d.line([(x + px + 8, y + h - 20), (x + px + 46, y + h - 20)],
               fill=(150, 190, 230), width=1)


def scene_chess(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(120, 85, 55))
    s = min(w, h) - 8
    ox, oy = x + (w - s) // 2, y + (h - s) // 2
    cell = max(1, s // 8)
    for r in range(8):
        for c in range(8):
            col = (245, 240, 225) if (r + c) % 2 == 0 else (60, 45, 35)
            d.rectangle([ox + c * cell, oy + r * cell,
                         ox + (c + 1) * cell, oy + (r + 1) * cell], fill=col)
    pr = max(2, cell // 2 - 1)
    for cc, rr, col in [(2, 1, (20, 20, 20)), (5, 5, (245, 245, 245))]:
        cx, cy = ox + cc * cell + cell // 2, oy + rr * cell + cell // 2
        d.ellipse([cx - pr, cy - pr, cx + pr, cy + pr], fill=col,
                  outline=(20, 20, 20))


def scene_bank(d, x, y, w, h):
    _sky(d, x, y, w, h, (140, 175, 205), (205, 220, 230))
    d.polygon([(x + 10, y + 22), (x + w // 2, y + 4), (x + w - 10, y + 22)],
              fill=(90, 90, 95))
    d.rectangle([x + 16, y + 22, x + w - 16, y + 30], fill=(110, 110, 115))
    for cx in range(x + 24, x + w - 24, 26):
        d.rectangle([cx, y + 30, cx + 10, y + h - 16], fill=(150, 145, 135))
    d.rectangle([x + 16, y + h - 16, x + w - 16, y + h - 8],
                fill=(110, 110, 115))
    d.rectangle([x + w // 2 - 14, y + h - 34, x + w // 2 + 14, y + h - 16],
                fill=(70, 60, 50))
    d.ellipse([x + w - 40, y + 8, x + w - 16, y + 32], fill=(255, 240, 170))


SCENES = {"quake": scene_quake, "missile": scene_missile,
          "podium": scene_podium, "jets": scene_jets,
          "desert": scene_desert, "flood": scene_flood,
          "hall": scene_hall, "henna": scene_henna,
          "lights": scene_lights, "pipes": scene_pipes,
          "solar": scene_solar, "chess": scene_chess, "bank": scene_bank}

# Rough continent outlines in (lon, lat), for the locator map.
CONTINENTS = [
    [(-168, 66), (-140, 70), (-125, 71), (-110, 68), (-95, 69), (-85, 66),
     (-80, 73), (-70, 62), (-65, 60), (-55, 52), (-60, 46), (-70, 44),
     (-75, 35), (-80, 32), (-81, 26), (-90, 21), (-97, 26), (-105, 22),
     (-110, 24), (-115, 30), (-125, 40), (-125, 49), (-135, 58),
     (-150, 60), (-165, 60)],
    [(-80, 10), (-75, 11), (-62, 10), (-52, 5), (-50, 0), (-40, -5),
     (-35, -8), (-40, -20), (-48, -28), (-58, -38), (-65, -45), (-70, -54),
     (-73, -50), (-73, -37), (-70, -20), (-77, -12), (-80, -3), (-80, 5)],
    [(-17, 15), (-10, 30), (0, 36), (10, 37), (20, 32), (30, 31), (35, 28),
     (40, 15), (43, 12), (48, 11), (51, 10), (40, 0), (40, -10), (35, -20),
     (32, -29), (25, -34), (18, -35), (15, -27), (12, -18), (13, -10),
     (9, 4), (-8, 4), (-13, 8), (-17, 12)],
    [(-10, 36), (-9, 43), (-2, 48), (0, 50), (5, 53), (8, 57), (10, 59),
     (18, 56), (21, 55), (24, 58), (28, 60), (30, 62), (25, 65), (20, 70),
     (15, 70), (5, 60), (5, 58), (-5, 50), (-10, 44)],
    [(30, 62), (40, 68), (55, 69), (70, 72), (90, 75), (110, 76), (130, 72),
     (150, 70), (170, 66), (178, 65), (170, 60), (160, 55), (155, 50),
     (145, 45), (140, 40), (135, 35), (130, 32), (127, 35), (122, 38),
     (120, 32), (115, 25), (110, 20), (105, 10), (100, 8), (98, 15),
     (95, 16), (92, 20), (88, 22), (85, 20), (80, 15), (77, 8), (75, 12),
     (72, 20), (68, 24), (62, 25), (58, 26), (55, 28), (52, 29), (48, 30),
     (44, 29), (40, 31), (38, 36), (36, 36), (33, 38), (30, 40), (28, 42),
     (30, 45), (30, 50), (35, 55), (32, 60)],
    [(113, -22), (114, -30), (115, -35), (120, -34), (125, -32), (130, -32),
     (135, -35), (140, -38), (145, -38), (150, -37), (153, -32), (153, -27),
     (150, -22), (146, -19), (142, -11), (140, -15), (136, -15), (135, -12),
     (132, -12), (130, -13), (126, -14), (122, -17), (118, -20), (113, -22)],
    [(167, -45), (170, -42), (174, -38), (178, -37), (175, -40), (172, -43),
     (168, -46)],
]


# ---------------------------------------------------------------- layout

def rule(d, x, y, w, weight=2, fill=INK):
    d.line([(x, y), (x + w, y)], fill=fill, width=weight)


def section_head(d, x, y, label):
    d.text((x, y), label, font=Sb(12), fill=INK)
    return y + 16


def draw_banner(d, x, y, w, text, size=12):
    d.rectangle([x, y, x + w, y + 18], fill=BANNER)
    d.text((x + 7, y + 3), text, font=Sb(size), fill=(255, 255, 255))


def blit_scene(img, kind, x, y, w, h):
    """Draw a scene onto a throwaway layer, then paste it clipped to its
    box, so no scene element can spill into neighbouring sections."""
    layer = Image.new("RGB", (w, h), PAPER)
    ld = ImageDraw.Draw(layer)
    SCENES[kind](ld, 0, 0, w, h)
    img.paste(layer, (x, y))


def draw_big_panel(img, d, c, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], outline=INK, width=1)
    sh = 80
    blit_scene(img, c["scene"], x + 1, y + 1, w - 2, sh)
    d.rectangle([x + 1, y + 1, x + 17, y + 17], fill=RED)
    d.text((x + 6, y + 3), str(c["n"]), font=Sb(11), fill=(255, 255, 255))
    draw_banner(d, x + 1, y + sh - 17, w - 2, c["banner"], size=12)
    ty = y + sh + 6
    ty = text_block(d, x + 8, ty, c["head"], F(18), w - 16,
                    leading=21, max_lines=2)
    ty = text_block(d, x + 8, ty + 2, c["summ"], S(11), w - 16,
                    leading=13, max_lines=2)
    why = one_line(d, "WHY IT MATTERS: " + c["why"], Fs(10), w - 16)
    d.text((x + 8, y + h - 27), why, font=Fs(10), fill=GREY)
    d.text((x + 8, y + h - 13), c["conf"] + " · " + c["src"], font=Sb(9),
           fill=RED_DK)


def draw_medium_card(img, d, c, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], outline=INK, width=1)
    sh = 48
    blit_scene(img, c["scene"], x + 1, y + 1, w - 2, sh)
    d.rectangle([x + 1, y + 1, x + 15, y + 15], fill=RED)
    d.text((x + 5, y + 2), str(c["n"]), font=Sb(10), fill=(255, 255, 255))
    draw_banner(d, x + 1, y + sh - 14, w - 2, c["banner"], size=10)
    ty = y + sh + 4
    ty = text_block(d, x + 6, ty, c["head"], Sb(15), w - 12,
                    leading=17, max_lines=2)
    ty = text_block(d, x + 6, ty + 1, c["summ"], S(10), w - 12,
                    leading=12, max_lines=2)
    d.text((x + 6, y + h - 12), c["conf"] + " · " + c["src"], font=Sb(8),
           fill=RED_DK)


def draw_map(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=BLUE_BG, outline=INK, width=1)

    def proj(lon, lat):
        px = x + (lon + 180.0) / 360.0 * w
        py = y + (85.0 - lat) / 145.0 * h
        return px, py

    for poly in CONTINENTS:
        pts = [proj(lon, lat) for lon, lat in poly]
        d.polygon(pts, fill=LAND, outline=(150, 140, 120))
    # Nudge the two near-identical India pins apart so both numbers show.
    nudge = {8: (-14, -10)}
    for c in CARDS:
        px, py = proj(c["lon"], c["lat"])
        dx, dy = nudge.get(c["n"], (0, 0))
        px, py = px + dx, py + dy
        if (dx, dy) != (0, 0):
            ox, oy = proj(c["lon"], c["lat"])
            d.line([(ox, oy), (px, py)], fill=RED, width=1)
        d.ellipse([px - 8, py - 8, px + 8, py + 8], fill=RED,
                  outline=(255, 255, 255))
        t = str(c["n"])
        tw = d.textlength(t, font=Sb(9))
        d.text((px - tw / 2, py - 6), t, font=Sb(9), fill=(255, 255, 255))


def main():
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)
    d.rectangle([5, 5, W - 6, H - 6], outline=INK, width=2)

    # --- masthead
    d.text((M, 12), "THE SUNDAY GLOBE", font=F(44), fill=INK)
    d.text((W - M, 16), "SUNDAY 6 DECEMBER 2026", font=Sb(15), fill=INK,
           anchor="ra")
    d.text((W - M, 40), "33 STORIES · 11 REGIONS · 14 FIELDS", font=Sb(13),
           fill=RED_DK, anchor="ra")
    rule(d, M, 68, CW, 2)

    # --- kicker: the day's three biggest stories
    d.text((W // 2, 74),
           "JAPAN QUAKE INJURES 22  ·  MISSILE DOWNED OVER RIYADH  ·  "
           "CHINA STAGES ITS LARGEST AIR DRILL",
           font=Sb(14), fill=INK, anchor="ma")
    rule(d, M, 96, CW, 1)

    # --- regions strip
    ry = 101
    d.text((M, ry), "REGIONS", font=Sb(11), fill=RED_DK)
    rx = M + 62
    for name, cnt in REGIONS:
        part = "%s %d" % (name, cnt)
        d.text((rx, ry), part, font=S(11), fill=INK)
        rx += d.textlength(part, font=S(11)) + 12
    rule(d, M, 120, CW, 1)

    # --- the day in numbers
    ny = 126
    d.text((M, ny), "THE DAY IN NUMBERS", font=Sb(11), fill=RED_DK)
    colw = CW // 6
    for i, (num, lab) in enumerate(NUMBERS):
        cx = M + i * colw
        d.text((cx, ny + 15), num, font=Sb(21), fill=INK)
        d.text((cx, ny + 38), lab, font=S(9), fill=INK)
    rule(d, M, 176, CW, 1)

    # --- the day in UTC
    uy = 180
    d.text((M, uy), "THE DAY IN UTC", font=Sb(11), fill=RED_DK)
    d.text((M + 108, uy), one_line(d, UTC_LINE, S(11), CW - 108),
           font=S(11), fill=INK)
    rule(d, M, 200, CW, 1)

    # --- 3 big panels
    pw = 326
    for i, c in enumerate(CARDS[:3]):
        draw_big_panel(img, d, c, M + i * (pw + 9), 204, pw, 182)

    # --- 10 medium cards, 2 rows of 5
    mw, mg = 193, 8
    for i, c in enumerate(CARDS[3:]):
        row, col = divmod(i, 5)
        cx = M + col * (mw + mg)
        cy = 392 + row * 138
        draw_medium_card(img, d, c, cx, cy, mw, 132)

    # --- locator map
    my = 672
    section_head(d, M, my, "WHERE IT HAPPENED")
    draw_map(d, M, my + 18, CW, 72)

    # --- also on Sunday: 20 briefs, 2 columns
    by = 770
    section_head(d, M, by, "ALSO ON SUNDAY — 20 MORE STORIES")
    colw = (CW - 24) // 2
    for i, (n, place, head) in enumerate(BRIEFS):
        col, row = divmod(i, 10)
        bx = M + col * (colw + 24)
        byy = by + 20 + row * 13
        d.text((bx, byy), "%d · %s — %s" % (n, place, head), font=S(11),
               fill=INK)

    # --- date check (red frame): stories from other days, kept out
    dy = 924
    d.rectangle([M, dy, M + CW, dy + 54], outline=RED, width=2)
    d.text((M + 8, dy + 5),
           "DATE CHECK — LEFT OUT BECAUSE THEY HAPPENED ON ANOTHER DAY",
           font=Sb(11), fill=RED_DK)
    text_block(d, M + 8, dy + 21, DATE_CHECK, S(10), CW - 16, leading=11,
               max_lines=3)

    # --- how sure + sources
    fy = 986
    d.text((M, fy), HOW_SURE, font=S(10), fill=INK)
    d.text((M, fy + 15), SOURCES, font=S(10), fill=GREY)

    out = os.path.join(os.path.dirname(os.path.abspath(__file__)), "news.png")
    img.save(out, "PNG")
    print("saved", out, os.path.getsize(out), "bytes")


if __name__ == "__main__":
    main()
