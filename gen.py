#!/usr/bin/env python3
"""Render entry.png for news-image-20261125 (b20 NUMBERS variant).
1024x640 landscape, 50 stories, 10 regions, numbers-led.
Run: python3 gen.py  ->  entry.png (next to this file).
Fonts: DejaVu Sans (system). Pillow needed only at build time.
"""
import os
from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 640
PAPER = (251, 248, 241)
INK = (20, 33, 61)
INK2 = (38, 54, 92)
RED = (178, 34, 34)
GOLD = (158, 110, 12)
TEAL = (14, 107, 107)
GREEN = (31, 122, 60)
AMBER = (176, 124, 0)
GREY = (96, 96, 100)
CARD = (255, 255, 255)
ALT = (241, 237, 227)
LINE = (200, 192, 175)
FONT_DIR = "/usr/share/fonts/truetype/dejavu"

def font(name, size):
    return ImageFont.truetype(os.path.join(FONT_DIR, name), size)

F_MAST = font("DejaVuSans-Bold.ttf", 30)
F_DATE = font("DejaVuSans-Bold.ttf", 13)
F_SUB = font("DejaVuSans.ttf", 12)
F_HERO_FIG = font("DejaVuSans-Bold.ttf", 52)
F_HERO_TAG = font("DejaVuSans-Bold.ttf", 10)
F_HERO_TITLE = font("DejaVuSans-Bold.ttf", 15)
F_HERO_BODY = font("DejaVuSans.ttf", 12)
F_WHY = font("DejaVuSans-Bold.ttf", 11)
F_WHY_BODY = font("DejaVuSans.ttf", 11)
F_SECT = font("DejaVuSans-Bold.ttf", 14)
F_LEGEND = font("DejaVuSans.ttf", 11)
F_FIG = font("DejaVuSans-Bold.ttf", 10)
F_HEAD = font("DejaVuSans.ttf", 10)
F_CERT = font("DejaVuSans-Bold.ttf", 10)
F_FOOT = font("DejaVuSans.ttf", 11)
F_FOOT_B = font("DejaVuSans-Bold.ttf", 11)

HEROES = [
    ("20%", RED, "HERO 1  |  GLOBAL  |  TRADE",
     "TRUMP HITS 14 PARTNERS WITH NEW TARIFFS",
     "US proposes duties on 14 partners: China 20%, EU 15%, Vietnam 20%.",
     "Biggest US trade move of the year."),
    ("-6.16%", TEAL, "HERO 2  |  EAST ASIA  |  MARKETS",
     "AI CHIP SELLOFF CRASHES THE KOSPI",
     "Kospi falls 6.16% to 4,697.51; Samsung -9.87%, SK Hynix -11.05% on AI spending doubts.",
     "Seoul erases a day of 6% Nvidia-rally gains."),
    ("1ST", GOLD, "HERO 3  |  EAST ASIA  |  SPACE",
     "FIRST FOREIGN ASTRONAUT BOARDS TIANGONG",
     "Shenzhou-24 launches 08:18 Beijing time; Pakistan's Zeeshan Ali, 40, first foreigner aboard.",
     "Tiangong opens to the world; a first for Pakistan."),
]

# 47 more stories: (figure, headline, region, certainty C/R/CL)
TABLE = [
    ("4 DRONES", "Houthi drones downed over Ras Tanura", "MIDDLE EAST", "C"),
    ("2 TANKERS", "Tankers 'hit mines' in Strait of Hormuz", "MIDDLE EAST", "CL"),
    ("4 KILLED", "Hamas security chief + family killed, Gaza", "MIDDLE EAST", "C"),
    ("31 DEAD", "Fuel tanker fire engulfs 27 cars, Cairo", "AFRICA", "C"),
    ("76 FREED", "Supermarket hostages freed in Cartagena", "S. AMERICA", "C"),
    ("9 DEAD", "9 dead, 17 trapped in Bogor gold mine", "SE ASIA", "C"),
    ("$740M", "Australia-Solomons security treaty signed", "OCEANIA", "C"),
    ("9,500 LBS", "Army blows up 5 tons of lead azide, Iowa", "N. AMERICA", "C"),
    ("-3.9%", "Nvidia on S&P downgrade watch; shares fall", "N. AMERICA", "C"),
    ("100TH", "Macy's parade postponed - first time ever", "N. AMERICA", "C"),
    ("90 DAYS", "Abrego Garcia arrives in Madrid, Spain", "EUROPE", "C"),
    ("+4.3%", "US Q3 GDP revised up; confidence jumps", "N. AMERICA", "C"),
    ("19 KILLED", "RSF drone strikes reported in Blue Nile", "AFRICA", "R"),
    ("+3.5%", "Brent jumps to $94.81 on Gulf tensions", "GLOBAL", "C"),
    ("+2%", "WTI crude rises 2% on supply fears", "GLOBAL", "C"),
    ("-0.25%", "S&P 500 slips 0.25% before Thanksgiving", "GLOBAL", "C"),
    ("-4.8%", "Taiwan Taiex falls 4.8% in chip rout", "EAST ASIA", "R"),
    ("-2.8%", "Nikkei drops 2.8% as Asia shares slide", "EAST ASIA", "R"),
    ("-9.87%", "Samsung slides 9.87% in Seoul sell-off", "EAST ASIA", "C"),
    ("-11.05%", "SK Hynix plunges 11.05% on AI doubts", "EAST ASIA", "C"),
    ("₩1.95TN", "Foreigners dump ₩1.95tn of Kospi shares", "EAST ASIA", "C"),
    ("09:08", "Kospi circuit breaker trips at market open", "EAST ASIA", "C"),
    ("15%", "EU tariff capped at 15% in US plan", "EUROPE", "C"),
    ("20%", "Vietnam faces 20% tariff, 35% if talks fail", "SE ASIA", "C"),
    ("17%", "India tariff set at 17%, 25% if talks fail", "SOUTH ASIA", "C"),
    ("18%", "Indonesia, Malaysia, Thai tariffs at 18%", "SE ASIA", "C"),
    ("10%", "Singapore tariff lowest of the 14 at 10%", "SE ASIA", "C"),
    ("10%", "Brazil Embraer jets hit with 10% tariff", "S. AMERICA", "C"),
    ("40%", "China tariff could rise to 40% after 10 Jan", "EAST ASIA", "R"),
    ("25 JAN", "USTR tariff hearing set for 25 January", "N. AMERICA", "C"),
    ("62%", "62% of voters say tariffs hurt economy", "N. AMERICA", "R"),
    ("1 PORT", "Coalition strikes Hodeidah port, Yemen", "MIDDLE EAST", "C"),
    ("1 ALERT", "Riyadh air alert; missiles intercepted", "MIDDLE EAST", "C"),
    ("1 PORT", "Jazan port suffers minor damage", "MIDDLE EAST", "C"),
    ("3RD", "Fars: third tanker 'hit a mine' in Hormuz", "MIDDLE EAST", "CL"),
    ("1 WARNING", "US tells its citizens to leave Iran now", "MIDDLE EAST", "C"),
    ("550,000", "Ras Tanura refines 550,000 barrels a day", "MIDDLE EAST", "C"),
    ("39", "39 ambulances sent to Cairo tanker blaze", "AFRICA", "C"),
    ("4 HELD", "1 captor killed, 4 arrested in Cartagena", "S. AMERICA", "C"),
    ("11:56", "Shenzhou-24 docks 3.5 hours after launch", "EAST ASIA", "C"),
    ("AGE 40", "Zeeshan Ali, 40, first Pakistani in orbit", "EAST ASIA", "C"),
    ("18TH", "Shenzhou-24 is China's 18th crewed flight", "EAST ASIA", "C"),
    ("$670M", "Solomons aid: $670m grants, $70m loans", "OCEANIA", "C"),
    ("0.0", "EPA finds 0.0 lead after Iowa detonation", "N. AMERICA", "C"),
    ("68", "68 barrels of lead azide destroyed, Iowa", "N. AMERICA", "C"),
    ("$149.30", "Nvidia closes at $149.30, off 38% from peak", "N. AMERICA", "C"),
    ("65 MPH", "Parade delayed by 65 mph wind gusts, NYC", "N. AMERICA", "C"),
]

CERT_COLOR = {"C": GREEN, "R": AMBER, "CL": RED}
TRUNCATED = []

def wrap(draw, text, fnt, max_w):
    words, lines, cur = text.split(), [], ""
    for w in words:
        t = (cur + " " + w).strip()
        if draw.textlength(t, font=fnt) <= max_w:
            cur = t
        else:
            if cur:
                lines.append(cur)
            cur = w
    if cur:
        lines.append(cur)
    return lines

def fit_headline(draw, text, max_w):
    if draw.textlength(text, font=F_HEAD) <= max_w:
        return text
    t = text
    while len(t) > 4 and draw.textlength(t + "...", font=F_HEAD) > max_w:
        t = t[:-1]
    TRUNCATED.append(text)
    return t + "..."

def cert_chip(draw, x, y, cert):
    c = CERT_COLOR[cert]
    draw.rounded_rectangle([x, y, x + 22, y + 14], radius=3, fill=c)
    tw = draw.textlength(cert, font=F_CERT)
    draw.text((x + (22 - tw) / 2, y + 2), cert, font=F_CERT, fill=(255, 255, 255))

def draw_header(draw):
    draw.rectangle([0, 0, W, 56], fill=INK)
    draw.text((14, 6), "THE DAILY LEDGER", font=F_MAST, fill=(255, 255, 255))
    draw.text((14, 38), "WEDNESDAY, 25 NOVEMBER 2026  |  DATE CHECK: THE WORLD IN NUMBERS",
              font=F_DATE, fill=(232, 196, 106))
    draw.text((W - 14 - draw.textlength("NUMBERS EDITION", font=F_DATE), 38),
              "NUMBERS EDITION", font=F_DATE, fill=(255, 255, 255))
    draw.rectangle([0, 56, W, 58], fill=GOLD)

def draw_heroes(draw):
    y0, ch, gap = 66, 196, 10
    cw = (W - 24 - 2 * gap) // 3
    for i, (fig, color, tag, title, body, why) in enumerate(HEROES):
        x = 12 + i * (cw + gap)
        draw.rounded_rectangle([x, y0, x + cw, y0 + ch], radius=6, fill=CARD, outline=LINE, width=1)
        draw.rectangle([x + 6, y0, x + cw - 6, y0 + 4], fill=color)
        draw.text((x + 12, y0 + 12), fig, font=F_HERO_FIG, fill=color)
        cert_chip(draw, x + cw - 34, y0 + 14, "C")
        draw.text((x + 12, y0 + 72), tag, font=F_HERO_TAG, fill=GREY)
        for j, ln in enumerate(wrap(draw, title, F_HERO_TITLE, cw - 24)):
            draw.text((x + 12, y0 + 88 + j * 18), ln, font=F_HERO_TITLE, fill=INK)
        blines = wrap(draw, body, F_HERO_BODY, cw - 24)[:2]
        for j, ln in enumerate(blines):
            draw.text((x + 12, y0 + 126 + j * 15), ln, font=F_HERO_BODY, fill=INK2)
        draw.text((x + 12, y0 + 160), "WHY IT MATTERS:", font=F_WHY, fill=color)
        for j, ln in enumerate(wrap(draw, why, F_WHY_BODY, cw - 24)[:2]):
            draw.text((x + 12, y0 + 175 + j * 14), ln, font=F_WHY_BODY, fill=INK2)

def draw_table(draw):
    y0 = 272
    draw.text((12, y0), "THE FIGURES  —  47 MORE STORIES IN NUMBERS", font=F_SECT, fill=INK)
    legend = "C = CONFIRMED    R = REPORTED    CL = CLAIM (single source)"
    draw.text((W - 12 - draw.textlength(legend, font=F_LEGEND), y0 + 2),
              legend, font=F_LEGEND, fill=GREY)
    draw.text((12, y0 + 20),
              "10 REGIONS:  EAST ASIA 12  |  NORTH AMERICA 10  |  MIDDLE EAST 9  |  GLOBAL 4  |  SE ASIA 4  |  AFRICA 3  |  S. AMERICA 3  |  OCEANIA 2  |  EUROPE 2  |  SOUTH ASIA 1",
              font=F_LEGEND, fill=INK2)
    ty, rh = 300, 18
    colw, gap = 326, 10
    for idx, (fig, head, region, cert) in enumerate(TABLE):
        col, row = idx % 3, idx // 3
        x = 12 + col * (colw + gap)
        y = ty + row * rh
        if row % 2 == 0:
            draw.rectangle([x - 2, y, x + colw + 2, y + rh], fill=ALT)
        fw = draw.textlength(fig, font=F_FIG)
        draw.text((x + 64 - fw, y + 2), fig, font=F_FIG, fill=RED)
        draw.text((x + 70, y + 2), fit_headline(draw, head, colw - 70 - 26), font=F_HEAD, fill=INK)
        cert_chip(draw, x + colw - 22, y + 2, cert)
    # 48th slot: totals cell
    x = 12 + 2 * (colw + gap)
    y = ty + 15 * rh
    draw.rectangle([x - 2, y, x + colw + 2, y + rh], fill=INK)
    draw.text((x + 8, y + 2), "50 STORIES  •  10 REGIONS  •  25 NOV 2026", font=F_FIG, fill=(255, 255, 255))

def draw_footer(draw):
    draw.rectangle([0, 600, W, H], fill=INK)
    draw.text((12, 608), "Sources: Reuters  •  AP  •  BBC  •  CNN  •  Xinhua  •  Korea Exchange  •  pm.gov.au",
              font=F_FOOT, fill=(255, 255, 255))
    draw.text((12, 624), "All figures as reported on Wednesday 25 November 2026. Claims marked CL are single-source and unverified.",
              font=F_FOOT, fill=(200, 205, 220))

def main():
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)
    draw_header(d)
    draw_heroes(d)
    draw_table(d)
    draw_footer(d)
    out = os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.png")
    img.save(out, optimize=True)
    print("stories:", 3 + len(TABLE))
    print("table rows:", len(TABLE))
    print("truncated headlines:", len(TRUNCATED), TRUNCATED)
    print("saved:", out, os.path.getsize(out), "bytes")

if __name__ == "__main__":
    main()
