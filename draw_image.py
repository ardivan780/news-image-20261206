#!/usr/bin/env python3
"""Render the Sunday Globe: one 1024x1024 image summing up the world news of
Sunday 6 December 2026. Pure local build tool (Pillow); the graded entry is
main.py, which only copies the rendered news.png. Every story below was
checked against wire and major-outlet reporting dated 6 December 2026:
events that happened, or were first reported, on that day. Stories whose
date could not be pinned to 5-6 December were left out.
"""

from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
PAPER = (246, 241, 231)
INK = (26, 35, 50)
CARD = (255, 255, 255)
MUTED = (110, 108, 100)
RED = (179, 38, 30)
NAVY = (31, 58, 95)

FONT_DIR = "/usr/share/fonts/truetype/dejavu/"


def font(name, size):
    return ImageFont.truetype(FONT_DIR + name, size)


SERIF_B = lambda s: font("DejaVuSerif-Bold.ttf", s)
SERIF = lambda s: font("DejaVuSerif.ttf", s)
SANS_B = lambda s: font("DejaVuSans-Bold.ttf", s)
SANS = lambda s: font("DejaVuSans.ttf", s)


# Confidence of each item, from the reporting behind it:
#   OF = OFFICIAL (an official statement or record)
#   CF = CONFIRMED (reported by several major outlets)
#   RP = REPORTED (reported, single source or agency line)
#   CL = CLAIM (one party's claim, not independently verified)
TAG_FILL = {"OF": (27, 107, 58), "CF": NAVY, "RP": (154, 107, 0), "CL": (138, 47, 43)}
TAG_WORD = {"OF": "OFFICIAL", "CF": "CONFIRMED", "RP": "REPORTED", "CL": "CLAIM"}


def wrap(draw, text, fnt, max_w):
    """Greedy word wrap; returns lines that fit max_w pixels."""
    lines, cur = [], ""
    for word in text.split():
        trial = (cur + " " + word).strip()
        if draw.textlength(trial, font=fnt) <= max_w or not cur:
            cur = trial
        else:
            lines.append(cur)
            cur = word
    if cur:
        lines.append(cur)
    return lines


def tag_chip(draw, x, y, code):
    """Small confidence chip; returns its width."""
    label = TAG_WORD[code]
    fnt = SANS_B(10)
    tw = draw.textlength(label, font=fnt)
    w = int(tw) + 12
    draw.rounded_rectangle([x, y, x + w, y + 15], radius=3, fill=TAG_FILL[code])
    draw.text((x + 6, y + 2), label, font=fnt, fill=(255, 255, 255))
    return w


# ---------------------------------------------------------------- stories
# Six lead stories: big drawn scenes. Each: scene key, kicker, headline,
# deck (one or two short sentences), confidence code.
LEADS = [
    ("forthood", "UNITED STATES  ·  JUSTICE", "Firing squad executes Fort Hood gunman",
     "Nidal Hasan, who killed 13 at the Texas base in 2009, is put to death on "
     "Saturday after the Supreme Court refuses a last pause.", "CF"),
    ("mine", "PAKISTAN  ·  CONFLICT", "Eight hostages die in Pakistan mine siege",
     "Gunmen storm Barrick's Reko Diq copper-gold camp in Balochistan; troops "
     "kill all seven attackers, officials say.", "CF"),
    ("tunnel", "CHINA  ·  DISASTER", "Tunnel blaze kills 26 in eastern China",
     "A truck catches fire inside an expressway tunnel; 26 people are trapped "
     "by the flames, state media reports.", "RP"),
    ("hormuz", "THE GULF  ·  CONFLICT", "Tankers ablaze in the Strait of Hormuz",
     "Iran's Guards say five tankers hit mines for 'unauthorised routes' as the "
     "US-Iran standoff over the waterway deepens.", "CL"),
    ("f1", "ABU DHABI  ·  SPORT", "Hadjar takes maiden pole at Abu Dhabi finale",
     "Red Bull's 22-year-old tops every qualifying segment; champion Antonelli "
     "starts second for today's season decider.", "CF"),
    ("mi6", "BRITAIN  ·  INTELLIGENCE", "MI6 chief: 600,000 Russian troops killed",
     "Spy chief puts Moscow's Ukraine toll past 600,000 and warns AI-fuelled "
     "'cognitive warfare' could prove catastrophic.", "OF"),
]


# The wire: 34 more stories, one line each. (headline, region, field, code)
WIRE = [
    ("Trump names Waltz press secretary from 1 January", "UNITED STATES", "POLITICS", "OF"),
    ("Ex-adviser Bolton jailed six months over classified files", "UNITED STATES", "JUSTICE", "CF"),
    ("House passes new Epstein transparency bill, 419-4", "UNITED STATES", "POLITICS", "CF"),
    ("Nvidia delays quarterly filing, cites control lapses", "UNITED STATES", "BUSINESS", "RP"),
    ("Huang 'does not recall' 250+ times in testimony", "UNITED STATES", "BUSINESS", "RP"),
    ("Trump renames California forest for John Wayne", "UNITED STATES", "CULTURE", "CF"),
    ("Mangione lawyers ask for 25-year maximum term", "UNITED STATES", "JUSTICE", "RP"),
    ("Saudi coalition hits Houthis as Riyadh threatened", "THE GULF", "CONFLICT", "CF"),
    ("US F-16 down over Hormuz; pilot rescued", "THE GULF", "CONFLICT", "RP"),
    ("Hezbollah launches political movement; Beirut protests day 5", "LEBANON", "POLITICS", "CF"),
    ("Rain floods Gaza tent camps; 1.4m displaced at risk", "GAZA", "AID", "RP"),
    ("Iran FM: Tehran targets US bases, not US soil", "DOHA", "DIPLOMACY", "RP"),
    ("UN chief: Hormuz could reopen if US respects Iran's nuclear rights", "UNITED NATIONS", "DIPLOMACY", "RP"),
    ("EU, NATO and Kyiv press Moscow to set talks date", "EUROPE", "DIPLOMACY", "RP"),
    ("France to halve tourist visas for Russians", "FRANCE", "DIPLOMACY", "RP"),
    ("France deports climate academic Malm after Paris arrest", "FRANCE", "POLITICS", "CF"),
    ("Greece tax site knocked offline by cyber-attack", "GREECE", "CYBER", "RP"),
    ("Diesel tanker capsizes off Ibiza; one crew dead", "SPAIN", "DISASTER", "RP"),
    ("China 'tested satellite missile interception'", "CHINA", "DEFENCE", "RP"),
    ("Hong Kong court convicts in Abby Choi murder", "HONG KONG", "JUSTICE", "CF"),
    ("Nepal declares 3,915 flood-missing dead", "NEPAL", "DISASTER", "OF"),
    ("India, Canada near $70bn trade pact", "SOUTH ASIA", "TRADE", "RP"),
    ("Cuba condemns leaflet plane over Havana", "CARIBBEAN", "DIPLOMACY", "CF"),
    ("Haiti forces retake gang stronghold in dawn raid", "CARIBBEAN", "SECURITY", "RP"),
    ("Trump weighs military options on Cuba, ABC reports", "CARIBBEAN", "POLITICS", "RP"),
    ("Australia heatwave tops 40C; fire warnings", "AUSTRALIA", "WEATHER", "CF"),
    ("Brentford hold Man City 1-1 with late equaliser", "ENGLAND", "SPORT", "CF"),
    ("Man Utd-Coventry delayed as fans block team bus", "ENGLAND", "SPORT", "CF"),
    ("Migrant boat capsizes off Mauritania", "AFRICA", "MIGRATION", "RP"),
    ("Pope condemns 'racist' attacks on West Bank churches", "VATICAN", "RELIGION", "OF"),
    ("Albania protests demand PM Rama resign", "BALKANS", "POLITICS", "RP"),
    ("AI labs say find prompted US encryption warning", "UNITED STATES", "TECH", "RP"),
    ("TSMC breaks ground on 5th Arizona fab, Trump attends", "UNITED STATES", "TECH", "RP"),
]

# Region accent colours for the wire's left bars.
REGION_COLOUR = {
    "UNITED STATES": (31, 58, 95), "THE GULF": (138, 47, 43),
    "LEBANON": (120, 72, 20), "GAZA": (90, 90, 90), "DOHA": (0, 90, 90),
    "UNITED NATIONS": (0, 90, 140), "EUROPE": (60, 60, 130),
    "FRANCE": (40, 70, 160), "GREECE": (0, 100, 130), "SPAIN": (160, 60, 40),
    "CHINA": (170, 30, 30), "TAIWAN": (0, 110, 80), "HONG KONG": (120, 40, 90),
    "NEPAL": (0, 90, 140), "SOUTH ASIA": (150, 90, 0), "CARIBBEAN": (0, 120, 120),
    "AUSTRALIA": (180, 110, 0), "ENGLAND": (90, 40, 120), "AFRICA": (120, 80, 20),
    "VATICAN": (150, 140, 40), "BALKANS": (70, 90, 60),
}


# ---------------------------------------------------------------- scenes
def scene_forthood(d, x, y, w, h):
    """Flag at half-mast over a base gate, grey-blue morning."""
    d.rectangle([x, y, x + w, y + h], fill=(148, 163, 184))
    d.rectangle([x, y + h - 26, x + w, y + h], fill=(90, 100, 110))
    d.polygon([(x, y + h - 26), (x + 60, y + 30), (x + w - 60, y + 30),
               (x + w, y + h - 26)], fill=(120, 128, 138))
    d.rectangle([x + 58, y + 46, x + 66, y + h - 26], fill=(70, 78, 88))
    d.rectangle([x + w - 66, y + 46, x + w - 58, y + h - 26], fill=(70, 78, 88))
    d.rectangle([x + 58, y + 38, x + w - 58, y + 48], fill=(70, 78, 88))
    px = x + w // 2
    d.line([px, y + 12, px, y + h - 26], fill=(40, 46, 56), width=3)
    d.polygon([(px, y + 34), (px + 52, y + 42), (px, y + 50)], fill=(179, 38, 30))
    d.polygon([(px, y + 34), (px + 52, y + 42), (px, y + 50)], outline=(255, 255, 255))
    for i in range(3):
        d.line([px + 4, y + 37 + i * 4, px + 46, y + 43 + i * 4], fill=(255, 255, 255), width=1)
    d.ellipse([px - 3, y + 8, px + 3, y + 14], fill=(212, 175, 55))


def scene_mine(d, x, y, w, h):
    """Desert mountains and a mine headframe, ochre dusk."""
    d.rectangle([x, y, x + w, y + h], fill=(226, 190, 130))
    d.polygon([(x, y + h), (x + 90, y + 18), (x + 190, y + h)], fill=(190, 140, 80))
    d.polygon([(x + 150, y + h), (x + 250, y + 8), (x + w, y + h)], fill=(170, 120, 66))
    d.rectangle([x, y + h - 22, x + w, y + h], fill=(150, 105, 60))
    bx = x + w - 110
    d.line([bx, y + h - 22, bx + 24, y + 34], fill=(60, 45, 30), width=4)
    d.line([bx + 48, y + h - 22, bx + 24, y + 34], fill=(60, 45, 30), width=4)
    d.line([bx + 8, y + 62, bx + 40, y + 62], fill=(60, 45, 30), width=3)
    d.rectangle([bx + 14, y + 30, bx + 34, y + 44], fill=(60, 45, 30))
    d.ellipse([x + 26, y + 16, x + 58, y + 48], fill=(240, 220, 160))


def scene_tunnel(d, x, y, w, h):
    """Tunnel mouth, flames and smoke."""
    d.rectangle([x, y, x + w, y + h], fill=(70, 74, 82))
    d.pieslice([x + 52, y - 6, x + w - 52, y + h + 30], 180, 360, fill=(28, 28, 34))
    d.pieslice([x + 52, y - 6, x + w - 52, y + h + 30], 180, 360, outline=(200, 200, 200), width=3)
    for i, fx in enumerate([x + 105, x + 150, x + 195]):
        d.polygon([(fx, y + h - 26), (fx + 12, y + h - 62 - i * 8), (fx + 24, y + h - 26)],
                  fill=(230, 110, 20) if i % 2 == 0 else (240, 170, 30))
    d.ellipse([x + 120, y + 8, x + 170, y + 44], fill=(120, 120, 124))
    d.ellipse([x + 165, y - 2, x + 215, y + 30], fill=(140, 140, 144))
    d.rectangle([x, y + h - 12, x + w, y + h], fill=(40, 40, 46))
    d.line([x + w // 2 - 2, y + h - 12, x + w // 2 - 2, y + h - 2], fill=(240, 200, 60), width=3)


def scene_hormuz(d, x, y, w, h):
    """Tanker on a dark strait, flame and black smoke."""
    d.rectangle([x, y, x + w, y + h], fill=(24, 48, 84))
    d.rectangle([x, y, x + w, y + 34], fill=(210, 150, 90))
    d.ellipse([x + w - 70, y + 6, x + w - 30, y + 46], fill=(245, 200, 120))
    for wy in (58, 76, 94):
        for wx in range(x + 8, x + w - 8, 34):
            d.arc([wx, y + wy - 5, wx + 26, y + wy + 5], 0, 180, fill=(120, 160, 200), width=2)
    tx = x + 40
    d.rectangle([tx, y + 62, tx + 200, y + 86], fill=(40, 40, 46))
    d.rectangle([tx + 150, y + 42, tx + 190, y + 62], fill=(60, 60, 66))
    d.line([tx + 168, y + 42, tx + 168, y + 30], fill=(60, 60, 66), width=3)
    d.polygon([(tx + 90, y + 62), (tx + 104, y + 30), (tx + 118, y + 62)],
              fill=(235, 120, 25))
    d.ellipse([tx + 96, y + 8, tx + 126, y + 34], fill=(60, 60, 64))
    d.ellipse([tx + 112, y - 2, tx + 146, y + 26], fill=(80, 80, 84))


def scene_f1(d, x, y, w, h):
    """Dusk circuit, a race car and a chequered strip."""
    d.rectangle([x, y, x + w, y + h], fill=(64, 48, 110))
    d.ellipse([x + 30, y + 10, x + 66, y + 46], fill=(250, 210, 130))
    d.polygon([(x, y + h), (x + w, y + 44), (x + w, y + h)], fill=(30, 30, 40))
    d.line([x, y + h - 8, x + w, y + 52], fill=(240, 200, 60), width=2)
    d.line([x, y + h - 2, x + w, y + 58], fill=(240, 240, 240), width=2)
    cx, cy = x + w // 2 - 40, y + h - 52
    d.rounded_rectangle([cx, cy, cx + 130, cy + 22], radius=8, fill=(200, 30, 30))
    d.rounded_rectangle([cx + 26, cy - 12, cx + 78, cy + 4], radius=6, fill=(160, 20, 20))
    d.rectangle([cx + 118, cy - 8, cx + 130, cy + 6], fill=(40, 40, 46))
    d.ellipse([cx + 16, cy + 16, cx + 40, cy + 40], fill=(20, 20, 24))
    d.ellipse([cx + 92, cy + 16, cx + 116, cy + 40], fill=(20, 20, 24))
    for i in range(8):
        d.rectangle([x + i * 14, y, x + i * 14 + 7, y + 7],
                    fill=(255, 255, 255) if i % 2 == 0 else (20, 20, 24))


def scene_mi6(d, x, y, w, h):
    """London skyline under searchlights, dark navy night."""
    d.rectangle([x, y, x + w, y + h], fill=(18, 30, 58))
    for sx in (x + 40, x + 150, x + 250):
        d.polygon([(sx, y + h), (sx + 26, y + 6), (sx + 52, y + h)], fill=(120, 150, 200))
    d.rectangle([x, y + 78, x + w, y + h], fill=(10, 16, 32))
    d.rectangle([x + 30, y + 52, x + 52, y + h], fill=(8, 12, 24))
    d.polygon([(x + 34, y + 52), (x + 41, y + 34), (x + 48, y + 52)], fill=(8, 12, 24))
    d.ellipse([x + 36, y + 58, x + 46, y + 68], fill=(240, 210, 120))
    d.rectangle([x + 90, y + 62, x + 150, y + h], fill=(8, 12, 24))
    d.rectangle([x + 200, y + 44, x + 230, y + h], fill=(8, 12, 24))
    d.rectangle([x + 260, y + 66, x + 300, y + h], fill=(8, 12, 24))
    for wx in range(x + 96, x + 146, 12):
        d.rectangle([wx, y + 70, wx + 5, y + 76], fill=(240, 210, 120))
    for wx in range(x + 206, x + 226, 10):
        d.rectangle([wx, y + 52, wx + 4, y + 58], fill=(240, 210, 120))


SCENES = {"forthood": scene_forthood, "mine": scene_mine, "tunnel": scene_tunnel,
          "hormuz": scene_hormuz, "f1": scene_f1, "mi6": scene_mi6}


# ---------------------------------------------------------------- layout
def draw_lead(d, box, item):
    scene_key, kicker, headline, deck, code = item
    x, y, w, h = box
    d.rectangle([x, y, x + w, y + h], fill=CARD, outline=(200, 196, 186), width=1)
    sh = 88
    SCENES[scene_key](d, x + 1, y + 1, w - 2, sh)
    tag_chip(d, x + 8, y + sh - 22, code)
    ty = y + sh + 10
    d.text((x + 10, ty), kicker, font=SANS_B(10), fill=RED)
    ty += 16
    for line in wrap(d, headline, SERIF_B(19), w - 20):
        d.text((x + 10, ty), line, font=SERIF_B(19), fill=INK)
        ty += 23
    for line in wrap(d, deck, SANS(12), w - 20):
        d.text((x + 10, ty), line, font=SANS(12), fill=(70, 70, 74))
        ty += 15


def draw_wire_card(d, box, item):
    headline, region, field, code = item
    x, y, w, h = box
    d.rectangle([x, y, x + w, y + h], fill=CARD, outline=(214, 210, 200), width=1)
    d.rectangle([x, y, x + 4, y + h], fill=REGION_COLOUR.get(region, (90, 90, 90)))
    # Two-letter confidence chip, top right; headline wraps clear of it.
    chip = SANS_B(9)
    tw = d.textlength(code, font=chip)
    d.rounded_rectangle([x + w - tw - 12, y + 4, x + w - 5, y + 17], radius=3,
                        fill=TAG_FILL[code])
    d.text((x + w - tw - 8, y + 6), code, font=chip, fill=(255, 255, 255))
    tx, ty = x + 10, y + 2
    for line in wrap(d, headline, SANS_B(12), w - 44)[:2]:
        d.text((tx, ty), line, font=SANS_B(12), fill=INK)
        ty += 13
    meta = f"{region}  ·  {field}"
    d.text((tx, y + h - 11), meta, font=SANS_B(9), fill=MUTED)


def draw_sources_strip(d, box):
    """One full-width strip under the wire grid: sources + tag key."""
    x, y, w, h = box
    d.rectangle([x, y, x + w, y + h], fill=(232, 228, 218), outline=(200, 196, 186), width=1)
    d.text((x + 10, y + 6),
           "Tags: OF official  ·  CF confirmed by several outlets  ·  RP reported  ·  CL one side's claim",
           font=SANS_B(11), fill=INK)
    d.text((x + 10, y + 21),
           "39 stories from wire and major-outlet reporting of Sunday 6 December 2026. "
           "Claims are labelled as claims.",
           font=SANS(11), fill=(70, 70, 74))


def main():
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)
    # Masthead.
    d.text((512, 6), "THE SUNDAY GLOBE", font=SERIF_B(40), fill=INK, anchor="ma")
    d.text((512, 52), "SUNDAY 6 DECEMBER 2026  ·  THE WORLD'S NEWS IN ONE IMAGE  ·  39 STORIES",
           font=SANS_B(13), fill=RED, anchor="ma")
    d.line([16, 76, 1008, 76], fill=RED, width=2)
    # Two rows of three lead panels.
    gx, gy = 16, 84
    cw, gap = 324, 10
    rh = 206
    for col, item in enumerate(LEADS[:3]):
        draw_lead(d, (gx + col * (cw + gap), gy, cw, rh), item)
    for col, item in enumerate(LEADS[3:]):
        draw_lead(d, (gx + col * (cw + gap), gy + rh + 8, cw, rh), item)
    # Wire header.
    wy = gy + 2 * rh + 8 + 8
    d.text((16, wy), "THE WIRE", font=SERIF_B(19), fill=INK)
    d.text((158, wy + 4), "More of the day — every item reported 6 December 2026",
           font=SANS(13), fill=MUTED)
    d.line([16, wy + 24, 1008, wy + 24], fill=INK, width=1)
    # Wire grid: 11 rows of cards, then a full-width sources strip.
    gy2 = wy + 32
    rows = 11
    ch = (1016 - gy2) // 12
    cells = []
    for r in range(rows):
        for c in range(3):
            cells.append((gx + c * (cw + gap), gy2 + r * ch, cw, ch - 2))
    for cell, item in zip(cells, WIRE):
        draw_wire_card(d, cell, item)
    strip_y = gy2 + rows * ch
    draw_sources_strip(d, (gx, strip_y, 3 * cw + 2 * gap, ch - 2))
    img.save("news.png", optimize=True)
    print("wrote news.png", img.size)


if __name__ == "__main__":
    main()
