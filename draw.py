#!/usr/bin/env python3
"""Draw the Nov 26 2026 news-image entry in code (PIL, flat vector scenes).

Canvas 1024x1024, black ink on white paper, one red accent. All text and
figures come from the verified story list in stories.md (12 leads + 24
briefs + DATE CHECK footer). No photos, no AI imagery.
"""
import textwrap
from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
OUT = "entry.png"

BOLD = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
REG = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"

INK = (20, 20, 20)
PAPER = (255, 255, 255)
RED = (178, 34, 34)
GREY = (110, 110, 110)
LIGHT = (242, 242, 242)
BLUE = (31, 56, 100)
SKY = (70, 110, 160)
GOLD = (176, 132, 40)

def fb(size):
    return ImageFont.truetype(BOLD, size)

def fr(size):
    return ImageFont.truetype(REG, size)

def wrap(draw, text, font, max_w):
    """Greedy word wrap by measured width; returns list of lines."""
    words = text.split(" ")
    lines, cur = [], ""
    for w in words:
        trial = (cur + " " + w).strip()
        if draw.textlength(trial, font=font) <= max_w:
            cur = trial
        else:
            if cur:
                lines.append(cur)
            cur = w
    if cur:
        lines.append(cur)
    return lines

BADGE_FILL = {
    "CONFIRMED": (20, 20, 20),
    "OFFICIAL": (31, 56, 100),
    "REPORTED": (110, 110, 110),
    "CLAIM": (178, 34, 34),
}

def draw_badge(draw, x_right, y, badge):
    """Right-aligned badge box; returns its left edge."""
    f = fb(9)
    tw = draw.textlength(badge, font=f)
    bw = int(tw) + 10
    x0 = x_right - bw
    draw.rectangle([x0, y, x_right, y + 13], fill=BADGE_FILL[badge])
    draw.text((x0 + 5, y + 2), badge, font=f, fill=(255, 255, 255))
    return x0

# ---------------------------------------------------------------- scenes
# Each scene draws inside (x, y, w, h) with flat shapes. Scenes are small
# (band height ~24px), so keep them simple: a few bold shapes each.
import math

def scene_storm(d, x, y, w, h):
    cx, cy = x + w // 2 - 50, y + h // 2 - 2
    d.ellipse([cx - 26, cy - 9, cx + 4, cy + 7], fill=(60, 60, 60))
    d.ellipse([cx - 10, cy - 12, cx + 26, cy + 6], fill=(40, 40, 40))
    d.ellipse([cx + 6, cy - 7, cx + 34, cy + 7], fill=(60, 60, 60))
    for i, rx in enumerate(range(cx - 20, cx + 32, 12)):
        d.line([rx, cy + 9, rx - 3, cy + 17], fill=SKY, width=2)
    d.polygon([(cx + 42, cy - 10), (cx + 36, cy + 2), (cx + 42, cy + 2),
               (cx + 36, cy + 14), (cx + 48, cy - 2), (cx + 42, cy - 2)],
              fill=(230, 180, 30))
    px = x + w - 22
    d.line([px, y + 2, px + 6, y + h - 2], fill=INK, width=3)
    d.line([px - 7, y + 5, px + 11, y + 7], fill=INK, width=2)

def scene_bank(d, x, y, w, h):
    bx, by = x + 8, y + 3
    bw, bh = 104, h - 6
    d.polygon([(bx, by + 7), (bx + bw // 2, by), (bx + bw, by + 7)], fill=BLUE)
    d.rectangle([bx, by + 7, bx + bw, by + bh], fill=(230, 230, 228))
    d.rectangle([bx, by + 7, bx + bw, by + bh], outline=BLUE, width=2)
    for i in range(4):
        cx = bx + 12 + i * 24
        d.rectangle([cx, by + 11, cx + 9, by + bh - 3], fill=BLUE)
    d.rectangle([bx - 3, by + bh - 3, bx + bw + 3, by + bh], fill=BLUE)
    d.text((bx + bw + 10, by - 1), "3.25%", font=fb(19), fill=RED)
    ax = bx + bw + 14
    d.line([ax, by + bh - 2, ax + 22, by + bh - 2, ax + 22, by + 9],
           fill=RED, width=3)
    d.polygon([(ax + 17, by + 6), (ax + 27, by + 6), (ax + 22, by - 1)],
              fill=RED)

def scene_rocket(d, x, y, w, h):
    rx, ry = x + 26, y + 1
    d.polygon([(rx + 10, ry), (rx + 18, ry + 8), (rx + 18, ry + 17),
               (rx + 10, ry + 22), (rx + 2, ry + 17), (rx + 2, ry + 8)],
              fill=INK)
    d.ellipse([rx + 7, ry + 6, rx + 13, ry + 12], fill=SKY)
    d.polygon([(rx + 2, ry + 15), (rx - 6, ry + 21), (rx + 2, ry + 19)],
              fill=RED)
    d.polygon([(rx + 18, ry + 15), (rx + 26, ry + 21), (rx + 18, ry + 19)],
              fill=RED)
    d.polygon([(rx + 7, ry + 22), (rx + 10, ry + 25), (rx + 13, ry + 22)],
              fill=(230, 180, 30))
    gx, gy = x + w - 66, y + h - 18
    d.rectangle([gx, gy, gx + 44, gy + 16], fill=RED)
    d.rectangle([gx + 19, gy - 3, gx + 25, gy + 16], fill=(230, 180, 30))
    d.rectangle([gx, gy - 3, gx + 44, gy + 1], fill=(230, 180, 30))

def scene_atom(d, x, y, w, h):
    cx, cy = x + 52, y + h // 2
    d.ellipse([cx - 26, cy - 7, cx + 26, cy + 7], outline=(90, 90, 90), width=2)
    d.ellipse([cx - 7, cy - 11, cx + 7, cy + 11], outline=(31, 56, 100), width=2)
    d.ellipse([cx - 20, cy - 11, cx + 20, cy + 11], outline=(178, 34, 34), width=2)
    d.ellipse([cx - 4, cy - 4, cx + 4, cy + 4], fill=INK)
    for i in range(3):
        cx0 = x + 118 + i * 40
        d.rectangle([cx0, y + 4, cx0 + 26, y + h - 4], fill=(200, 200, 198))
        d.rectangle([cx0, y + 4, cx0 + 26, y + h - 4], outline=INK, width=2)
        d.rectangle([cx0 + 3, y + 8, cx0 + 23, y + 11], fill=SKY)
        d.rectangle([cx0 + 3, y + h - 11, cx0 + 23, y + h - 8], fill=SKY)

def scene_drone(d, x, y, w, h):
    cx, cy = x + w // 2 - 30, y + h // 2
    d.rectangle([cx - 22, cy - 4, cx + 22, cy + 4], fill=INK)
    d.rectangle([cx - 5, cy - 8, cx + 5, cy + 8], fill=INK)
    for sx in (-26, 26):
        d.line([cx + sx - 12, cy - 9, cx + sx + 12, cy - 9], fill=INK, width=3)
        d.line([cx + sx - 12, cy + 9, cx + sx + 12, cy + 9], fill=INK, width=3)
    d.ellipse([cx - 3, cy + 9, cx + 3, cy + 14], fill=RED)
    bx, by = x + w - 38, cy
    for ang in range(0, 360, 45):
        r1 = 12 if ang % 90 == 0 else 6
        a = math.radians(ang)
        d.line([bx, by, bx + r1 * math.cos(a), by + r1 * math.sin(a)],
               fill=(230, 180, 30), width=3)
    d.ellipse([bx - 4, by - 4, bx + 4, by + 4], fill=(230, 180, 30))
    fx = x + 6
    for i, col in enumerate([(0, 140, 60), (255, 255, 255), (200, 30, 30)]):
        d.rectangle([fx + i * 9, y + 2, fx + i * 9 + 9, y + 14], fill=col,
                    outline=INK)

def scene_football(d, x, y, w, h):
    cx, cy = x + 56, y + h // 2
    d.ellipse([cx - 34, cy - 10, cx + 34, cy + 10], fill=(120, 70, 30))
    d.line([cx - 18, cy, cx + 18, cy], fill=(255, 255, 255), width=2)
    for dx in (-10, -3, 4, 11):
        d.line([cx + dx, cy - 4, cx + dx, cy + 4], fill=(255, 255, 255), width=2)
    gx = x + w - 62
    d.line([gx, y + 3, gx, y + h - 3], fill=INK, width=3)
    d.line([gx + 38, y + 3, gx + 38, y + h - 3], fill=INK, width=3)
    d.line([gx, y + 5, gx + 38, y + 5], fill=INK, width=3)

def scene_mine(d, x, y, w, h):
    d.rectangle([x + 10, y + 2, x + 84, y + h - 2], fill=(40, 40, 40))
    d.rectangle([x + 10, y + 2, x + 84, y + h - 2], outline=INK, width=2)
    for i in range(2):
        d.line([x + 10, y + 8 + i * 8, x + 84, y + 8 + i * 8],
               fill=(90, 90, 90), width=2)
    d.line([x + 47, y + 2, x + 47, y + h - 2], fill=(230, 180, 30), width=2)
    hx, hy = x + 140, y + h // 2 + 2
    d.pieslice([hx - 22, hy - 12, hx + 22, hy + 12], 180, 360, fill=(230, 180, 30))
    d.rectangle([hx - 25, hy + 8, hx + 25, hy + 12], fill=(230, 180, 30))
    d.rectangle([hx - 3, hy - 16, hx + 3, hy - 9], fill=INK)
    d.line([x + w - 26, y + 2, x + w - 26, y + h - 7], fill=INK, width=2)
    d.ellipse([x + w - 31, y + h - 10, x + w - 21, y + h - 2], outline=INK, width=2)

def scene_oil(d, x, y, w, h):
    bx, by = x + 12, y + 3
    d.rectangle([bx, by, bx + 40, by + h - 6], fill=INK)
    d.rectangle([bx, by + 6, bx + 40, by + 9], fill=(60, 60, 60))
    d.rectangle([bx, by + h - 12, bx + 40, by + h - 9], fill=(60, 60, 60))
    px, py = x + 100, y + 4
    d.polygon([(px, py + 16), (px + 7, py), (px + 14, py + 16)], fill=INK)
    d.line([px - 5, py + 2, px + 52, py + 8], fill=INK, width=4)
    d.line([px + 52, py + 8, px + 52, py + 18], fill=INK, width=2)
    d.rectangle([px + 45, py + 18, px + 59, py + 23], fill=RED)
    ax = x + w - 40
    d.line([ax, y + h - 4, ax, y + 6], fill=RED, width=4)
    d.polygon([(ax - 7, y + 11), (ax + 7, y + 11), (ax, y + 1)], fill=RED)

def scene_chart(d, x, y, w, h):
    sx, sy = x + w - 30, y + 9
    d.ellipse([sx - 8, sy - 8, sx + 8, sy + 8], fill=(230, 180, 30))
    pts = [(x + 8, y + h - 6), (x + 56, y + h - 14), (x + 100, y + h - 9),
           (x + 144, y + h - 18), (x + 188, y + 8)]
    d.line(pts, fill=RED, width=3)
    d.polygon([(x + 183, y + 4), (x + 193, y + 4), (x + 188, y + 13)], fill=RED)
    d.line([x + 8, y + h - 3, x + w - 8, y + h - 3], fill=GREY, width=1)
    for px, py in pts[1:-1]:
        d.ellipse([px - 3, py - 3, px + 3, py + 3], fill=INK)

def scene_ballot(d, x, y, w, h):
    bx, by = x + 14, y + 6
    d.rectangle([bx, by, bx + 60, by + h - 9], fill=(230, 230, 228),
                outline=INK, width=2)
    d.rectangle([bx + 19, by - 2, bx + 41, by + 3], fill=INK)
    d.polygon([(bx + 22, by + 15), (bx + 29, by + 21), (bx + 41, by + 8)],
              fill=RED)
    d.line([bx + 12, by + 18, bx + 26, by + 18], fill=GREY, width=2)
    fx = x + 118
    d.line([fx, y + 2, fx, y + h - 3], fill=INK, width=3)
    d.polygon([(fx, y + 2), (fx + 64, y + 8), (fx, y + 15)], fill=RED)
    d.polygon([(fx, y + 15), (fx + 64, y + 21), (fx, y + 27)], fill=(31, 56, 100))

def scene_clinic(d, x, y, w, h):
    cx, cy = x + 44, y + h // 2
    r = h // 2 - 2
    d.ellipse([cx - r, cy - r, cx + r, cy + r], fill=(255, 255, 255),
              outline=RED, width=3)
    d.rectangle([cx - 3, cy - r + 3, cx + 3, cy + r - 3], fill=RED)
    d.rectangle([cx - r + 3, cy - 3, cx + r - 3, cy + 3], fill=RED)
    for vx, vy, vr in [(x + 118, y + 8, 7), (x + 152, y + 17, 6),
                       (x + 186, y + 8, 7), (x + 220, y + 17, 5)]:
        d.ellipse([vx - vr, vy - vr, vx + vr, vy + vr], outline=BLUE, width=2)
        for ang in range(0, 360, 60):
            a = math.radians(ang)
            d.line([vx + vr * math.cos(a), vy + vr * math.sin(a),
                    vx + (vr + 3) * math.cos(a), vy + (vr + 3) * math.sin(a)],
                   fill=BLUE, width=2)

def scene_ship(d, x, y, w, h):
    sx, sy = x + 10, y + 6
    d.polygon([(sx, sy + 12), (sx + 132, sy + 12), (sx + 122, sy + 22),
               (sx + 10, sy + 22)], fill=BLUE)
    for i in range(3):
        d.rectangle([sx + 14 + i * 37, sy, sx + 44 + i * 37, sy + 12],
                    fill=(200 - i * 20, 60 + i * 10, 40))
    d.rectangle([sx + 138, sy - 2, sx + 141, sy + 12], fill=INK, width=2)
    wx = x + w - 30
    d.line([wx, y + h - 3, wx, y + 4], fill=GOLD, width=2)
    for i in range(3):
        wy = y + 6 + i * 6
        d.ellipse([wx - 7, wy, wx - 1, wy + 5], fill=GOLD)
        d.ellipse([wx + 1, wy, wx + 7, wy + 5], fill=GOLD)
    d.line([x, y + h - 2, x + w, y + h - 2], fill=SKY, width=2)

SCENES = [scene_storm, scene_bank, scene_rocket, scene_atom, scene_drone,
          scene_football, scene_mine, scene_oil, scene_chart, scene_ballot,
          scene_clinic, scene_ship]

# ---------------------------------------------------------------- data
# Headlines exact from stories.md; summaries condensed to fit two lines.

LEADS = [
    ("1 · USA · WEATHER", "THANKSGIVING STORM BATTERS EAST COAST",
     "Thanksgiving nor'easter: gusts to 70 mph, 680,000+ without power, "
     "400+ flights cancelled.", "Reuters", "CONFIRMED"),
    ("2 · SOUTH KOREA · MARKETS", "BANK OF KOREA HIKES TO 3.25%",
     "Base rate 3.00% \u2192 3.25% in a 5\u20132 vote, highest since Oct 2024; "
     "2027 growth seen at 4.1%.", "Bank of Korea", "OFFICIAL"),
    ("3 · USA · TECH", "MUSK: A SPACEX SHARE FOR EVERY CHILD, EVERY YEAR",
     "One SpaceX share for every US child every year \u2014 on top of "
     "Wednesday's two-share pledge.", "Reuters, Korea Times", "REPORTED"),
    ("4 · NORTH KOREA · DEFENCE", "KIM ORDERS WIDER NUCLEAR DEPLOYMENT",
     "Kim tours nuclear plants, calls wider tactical nuclear deployment "
     "\u201ccrucial and urgent\u201d.", "Reuters / KCNA", "REPORTED"),
    ("5 · KUWAIT · SECURITY", "IRANIAN DRONE KILLS TWO ITALIANS IN KUWAIT",
     "Two Italian technicians killed in an Iranian drone attack; Italy's "
     "foreign minister confirms.", "Reuters", "CONFIRMED"),
    ("6 · USA · SPORT", "BEARS BEAT LIONS 39\u201335 IN THANKSGIVING THRILLER",
     "Bears edge Lions 39\u201335: winning TD, 3 seconds left; 1,007 yards; "
     "Gibbs 205 yards, 3 TDs.", "ESPN, Sportradar", "CONFIRMED"),
    ("7 · INDONESIA · DISASTER", "ILLEGAL GOLD MINE: 16 DEAD, 10 MISSING",
     "Flooded gold mine at Pongkor, Bogor: 16 bodies recovered, 10 missing; "
     "325 rescuers at work.", "Reuters, AP", "REPORTED"),
    ("8 · MARKETS · ENERGY", "OIL RISES ON SUPPLY FEARS",
     "Brent $94.81, WTI $84.24 in early Thursday trade on supply concerns.",
     "Reuters", "CONFIRMED"),
    ("9 · ASIA · MARKETS", "ASIA SHARES RALLY",
     "Nikkei +1.6%, Kospi +1.9%, Hang Seng +1.7% as dip-buyers return.", "Reuters", "CONFIRMED"),
    ("10 · GUINEA-BISSAU · POLITICS", "ELECTIONS DELAYED TO 2028",
     "Military rulers delay presidential and legislative elections by "
     "~2 years, to November 2028.", "Reuters", "CONFIRMED"),
    ("11 · DR CONGO · HEALTH", "EBOLA TOPS 12,000 CASES",
     "Government data: 12,021 cases, 5,904 deaths \u2014 the second-largest "
     "Ebola outbreak on record.", "Reuters", "CONFIRMED"),
    ("12 · UKRAINE · WAR", "RUSSIA HITS TWO GRAIN SHIPS OFF ODESA",
     "Overnight attack on two foreign grain ships carrying 100,000+ tonnes, "
     "per Ukraine's PM.", "Reuters", "REPORTED"),
]

BRIEFS = [
    ("S&P puts Nvidia on downgrade watch, warning its board may be compromised; shares ended Wed \u22123.9% at $149.30.", "Reuters", "REPORTED"),
    ("US chip curbs slow Chinese AI: Z.AI's GLM-5.5 delayed; Moonshot's Kimi K4 may slip to mid-2027.", "Reuters", "REPORTED"),
    ("US officials divided over spying claims around Jensen Huang: FBI sees no evidence; CIA more nuanced.", "Reuters", "REPORTED"),
    ("Trump uses Thanksgiving message to attack liberals, immigrants and a federal agency.", "Reuters", "REPORTED"),
    ("Kenya cult leader Paul Mackenzie, serving 200 years for murder, convicted in Mombasa of terrorism charges.", "Reuters", "CONFIRMED"),
    ("Iraq closes two KRG border crossings, al-Waleed (Syria) and Bashta (Iran).", "Reuters", "REPORTED"),
    ("Bangladesh garment protests: wage hike misses worker demands; police use tear gas.", "Reuters", "REPORTED"),
    ("US Treasury and Qatar working on separate bridge loans to clear Venezuela's regional development bank arrears, sources say.", "Reuters", "REPORTED"),
    ("Pakistan, Saudi Arabia and Turkey to hold \u201cMecca alliance\u201d defence meeting in Islamabad 27\u201328 Nov, sources say.", "Reuters", "REPORTED"),
    ("Italy asks Germany to intervene over Henkel's Ferentino plant closure, affecting 102 workers.", "Reuters", "REPORTED"),
    ("Australia Q3 business investment +12.2%, far above the 4.4% forecast.", "Reuters", "CONFIRMED"),
    ("Tariff fallout: Japan calls the US plan \u201cregrettable\u201d; China rejects the accusations; India is examining the notice.", "Reuters", "REPORTED"),
    ("Budget carrier Norse Atlantic suspends all flights, flags bankruptcy risk.", "Reuters", "REPORTED"),
    ("New York court upholds Mayor Mamdani's rent freeze.", "Reuters", "REPORTED"),
    ("US Army declares success in detonating a lead-explosives stockpile in Iowa (blast was Wed; 350 farms may face lead fallout).", "Reuters", "OFFICIAL"),
    ("Hong Kong marks the first anniversary of the Wang Fui fire that killed 168.", "Reuters / AP", "REPORTED"),
    ("Pacific trade bloc CPTPP and ASEAN meet in Vietnam as the US tariff salvo lands.", "Reuters", "REPORTED"),
    ("Zelensky warns Russia is planning a new mass strike; Ukraine hits a Krasnodar refinery and a Transneft depot overnight.", "Reuters", "REPORTED"),
    ("Thanksgiving turkey prices up 12% to a record $2 per pound.", "Reuters", "CONFIRMED"),
    ("Gold eases to $3,566/oz; dollar index 103.71 as Treasury yields slide.", "Reuters", "CONFIRMED"),
    ("St. Louis gets 7.3 in of snow \u2014 its fifth-biggest November storm; 11 in in Arnold, Missouri.", "Fox Weather", "REPORTED"),
    ("Some brands say no thanks to Black Friday as shoppers pull back.", "Reuters", "REPORTED"),
    ("Thanksgiving travel snarled: 400+ US flights cancelled, ~1,600 delayed by early Thu afternoon.", "Reuters / FlightAware", "CONFIRMED"),
    ("Wall Street futures edge up early Thu: S&P +0.5%, Nasdaq +0.4%.", "Reuters", "CONFIRMED"),
]

EXCLUDED = (
    "COP31 collapse, no deal \u2014 Sun 22 Nov \u00b7 Nvidia reinstates Jensen Huang \u2014 Mon 23 Nov \u00b7 "
    "Shanghai party chief Chen Jining probed; Huawei convicted (10 of 12 counts) \u2014 Tue 24 Nov \u00b7 "
    "Trump turkey pardon; US tariff proposals on 14 partners; Macy's parade postponed; Egypt fuel-tanker "
    "fire (31 killed); birthright-citizenship ruling; Netanyahu judges' recommendation; Ramaphosa court "
    "win; Kyiv shopping-centre strike; Shenzhou-24 launch \u2014 all Wed 25 Nov \u00b7 Houthi claim of "
    "hitting Ras Tanura refinery \u2014 Wed 25 Nov (only the Thu oil-price rise is 26 Nov news)"
)

FOOTER_LINE = ("Every story here happened, or was first reported, on Thursday 26 November 2026 "
                "(local time where it happened). Pictures drawn in code, not photos.")

LEGEND = ("BADGES \u2014 CONFIRMED: 2+ outlets \u00b7 OFFICIAL: on the record \u00b7 "
          "REPORTED: one outlet \u00b7 CLAIM: one side's word")

# ---------------------------------------------------------------- draw
def main():
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)
    M = 14
    CW = W - 2 * M  # 996

    # --- masthead ---
    y = 8
    d.text((M, y), "THE WORLD IN ONE DAY", font=fb(23), fill=INK)
    y = 34
    d.text((M, y), "THURSDAY, 26 NOVEMBER 2026", font=fb(44), fill=INK)
    y = 82
    d.text((M, y), "36 STORIES  \u00b7  10 REGIONS  \u00b7  12 FIELDS",
           font=fb(15), fill=INK)
    d.rectangle([M, 102, W - M, 104], fill=INK)
    d.rectangle([M, 106, W - M, 107], fill=INK)

    # --- red sub-headline strip ---
    sy = 112
    d.rectangle([M, sy, W - M, sy + 28], fill=RED)
    strip = ("THANKSGIVING STORM BATTERS US EAST COAST  \u00b7  "
             "BANK OF KOREA HIKES TO 3.25%  \u00b7  "
             "MUSK: A SPACEX SHARE FOR EVERY CHILD, EVERY YEAR")
    f_strip = fb(13)
    while d.textlength(strip, font=f_strip) > CW - 16 and f_strip.size > 8:
        f_strip = fb(f_strip.size - 1)
    tw = d.textlength(strip, font=f_strip)
    print("strip font size:", f_strip.size, "width:", round(tw))
    d.text(((W - tw) / 2, sy + 7), strip, font=f_strip, fill=(255, 255, 255))

    # --- lead grid: 3 cols x 4 rows, dynamic row heights ---
    gap = 6
    col_w = (CW - 2 * gap) // 3  # 328
    grid_x0 = M
    grid_y = 146
    f_tag, f_head, f_sum, f_src = fb(10), fb(15), fr(12), fr(10)
    card_pad = 8
    inner_w = col_w - 2 * card_pad

    # measure each card's needed height
    cards = []
    for i, (tag, head, summ, src, badge) in enumerate(LEADS):
        hl = wrap(d, head, f_head, inner_w)
        sl = wrap(d, summ, f_sum, inner_w)
        assert len(hl) <= 2, f"headline too long: {head} -> {hl}"
        assert len(sl) <= 2, f"summary too long: {summ} -> {sl}"
        h = 48 + len(hl) * 15 + len(sl) * 13
        cards.append((tag, head, hl, summ, sl, src, badge, h))

    row_h = []
    for r in range(4):
        row_h.append(max(cards[r * 3 + c][7] for c in range(3)))
    grid_h = sum(row_h) + 3 * gap
    print("row heights:", row_h, "grid height:", grid_h,
          "grid ends at", grid_y + grid_h)

    cy = grid_y
    for r in range(4):
        cx = grid_x0
        for c in range(3):
            i = r * 3 + c
            tag, head, hl, summ, sl, src, badge, ch = cards[i]
            rh = row_h[r]
            d.rectangle([cx, cy, cx + col_w, cy + rh], outline=(150, 150, 150),
                        width=1)
            # scene band
            d.rectangle([cx + 1, cy + 1, cx + col_w - 1, cy + 25],
                        fill=LIGHT)
            SCENES[i](d, cx + 8, cy + 2, col_w - 16, 24)
            # tag + source + badge
            ty = cy + 29
            d.text((cx + card_pad, ty), tag, font=f_tag, fill=RED)
            bx = draw_badge(d, cx + col_w - card_pad, ty - 1, badge)
            tag_w = d.textlength(tag, font=f_tag)
            while True:
                sw = d.textlength(src, font=f_src)
                if card_pad + tag_w + 8 + sw + 6 <= bx - cx:
                    break
                src = src.split(" / ")[0].split(",")[0]
                if " " not in src and "," not in src:
                    break
            d.text((bx - 6 - sw, ty + 1), src, font=f_src, fill=GREY)
            # headline
            hy = cy + 43
            for j, ln in enumerate(hl):
                d.text((cx + card_pad, hy + j * 15), ln, font=f_head, fill=INK)
            # summary
            sy2 = hy + len(hl) * 15 + 2
            for j, ln in enumerate(sl):
                d.text((cx + card_pad, sy2 + j * 13), ln, font=f_sum, fill=INK)
            cx += col_w + gap
        cy += row_h[r] + gap
    grid_end = cy - gap

    # --- briefs ---
    by = grid_end + 10
    d.text((M, by), "THE REST OF THE DAY \u2014 24 BRIEFS", font=fb(15), fill=INK)
    f_leg = fb(10)
    lw = d.textlength(LEGEND, font=f_leg)
    d.text((W - M - lw, by + 3), LEGEND, font=f_leg, fill=GREY)
    by += 24
    d.rectangle([M, by, W - M, by + 1], fill=INK)
    by += 6

    f_br, f_brs = fr(12), fr(10)
    brief_col_w = (CW - 16) // 2  # 490
    rows = 12
    # measure worst brief line count
    brief_lines = []
    for text, src, badge in BRIEFS:
        full = text + "  \u2014 " + src + " \u00b7 " + badge
        lines = wrap(d, full, f_br, brief_col_w - 18)
        assert len(lines) <= 2, f"brief too long: {full} -> {lines}"
        brief_lines.append(lines)
    row_h_b = 25
    briefs_end = by + rows * row_h_b
    print("briefs end at", briefs_end)
    for idx, lines in enumerate(brief_lines):
        col = idx // rows
        row = idx % rows
        bx0 = M + col * (brief_col_w + 16)
        by0 = by + row * row_h_b
        d.text((bx0, by0), f"{idx + 1}.", font=fb(11), fill=RED)
        for j, ln in enumerate(lines):
            d.text((bx0 + 20, by0 + j * 13), ln, font=f_br, fill=INK)

    # --- DATE CHECK footer ---
    fy = briefs_end + 8
    f_fh, f_ft = fb(12), fr(11)
    excl_lines = wrap(d, EXCLUDED, f_ft, CW - 20)
    footer_h = 20 + len(excl_lines) * 13 + 6
    print("footer lines:", len(excl_lines), "footer height:", footer_h,
          "footer ends at", fy + footer_h)
    d.rectangle([M, fy, W - M, fy + footer_h], fill=RED)
    d.text((M + 10, fy + 4), "DATE CHECK \u2014 LEFT OUT AS EARLIER DAYS' NEWS:",
           font=f_fh, fill=(255, 255, 255))
    for j, ln in enumerate(excl_lines):
        d.text((M + 10, fy + 20 + j * 13), ln, font=f_ft, fill=(255, 255, 255))
    # footer line below the red strip
    fl_y = fy + footer_h + 4
    fl_lines = wrap(d, FOOTER_LINE, fr(10), CW)
    for j, ln in enumerate(fl_lines):
        d.text((M, fl_y + j * 12), ln, font=fr(10), fill=INK)
    print("page ends at", fl_y + len(fl_lines) * 12)

    img.save(OUT, optimize=True)
    print("saved", OUT)

if __name__ == "__main__":
    main()
