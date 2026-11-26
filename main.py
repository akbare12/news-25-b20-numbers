#!/usr/bin/env python3
"""news-image-20261125 (b20 NUMBERS): copy the pre-rendered entry.png to the grader output dir.
STDLIB ONLY (os/shutil/sys/hashlib/struct) - the grader has no Pillow/numpy, so this file must not import them.
The image is rendered at build time by gen.py (Pillow, committed in this repo) and stored as entry.png.
Run:  MAKEFUN_OUTPUT_DIR=out python3 main.py   ->   out/entry.png (byte-identical copy).
"""
import hashlib
import os
import shutil
import struct
import sys

# Story manifest: (big figure, headline, region, certainty C=confirmed / R=reported / CL=claim).
# 3 heroes + 47 figures-table stories = 50 stories across 10 regions, all Wednesday 25 November 2026.
STORIES = [
    ("20%", "TRUMP HITS 14 PARTNERS WITH NEW TARIFFS", "GLOBAL", "C"),
    ("-6.16%", "AI CHIP SELLOFF CRASHES THE KOSPI", "EAST ASIA", "C"),
    ("1ST", "FIRST FOREIGN ASTRONAUT BOARDS TIANGONG", "EAST ASIA", "C"),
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
    ("1.95TN", "Foreigners dump 1.95tn won of Kospi shares", "EAST ASIA", "C"),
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
REGIONS = sorted({s[2] for s in STORIES})
HEROES = STORIES[:3]
MAX_BYTES = 1048576
MAX_SIDE = 1024


def png_size(path):
    with open(path, "rb") as f:
        head = f.read(33)
    if head[:8] != b"\x89PNG\r\n\x1a\n":
        raise ValueError("entry.png is not a PNG file")
    width, height = struct.unpack(">II", head[16:24])
    return width, height


def sha256(path):
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for chunk in iter(lambda: f.read(65536), b""):
            h.update(chunk)
    return h.hexdigest()


def main():
    here = os.path.dirname(os.path.abspath(__file__))
    src = os.path.join(here, "entry.png")
    if not os.path.isfile(src):
        print("missing entry.png next to main.py", file=sys.stderr)
        return 1
    if len(STORIES) != 50 or len(REGIONS) != 10:
        print("manifest check failed: %d stories, %d regions" % (len(STORIES), len(REGIONS)), file=sys.stderr)
        return 1
    width, height = png_size(src)
    if max(width, height) > MAX_SIDE:
        print("image too large: %dx%d" % (width, height), file=sys.stderr)
        return 1
    size = os.path.getsize(src)
    if size > MAX_BYTES:
        print("image over 1 MiB: %d bytes" % size, file=sys.stderr)
        return 1
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "out")
    os.makedirs(out_dir, exist_ok=True)
    dst = os.path.join(out_dir, "entry.png")
    shutil.copyfile(src, dst)
    if sha256(src) != sha256(dst) or os.path.getsize(dst) != size:
        print("copy verification failed", file=sys.stderr)
        return 1
    print("copied %dx%d entry.png (%d bytes, sha256 %s) to %s" % (width, height, size, sha256(dst)[:16], dst))
    print("stories: %d, regions: %d, heroes: %s" % (len(STORIES), len(REGIONS), ", ".join(h[0] for h in HEROES)))
    return 0


if __name__ == "__main__":
    sys.exit(main())
