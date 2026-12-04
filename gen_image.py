#!/usr/bin/env python3
"""Render entry.png for news-image-20261204: THE CARD CATALOGUE.

Design: a wooden card-catalogue cabinet. Header plaque names the day,
a brass drawer-label strip names the six continents, and 40 catalogue
cards (5 columns x 8 rows) each carry a call number, a continent
subject heading, a headline and a typed summary line. All 40 stories
were reported on Friday 4 December 2026. Deterministic: fixed seed,
fixed fonts, fixed layout; PNG written with no metadata timestamps.
Run: python3 gen_image.py  -> writes entry.png (1024x1024, <=1 MiB).
"""
import random

from PIL import Image, ImageDraw, ImageFont

W = H = 1024
FONT_DIR = "/usr/share/fonts/truetype/dejavu/"

def font(name, size):
    return ImageFont.truetype(FONT_DIR + name, size)

F_TITLE = font("DejaVuSerif-Bold.ttf", 46)
F_DATE = font("DejaVuSerif-Bold.ttf", 27)
F_SUB = font("DejaVuSans-Bold.ttf", 14)
F_TAB = font("DejaVuSans-Bold.ttf", 13)
F_TAB_N = font("DejaVuSans.ttf", 12)
F_CALL = font("DejaVuSansMono-Bold.ttf", 11)
F_CONT = font("DejaVuSans-Bold.ttf", 10)
F_HEAD = font("DejaVuSans-Bold.ttf", 13)
F_BODY = font("DejaVuSans.ttf", 11)
F_FOOT = font("DejaVuSansMono.ttf", 12)
F_STAMP = font("DejaVuSansMono-Bold.ttf", 17)

# (call, continent, colour, headline, summary)
STORIES = [
    ("EU-01", "EUROPE", "#1f4e79", "Kyiv mourns 13 killed",
     "Day of mourning for 13 killed in Russian strikes on Kyiv."),
    ("EU-02", "EUROPE", "#1f4e79", "Berlin backs Kyiv",
     "Germany summons envoy, pledges more IRIS-T missiles."),
    ("EU-03", "EUROPE", "#1f4e79", "EU asylum pool agreed",
     "EU agrees 30,000 relocations or \u20ac600m for 2027."),
    ("EU-04", "EUROPE", "#1f4e79", "Serbia boycott vote",
     "Vucic's party to boycott 27 Dec vote; student leads."),
    ("EU-05", "EUROPE", "#1f4e79", "Estonia shuts border",
     "Estonia closes Russia border over sabotage plots."),
    ("EU-06", "EUROPE", "#1f4e79", "France's hottest year",
     "France records its hottest year ever in 2026."),
    ("EU-07", "EUROPE", "#1f4e79", "Gaia maps Milky Way",
     "Gaia's most detailed Milky Way map; 23 black holes."),
    ("EU-08", "EUROPE", "#1f4e79", "Arena evacuated",
     "Co-op Live evacuated after suspected CS spray."),
    ("AM-01", "AMERICAS", "#7a1f1f", "Gonzalez comes home",
     "Gonzalez returns after two years in exile; crowds chant."),
    ("AM-02", "AMERICAS", "#7a1f1f", "Trump signs permits bill",
     "Trump signs permitting overhaul, promotes Keystone XL."),
    ("AM-03", "AMERICAS", "#7a1f1f", "US jobs report due",
     "US November jobs due; forecasts 86,000\u201392,000."),
    ("AM-04", "AMERICAS", "#7a1f1f", "Mercosur summit",
     "Mercosur meets in Montevideo; Milei takes chair."),
    ("AM-05", "AMERICAS", "#7a1f1f", "Mexico arrests officials",
     "Mexico captures 13 officials, probes crime links."),
    ("AM-06", "AMERICAS", "#7a1f1f", "Bolton to be sentenced",
     "Ex-US adviser Bolton due to be sentenced in Maryland."),
    ("AM-07", "AMERICAS", "#7a1f1f", "Football: Newcastle win",
     "Newcastle beat Man Utd 2-1; Barcelona beat Atletico."),
    ("AM-08", "AMERICAS", "#7a1f1f", "Woods returns",
     "Tiger Woods returns at the Hero World Challenge."),
    ("ME-01", "MIDDLE EAST", "#8a6d00", "Hormuz standoff deepens",
     "Iran says more tankers hit mines; Hormuz standoff grows."),
    ("ME-02", "MIDDLE EAST", "#8a6d00", "Gaza force planned",
     "About 500 troops to deploy to Gaza within two months."),
    ("ME-03", "MIDDLE EAST", "#8a6d00", "Saudis intercept missile",
     "Saudis down Houthi missile; base attack kills 4."),
    ("ME-04", "MIDDLE EAST", "#8a6d00", "Flydubai resumes Israel",
     "Flydubai resumes flights to Israel after two months."),
    ("ME-05", "MIDDLE EAST", "#8a6d00", "Israel coalition turmoil",
     "Six MPs quit Bennett's party; Eisenkot bid revives."),
    ("AS-01", "ASIA", "#1f6b3a", "India hikes rates",
     "India hikes repo rate to 6% as inflation tops 6%."),
    ("AS-02", "ASIA", "#1f6b3a", "Kim home by train",
     "Kim returns home by train after China visit, Xi talks."),
    ("AS-03", "ASIA", "#1f6b3a", "Duterte takes stand",
     "Sara Duterte takes the stand in the Philippines."),
    ("AS-04", "ASIA", "#1f6b3a", "Nikkei tops 62,000",
     "Nikkei tops 62,000 then falls; Kospi slips."),
    ("AS-05", "ASIA", "#1f6b3a", "Choi murder verdict",
     "Ex-husband, ex-in-laws of Abby Choi found guilty."),
    ("AS-06", "ASIA", "#1f6b3a", "Chess: Sindarov leads",
     "World chess, Game 9: Sindarov leads 5\u20133."),
    ("AS-07", "ASIA", "#1f6b3a", "Nepal flood toll 5,366",
     "Nepal: 3,915 missing; flood toll reaches 5,366."),
    ("AS-08", "ASIA", "#1f6b3a", "Women's quota passes",
     "Lok Sabha passes bills for 33% women's seats."),
    ("AF-01", "AFRICA", "#8a4b00", "Chameleone farewell",
     "Kampala farewell to Chameleone: requiem, concert."),
    ("AF-02", "AFRICA", "#8a4b00", "Africa's best named",
     "Hakimi, Chawinga are Africa's 2026 Players of the Year."),
    ("AF-03", "AFRICA", "#8a4b00", "Young Africans stay",
     "Young Africans less likely to emigrate, likelier to return."),
    ("AF-04", "AFRICA", "#8a4b00", "Nigeria promotions",
     "Nigeria promotes 98 senior officers."),
    ("WO-01", "WORLD", "#5b2d8a", "Sydney heatwave",
     "Sydney's first big heatwave of the season arrives."),
    ("WO-02", "WORLD", "#5b2d8a", "El Nino to peak",
     "Strongest El Nino on record to peak in Dec\u2013Jan."),
    ("WO-03", "WORLD", "#5b2d8a", "Huang grilled in Senate",
     "Huang admits Nvidia chips were smuggled to China."),
    ("WO-04", "WORLD", "#5b2d8a", "Encryption call",
     "Tech giants urge faster encryption upgrades."),
    ("WO-05", "WORLD", "#5b2d8a", "Bitcoin slides",
     "Bitcoin's sharpest daily sell-off in four years."),
    ("WO-06", "WORLD", "#5b2d8a", "Ireland tax record",
     "Ireland's corporate tax hits record \u20ac10.8bn."),
    ("WO-07", "WORLD", "#5b2d8a", "Lavrov tape claim",
     "Lavrov calls tape authentic; London, Paris deny it."),
]

TABS = [("EUROPE", 8, "#1f4e79"), ("AMERICAS", 8, "#7a1f1f"),
        ("MIDDLE EAST", 5, "#8a6d00"), ("ASIA", 8, "#1f6b3a"),
        ("AFRICA", 4, "#8a4b00"), ("WORLD", 7, "#5b2d8a")]


def wrap(draw, text, fnt, width):
    """Greedy word wrap to at most the given pixel width."""
    lines, cur = [], ""
    for word in text.split(" "):
        trial = word if not cur else cur + " " + word
        if draw.textlength(trial, font=fnt) <= width:
            cur = trial
        else:
            if cur:
                lines.append(cur)
            cur = word
    if cur:
        lines.append(cur)
    return lines


def main():
    rng = random.Random(20261204)
    img = Image.new("RGB", (W, H), (122, 74, 38))
    d = ImageDraw.Draw(img)
    # Wooden cabinet: vertical planks with grain.
    for x0 in range(0, W, 128):
        shade = rng.randint(-8, 8)
        d.rectangle([x0, 0, x0 + 127, H],
                    fill=(122 + shade, 74 + shade // 2, 38 + shade // 3))
        d.line([x0, 0, x0, H], fill=(70, 40, 20), width=2)
        for _ in range(14):
            gx = x0 + rng.randint(6, 120)
            d.line([gx, 0, gx + rng.randint(-6, 6), H],
                   fill=(96, 58, 30), width=1)
    # Dark frame edge.
    d.rectangle([0, 0, W - 1, H - 1], outline=(48, 26, 12), width=6)

    # Header plaque.
    d.rounded_rectangle([18, 16, W - 19, 132], radius=10,
                        fill=(253, 246, 227), outline=(90, 60, 30), width=3)
    d.text((512, 28), "THE WORLD, FILED FOR ONE DAY",
           font=F_SUB, fill=(122, 74, 38), anchor="ma")
    d.text((512, 50), "THE CARD CATALOGUE",
           font=F_TITLE, fill=(43, 30, 18), anchor="ma")
    d.text((512, 97), "FRIDAY  4  DECEMBER  2026",
           font=F_DATE, fill=(122, 20, 20), anchor="ma")

    # Brass drawer-label strip: six continents.
    tab_w, tab_h, tab_y, gap = 158, 34, 142, 8
    x = 18
    for name, count, colour in TABS:
        d.rounded_rectangle([x, tab_y, x + tab_w, tab_y + tab_h], radius=5,
                            fill=(232, 196, 120), outline=(90, 60, 30), width=2)
        d.rectangle([x, tab_y, x + 6, tab_y + tab_h], fill=colour)
        d.text((x + 14, tab_y + 10), name, font=F_TAB, fill=(43, 30, 18))
        n = "%d" % count
        d.text((x + tab_w - 8, tab_y + 11), n, font=F_TAB_N,
               fill=(90, 60, 30), anchor="ra")
        x += tab_w + gap

    # Catalogue cards: 5 columns x 8 rows.
    cols, rows = 5, 8
    cw, ch, gx, gy = 190, 90, 8, 8
    x0, y0 = 18, 186
    for i, (call_no, cont, colour, head, summ) in enumerate(STORIES):
        cx = x0 + (i % cols) * (cw + gx)
        cy = y0 + (i // cols) * (ch + gy)
        # Card shadow + face.
        d.rounded_rectangle([cx + 2, cy + 3, cx + cw, cy + ch], radius=4,
                            fill=(60, 36, 18))
        d.rounded_rectangle([cx, cy, cx + cw - 2, cy + ch - 2], radius=4,
                            fill=(253, 246, 227), outline=(180, 160, 120), width=1)
        # Colour bar + punched hole (catalogue-card ring hole).
        d.rectangle([cx + 2, cy + 2, cx + cw - 4, cy + 7], fill=colour)
        d.ellipse([cx + cw - 20, cy + 12, cx + cw - 10, cy + 22],
                  outline=(150, 125, 90), width=2)
        # Call number + continent heading.
        d.text((cx + 8, cy + 12), call_no, font=F_CALL, fill=(90, 60, 30))
        d.text((cx + 58, cy + 12), cont, font=F_CONT, fill=colour)
        # Headline, up to 2 lines.
        hlines = wrap(d, head, F_HEAD, cw - 34)[:2]
        hy = cy + 30
        for ln in hlines:
            d.text((cx + 8, hy), ln, font=F_HEAD, fill=(30, 22, 12))
            hy += 15
        # Summary, up to 2 lines.
        slines = wrap(d, summ, F_BODY, cw - 16)[:2]
        sy = hy + 1
        for ln in slines:
            d.text((cx + 8, sy), ln, font=F_BODY, fill=(70, 55, 40))
            sy += 13

    # Footer: due-date stamp + filing note.
    d.text((18, 982), "FILED 4 DECEMBER 2026  \u00b7  40 STORIES  \u00b7  6 CONTINENTS",
           font=F_FOOT, fill=(245, 230, 200))
    stamp = Image.new("RGBA", (330, 34), (0, 0, 0, 0))
    sd = ImageDraw.Draw(stamp)
    sd.rounded_rectangle([2, 2, 327, 31], radius=6,
                         outline=(200, 40, 40, 255), width=3)
    sd.text((165, 8), "DUE DATE  \u00b7  4 DEC 2026", font=F_STAMP,
            fill=(200, 40, 40, 255), anchor="ma")
    stamp = stamp.rotate(-4, expand=True, resample=Image.BICUBIC)
    img.paste(stamp, (628, 958), stamp)

    img.save("entry.png", format="PNG", optimize=True)
    print("wrote entry.png")


if __name__ == "__main__":
    main()
