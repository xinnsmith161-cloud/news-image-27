"""Original generator for 'The World', Friday 27 November 2026.

Draws a dense broadsheet-style newspaper page with Pillow, from the
story list below (headlines and decks written in this session from
web research). No network, no randomness, no external images: every
shape and letter is drawn here. Output is a deterministic 1024x1024
PNG, written next to this script as entry.png.
"""

from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
PAPER = (248, 244, 233)
INK = (17, 17, 17)
GREY = (74, 74, 74)
RULE = (150, 140, 120)
RED = (158, 27, 27)
NAVY = (22, 46, 79)
TEAL = (18, 90, 86)
GOLD = (176, 124, 22)

FONT_DIR = Path("/usr/share/fonts/truetype/liberation")


def font(name, size):
    path = FONT_DIR / name
    if path.exists():
        return ImageFont.truetype(str(path), size)
    raise FileNotFoundError(f"missing font: {path}")


MASTHEAD = font("LiberationSerif-Bold.ttf", 64)
KICKER = font("LiberationSans-Bold.ttf", 11)
DATE_FONT = font("LiberationSans-Bold.ttf", 16)
GLANCE_NUM = font("LiberationSerif-Bold.ttf", 17)
GLANCE_LAB = font("LiberationSans-Bold.ttf", 8)
LEAD_HEAD_FONT = font("LiberationSerif-Bold.ttf", 30)
LEAD_DECK_FONT = font("LiberationSerif-Regular.ttf", 14)
LEAD_KICK = font("LiberationSans-Bold.ttf", 11)
HEAD = font("LiberationSerif-Bold.ttf", 13)
DECK = font("LiberationSans-Regular.ttf", 10)
SECT = font("LiberationSans-Bold.ttf", 11)
CAPTION = font("LiberationSans-Italic.ttf", 9)
FOOT = font("LiberationSans-Regular.ttf", 9)

# (section, headline, deck) -- all copy written in this session.
STORIES = [
    ("MIDDLE EAST", "Drone attack in Kuwait kills two Italian technicians",
     "Died on 26 Nov at an air-defence site. Italy blamed Iranian drones; Iran denied any role."),
    ("MIDDLE EAST", "Strike on Saudi refinery kills worker, halts part of plant",
     "A projectile hit Aramco's Jazan refinery, killing a worker. The coalition blamed the Houthis."),
    ("MIDDLE EAST", "Houthis claim strikes on Ras Tanura and Red Sea ports",
     "It claimed hits on the largest refinery a day earlier; four drones were stopped, Riyadh said."),
    ("MIDDLE EAST", "Gaza strikes go on as Hamas weighs its response",
     "Israeli strikes continued across Gaza while Hamas weighed its reply to pressure to disarm."),
    ("MIDDLE EAST", "Trump: US is giving Iran every chance of a deal",
     "He said war with Iran could end \u2018whenever I want\u2019, after urging Putin to end aggression."),
    ("EUROPE", "EU summit ends with no budget deal; talks return in December",
     "Leaders failed to agree the 2028-34 budget. A fresh attempt is due on 17-18 December."),
    ("EUROPE", "De Cos chosen to lead the European Central Bank",
     "Spain's Pablo Hern\u00e1ndez de Cos succeeds Christine Lagarde, who leaves on 7 February 2027."),
    ("EUROPE", "EU puts off decision on \u20ac45bn loan for Ukraine",
     "Backed by 24 states, the plan was pushed to December after three states sought to opt out."),
    ("EUROPE", "Trump urges Putin to pull back aggression across Europe",
     "The appeal came after talks in China and was echoed by NATO chief Mark Rutte, leaders said."),
    ("EUROPE", "North Korea pauses missile deliveries to Russia, Kyiv says",
     "Kyiv said KN-23 ballistic missile shipments had been suspended. Moscow did not confirm it."),
    ("EUROPE", "Ukraine's war reaches ships off Finland and Libya",
     "Kyiv hit the Sparta II in the Baltic and ships at Benghazi; Italy warned on widening the war."),
    ("EUROPE", "Poland plans no-fly zone near its Ukraine border",
     "Warsaw would shoot down Russian aircraft if needed. NATO has not backed the plan."),
    ("EUROPE", "Zelensky: 3,100 drones and 92 missiles fired in a week",
     "The barrage hit the power grid as winter nears; Kyiv called it \u2018aerial terror\u2019."),
    ("EUROPE", "UK net migration falls to lowest level since 1997",
     "Net migration was 77,000 in the year to June, down from a record 944,000 in 2023, figures showed."),
    ("ASIA-PACIFIC", "New Zealand left hung as final count erases majority",
     "Luxon has 65 of 130 seats, one short. The seven-seat Opportunity Party now holds the balance."),
    ("ASIA-PACIFIC", "Tokyo inflation hits 16-month high, backing rate rise",
     "Core prices rose fastest this year as subsidies ended, backing a December rate rise."),
    ("ASIA-PACIFIC", "Chinese shares rebound after Beijing pledges support",
     "Blue chips rose 4.2% from their lowest since June 2025 as Beijing promised support."),
    ("ASIA-PACIFIC", "North Korean troops crossed the border 40 times, Seoul says",
     "Seoul recorded over 40 demarcation-line crossings in October and November, lawmakers heard."),
    ("ASIA-PACIFIC", "Garment workers clash with police over pay in Bangladesh",
     "Workers rejected a 36% wage rise as too little; factory protests turned into street clashes."),
    ("ASIA-PACIFIC", "Kim reportedly visits nuclear sites, urges more weapons",
     "The leader reportedly toured nuclear-ingredient facilities and urged faster weapons production."),
    ("AFRICA", "Congo Ebola cases pass 12,000 as fighting hits response",
     "Officials counted 12,021 cases and 5,904 deaths; fighting forced teams out of some areas."),
    ("AFRICA", "WHO backs trials of two new Ebola vaccines",
     "They target the rare Bundibugyo strain behind the outbreak, for which no approved vaccine exists."),
    ("AFRICA", "Guinea-Bissau rulers delay elections until 2028",
     "The transitional president postponed December's polls by almost two years, the BBC reported."),
    ("AFRICA", "Kenya court halts US-backed Ebola quarantine facility",
     "A judge stopped work at Laikipia base until the US deal is disclosed and the public consulted."),
    ("AFRICA", "Ex-governor Obado jailed 25 years for murder in Kenya",
     "Obado was sentenced over the killing of Sharon Otieno, ending a case that gripped Kenya."),
    ("AFRICA", "Death toll in Egypt fire rises to 31; driver detained",
     "The Al-Warraq blaze near Cairo killed 31 people; police detained a driver over the fire."),
    ("AMERICAS", "Costa Rica bars UN rapporteur at the border",
     "Francesca Albanese was denied entry over a security alert, drawing UN criticism."),
    ("AMERICAS", "Brazil leaves Milei off Lula inauguration guest list",
     "Argentina's president is not invited to the 5 January ceremony; he questioned Lula's election win."),
    ("AMERICAS", "Argentina bars central bank from funding government",
     "Congress approved the change as the economy shrank 1.8% in a quarter, entering recession."),
    ("AMERICAS", "Argentina approves $50bn gas export project",
     "Lawmakers backed an LNG scheme, one of the largest energy investments in the country's history."),
    ("AMERICAS", "Canada court weighs Quebec religious-symbols ban",
     "The top court heard a challenge to Bill 21, which bars some public workers from religious symbols."),
    ("AMERICAS", "Lula names banker Trabuco as finance minister",
     "The Bradesco chairman takes economic policy as Lula prepares for a fourth term in January."),
    ("UNITED STATES", "Nor'easter knocks out power to nearly a million",
     "Some 900,000 lost power at the peak; the Macy's parade was put off, a first in 100 years."),
    ("UNITED STATES", "Trump demands inquiry into \u2018fake\u2019 GDP figures",
     "He called the revision to 4.3%, from 3.4%, a \u2018massive, purposeful error\u2019, with no evidence."),
    ("UNITED STATES", "Trump signals he will work with Democrats",
     "After midterm losses, he told troops to expect a \u2018very bipartisan relationship\u2019 on health care."),
    ("UNITED STATES", "Judges refuse lasting bans on pro-Trump ads",
     "Courts in Washington and New York declined to extend blocks on taxpayer-funded spots."),
    ("UNITED STATES", "US delays review of its force posture in Europe",
     "Washington told NATO envoys it would come after a 1 December deadline, RFE/RL reported."),
    ("UNITED STATES", "Fed rate rise in December now seen as near-certain",
     "Futures put a quarter-point rise at 99% after strong growth data, with half-point talk fading."),
    ("BUSINESS, TECH & SPORT", "Stocks rally worldwide as AI sell-off pauses",
     "Nasdaq futures rose 2.8% as Asia and Europe gained after a bruising month for tech shares."),
    ("BUSINESS, TECH & SPORT", "Oil heads for first weekly gain in four weeks",
     "Brent held near $96.60 as Gulf attacks kept supply fears alive, despite a 17% November fall."),
    ("BUSINESS, TECH & SPORT", "SpaceX raises $44bn to buy Nvidia AI chips",
     "Financing led by Apollo and Goldman Sachs will buy Vera Rubin chips, due in early 2027."),
    ("BUSINESS, TECH & SPORT", "Nvidia pauses AI server shipments to South-East Asia",
     "Shipments to four countries were halted while the firm checks US export rules, reports said."),
    ("BUSINESS, TECH & SPORT", "Musk promises two SpaceX shares for every US child",
     "The gift, put at about $18bn, would go to under-18s with a claimed Trump Account, reports said."),
    ("BUSINESS, TECH & SPORT", "Bournemouth stay perfect in Europa League",
     "Ten men beat Celta 2-1 for a fifth straight win; Milan rallied from 2-0 down to win 4-2."),
    ("BUSINESS, TECH & SPORT", "Amazon workers plan Black Friday protests in 20 countries",
     "Staff and campaigners planned strikes and rallies on the biggest shopping day, unions said."),
]

LEAD_HEAD = "Tankers hit mines in the Strait of Hormuz as Gulf attacks widen"
LEAD_DECK = (
    "Iran's Revolutionary Guards said two tankers struck mines off Oman and caught fire; "
    "one carried over 2 million barrels of crude. Brent settled at $96.57, its best close "
    "since 6 November, as shipping through the chokepoint was disrupted."
)


def wrap(draw, text, fnt, width):
    words = text.split()
    lines, cur = [], ""
    for word in words:
        trial = f"{cur} {word}".strip()
        if draw.textlength(trial, font=fnt) <= width or not cur:
            cur = trial
        else:
            lines.append(cur)
            cur = word
    if cur:
        lines.append(cur)
    return lines


def text_h(draw, text, fnt, width, leading):
    return len(wrap(draw, text, fnt, width)) * leading


def draw_wrapped(draw, x, y, text, fnt, width, leading, fill=INK):
    for line in wrap(draw, text, fnt, width):
        draw.text((x, y), line, font=fnt, fill=fill)
        y += leading
    return y


def story_height(draw, width, headline, deck):
    return (
        text_h(draw, headline, HEAD, width, 13.5)
        + text_h(draw, deck, DECK, width, 10.5)
        + 3
    )


def section_color(name):
    return {
        "MIDDLE EAST": RED,
        "EUROPE": NAVY,
        "ASIA-PACIFIC": TEAL,
        "AFRICA": (122, 74, 14),
        "AMERICAS": (90, 40, 110),
        "UNITED STATES": (30, 30, 30),
        "BUSINESS, TECH & SPORT": GOLD,
    }[name]


def draw_section_header(draw, x, y, width, name):
    col = section_color(name)
    draw.rectangle([x, y + 2, x + 7, y + 13], fill=col)
    draw.text((x + 12, y), name, font=SECT, fill=INK)
    draw.line([x, y + 16, x + width, y + 16], fill=RULE, width=1)
    return y + 18


def draw_story(draw, x, y, width, headline, deck):
    y = draw_wrapped(draw, x, y, headline, HEAD, width, 13.5)
    y = draw_wrapped(draw, x, y, deck, DECK, width, 10.5, fill=GREY)
    return y + 3


def draw_tanker_panel(draw, x, y, w, h):
    draw.rectangle([x, y, x + w, y + h], fill=NAVY)
    draw.rectangle([x, y, x + w, y + 32], fill=(232, 148, 52))
    draw.ellipse([x + w - 50, y + 5, x + w - 26, y + 29], fill=(250, 220, 140))
    hx, hy = x + 24, y + 56
    draw.polygon([(hx, hy), (hx + 148, hy), (hx + 160, hy + 13), (hx + 8, hy + 13)], fill=(10, 12, 16))
    draw.rectangle([hx + 116, hy - 13, hx + 136, hy], fill=(10, 12, 16))
    draw.rectangle([hx + 38, hy - 8, hx + 60, hy], fill=(60, 60, 60))
    draw.rectangle([hx + 64, hy - 8, hx + 86, hy], fill=(60, 60, 60))
    fx, fy = hx + 94, hy - 5
    draw.polygon([(fx, fy), (fx + 10, fy - 19), (fx + 20, fy), (fx + 14, fy - 9)], fill=(240, 120, 20))
    draw.polygon([(fx + 5, fy), (fx + 10, fy - 10), (fx + 15, fy)], fill=(250, 200, 60))
    for mx in (x + 214, x + 246):
        my = y + 76
        draw.ellipse([mx - 6, my - 6, mx + 6, my + 6], fill=(20, 20, 20), outline=(220, 220, 220))
        for dx, dy in ((-8, 0), (8, 0), (0, -8), (0, 8), (-6, -6), (6, -6), (-6, 6), (6, 6)):
            draw.line([mx, my, mx + dx, my + dy], fill=(20, 20, 20), width=2)
    for wy in (y + h - 15, y + h - 7):
        for wx in range(x + 8, x + w - 8, 26):
            draw.arc([wx, wy, wx + 22, wy + 10], start=200, end=340, fill=(140, 180, 210), width=2)
    label = "STRAIT OF HORMUZ"
    lw = draw.textlength(label, font=KICKER)
    draw.text((x + 8, y + 6), label, font=KICKER, fill=(255, 255, 255))


def main():
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)
    mx = 22

    # --- masthead ---
    d.text((mx, 8), "FRIDAY EDITION", font=KICKER, fill=GREY)
    d.text((W - mx - 190, 8), "ONE IMAGE  \u2022  46 STORIES", font=KICKER, fill=GREY)
    title = "The World"
    tw = d.textlength(title, font=MASTHEAD)
    d.text(((W - tw) / 2, 20), title, font=MASTHEAD, fill=INK)
    d.line([mx, 92, W - mx, 92], fill=INK, width=3)
    d.line([mx, 96, W - mx, 96], fill=INK, width=1)

    # --- dateline bar ---
    d.rectangle([mx, 102, W - mx, 126], fill=INK)
    date_txt = "FRIDAY  27  NOVEMBER  2026"
    dw = d.textlength(date_txt, font=DATE_FONT)
    d.text(((W - dw) / 2, 107), date_txt, font=DATE_FONT, fill=(255, 255, 255))
    d.text((mx, 130), "The day's news, summed up in one page \u2014 every story as reported on the day.",
           font=CAPTION, fill=GREY)
    d.text((W - mx - 200, 130), "Vol. 1 \u2022 The one-day paper", font=CAPTION, fill=GREY)

    # --- at a glance ---
    glance = [
        ("$96.57", "BRENT CRUDE, THU. SETTLE"),
        ("12,021", "EBOLA CASES IN CONGO"),
        ("65 OF 130", "SEATS: NZ COALITION"),
        ("+2.8%", "NASDAQ FUTURES"),
        ("~900,000", "WITHOUT POWER IN US STORM"),
    ]
    gy, gh = 146, 34
    gw = (W - 2 * mx - 4 * 8) / 5
    for i, (num, lab) in enumerate(glance):
        gx = mx + i * (gw + 8)
        d.rectangle([gx, gy, gx + gw, gy + gh], outline=RULE, width=1)
        nw = d.textlength(num, font=GLANCE_NUM)
        d.text((gx + (gw - nw) / 2, gy + 3), num, font=GLANCE_NUM, fill=RED if i == 0 else INK)
        lw = d.textlength(lab, font=GLANCE_LAB)
        d.text((gx + (gw - lw) / 2, gy + 24), lab, font=GLANCE_LAB, fill=GREY)

    # --- lead ---
    ly = 186
    d.line([mx, ly, W - mx, ly], fill=INK, width=2)
    lead_w = 640
    d.text((mx, ly + 7), "LEAD  \u2014  THE GULF", font=LEAD_KICK, fill=RED)
    y = draw_wrapped(d, mx, ly + 24, LEAD_HEAD, LEAD_HEAD_FONT, lead_w, 33)
    y = draw_wrapped(d, mx, y + 3, LEAD_DECK, LEAD_DECK_FONT, lead_w, 17, fill=(40, 40, 40))
    px, pw, ph = mx + lead_w + 16, W - mx - (mx + lead_w + 16), 112
    draw_tanker_panel(d, px, ly + 7, pw, ph)
    cap_y = draw_wrapped(d, px, ly + 121, "Two tankers struck mines off Oman, Iran's Guards said.",
                         CAPTION, pw, 11, fill=GREY)
    lead_bottom = ly + 140
    d.line([mx, lead_bottom, W - mx, lead_bottom], fill=INK, width=2)

    # --- columns: sequential fill, measured heights ---
    col_top = lead_bottom + 8
    col_bottom = 988
    budget = col_bottom - col_top
    gutter = 12
    col_w = (W - 2 * mx - 3 * gutter) / 4
    col_x = [mx + i * (col_w + gutter) for i in range(4)]

    # --- columns: balanced contiguous partition, minimising the
    # tallest column, so no column overflows the page ---
    heights = [story_height(d, col_w, h, dk) for _, h, dk in STORIES]
    sections = [s for s, _, _ in STORIES]
    n = len(STORIES)

    def chunk_cost(a, b):
        cost = sum(heights[a:b])
        runs = 0
        for i in range(a, b):
            if i == a or sections[i] != sections[i - 1]:
                runs += 1
        return cost + 18 * runs

    best, best_max = None, None
    for b1 in range(1, n - 2):
        for b2 in range(b1 + 1, n - 1):
            for b3 in range(b2 + 1, n):
                costs = [chunk_cost(0, b1), chunk_cost(b1, b2),
                         chunk_cost(b2, b3), chunk_cost(b3, n)]
                m = max(costs)
                if best_max is None or m < best_max:
                    best, best_max = (b1, b2, b3), m
    b1, b2, b3 = best
    bounds = [(0, b1), (b1, b2), (b2, b3), (b3, n)]
    columns = []
    for a, b in bounds:
        items = []
        prev = None
        for i in range(a, b):
            if sections[i] != prev:
                items.append(("header", sections[i]))
                prev = sections[i]
            items.append(("story", STORIES[i][1], STORIES[i][2]))
        columns.append(items)
    print("column usage:", [round(chunk_cost(a, b), 1) for a, b in bounds],
          "budget", budget)
    print("column counts:", [len(col) for col in columns])

    for i, items in enumerate(columns):
        x = col_x[i]
        y = col_top
        for item in items:
            if item[0] == "header":
                y = draw_section_header(d, x, y, col_w, item[1])
            else:
                y = draw_story(d, x, y, col_w, item[1], item[2])
        if i < 3:
            d.line([x + col_w + gutter / 2, col_top, x + col_w + gutter / 2, col_bottom],
                   fill=RULE, width=1)

    # --- footer ---
    d.line([mx, 992, W - mx, 992], fill=INK, width=2)
    d.text((mx, 998), "Headlines written from reporting by Reuters, AP, AFP, The Guardian, BBC and others. Figures as reported on the day.",
           font=FOOT, fill=GREY)
    d.text((W - mx - 118, 998), "46 stories \u2022 7 sections", font=FOOT, fill=GREY)

    out = Path(__file__).resolve().parent / "entry.png"
    img.save(out, format="PNG", optimize=True)
    print(f"wrote {out} {out.stat().st_size} bytes")


if __name__ == "__main__":
    main()
