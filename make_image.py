#!/usr/bin/env python3
"""Draw the 28 November 2026 world-news summary image (1024x1024 PNG).

All drawing is done in code with PIL. No AI-generated imagery.
"""
import textwrap
from PIL import Image, ImageDraw, ImageFont

W = H = 1024
BG = (13, 27, 52)
HEADER = (18, 44, 84)
CARD = (245, 244, 238)
ACCENT = (214, 48, 49)
GOLD = (232, 180, 60)
INK = (22, 30, 46)
MUTED = (90, 96, 110)
WHITE = (255, 255, 255)

FONT_REG = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
FONT_BOLD = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"


def font(path, size):
    return ImageFont.truetype(path, size)


def wrap(draw, text, fnt, max_w):
    lines, cur = [], ""
    for word in text.split():
        trial = (cur + " " + word).strip()
        if draw.textlength(trial, font=fnt) <= max_w:
            cur = trial
        else:
            if cur:
                lines.append(cur)
            cur = word
    if cur:
        lines.append(cur)
    return lines


def draw_burst(d, cx, cy, r, color):
    # explosion / blast star
    pts = []
    import math
    for i in range(16):
        ang = math.pi * i / 8
        rr = r if i % 2 == 0 else r * 0.45
        pts.append((cx + rr * math.cos(ang), cy + rr * math.sin(ang)))
    d.polygon(pts, fill=color)
    d.ellipse([cx - r * 0.32, cy - r * 0.32, cx + r * 0.32, cy + r * 0.32],
              fill=(255, 255, 255))


def draw_missile(d, cx, cy):
    d.polygon([(cx - 55, cy + 18), (cx + 40, cy - 12), (cx + 55, cy - 4),
               (cx + 40, cy + 8)], fill=(120, 130, 145))
    d.polygon([(cx - 55, cy + 18), (cx - 70, cy + 30), (cx - 42, cy + 26)],
              fill=(214, 48, 49))
    d.polygon([(cx - 55, cy + 18), (cx - 70, cy + 6), (cx - 42, cy + 10)],
              fill=(214, 48, 49))
    # shield arc (interception) - kept inside the illustration box
    d.arc([cx + 8, cy - 38, cx + 68, cy + 38], 300, 60, fill=GOLD, width=5)
    d.ellipse([cx + 56, cy - 40, cx + 68, cy - 28], fill=GOLD)


def draw_drones(d, cx, cy):
    for dx, dy, s in [(-38, -14, 1.0), (0, 8, 1.15), (42, -20, 0.9)]:
        x, y = cx + dx, cy + dy
        d.ellipse([x - 16 * s, y - 6 * s, x + 16 * s, y + 6 * s], fill=(70, 80, 95))
        d.line([x - 24 * s, y - 8 * s, x + 24 * s, y - 8 * s], fill=(180, 190, 205), width=3)
        d.line([x - 24 * s, y + 8 * s, x + 24 * s, y + 8 * s], fill=(180, 190, 205), width=3)
        d.ellipse([x - 3, y - 3, x + 3, y + 3], fill=ACCENT)


def draw_ship(d, cx, cy):
    d.polygon([(cx - 60, cy + 6), (cx + 62, cy + 6), (cx + 48, cy + 30),
               (cx - 48, cy + 30)], fill=(40, 70, 110))
    d.rectangle([cx - 18, cy - 22, cx + 18, cy + 6], fill=(90, 110, 140))
    d.line([cx, cy - 42, cx, cy - 22], fill=(60, 70, 85), width=4)
    d.polygon([(cx, cy - 42), (cx + 26, cy - 32), (cx, cy - 26)], fill=ACCENT)


def draw_school(d, cx, cy):
    d.rectangle([cx - 52, cy - 18, cx + 52, cy + 28], fill=(178, 132, 80))
    d.polygon([(cx - 62, cy - 18), (cx, cy - 46), (cx + 62, cy - 18)], fill=ACCENT)
    d.rectangle([cx - 10, cy + 2, cx + 10, cy + 28], fill=(60, 45, 30))
    d.rectangle([cx - 42, cy - 8, cx - 22, cy + 8], fill=(200, 220, 240))
    d.rectangle([cx + 22, cy - 8, cx + 42, cy + 8], fill=(200, 220, 240))
    # smoke above (kept inside the box)
    for sx, sy, r in [(-28, -38, 8), (0, -42, 10), (28, -38, 8)]:
        d.ellipse([cx + sx - r, cy + sy - r, cx + sx + r, cy + sy + r],
                  fill=(120, 120, 125))


def draw_ballot(d, cx, cy):
    d.rectangle([cx - 48, cy - 34, cx + 48, cy + 34], fill=(255, 255, 255),
                outline=(40, 70, 110), width=4)
    d.line([cx - 34, cy - 16, cx - 34, cy + 20], fill=(180, 180, 180), width=2)
    d.line([cx - 34, cy - 2, cx + 34, cy - 2], fill=(180, 180, 180), width=2)
    d.line([cx - 30, cy + 8, cx - 18, cy + 18], fill=(30, 140, 70), width=6)
    d.line([cx - 18, cy + 18, cx + 6, cy - 12], fill=(30, 140, 70), width=6)
    d.ellipse([cx + 14, cy - 20, cx + 34, cy, ], fill=GOLD, outline=(180, 140, 30), width=2)


ITEMS = [
    ("AFGHANISTAN", "Blast near school kills 7 pupils",
     "Explosion at a mining-explosives store beside a school in Asadabad, Kunar. 7 pupils killed, up to 99 hurt.",
     "burst"),
    ("SAUDI ARABIA", "Houthi missiles intercepted",
     "Saudi-led coalition intercepts projectiles aimed at Riyadh, including a cruise missile. Houthis claim strikes on the airport and energy sites.",
     "missile"),
    ("RUSSIA-UKRAINE", "Russia claims 1,246 drones downed",
     "Moscow says it downed 1,246 Ukrainian drones overnight, over 400 near Moscow. Not independently verified. Kyiv says Russia launched 162 and it downed 141.",
     "drones"),
    ("GULF OF OMAN", "US fires on ship in Iran blockade",
     "US forces fire on the Palau-flagged Pacific Archer, which Washington says tried to break its blockade of Iran.",
     "ship"),
    ("MYANMAR", "Airstrike kills at least 30 at school",
     "Strike hits a school and monastery compound in a rebel-held village in Magway. At least 30 killed, including a baby and children.",
     "school"),
    ("TAIWAN", "Elections and nuclear referendum",
     "Local elections across 22 cities and counties, plus a referendum on reversing non-nuclear policy. China sends 33 warplanes and 8 warships nearby.",
     "ballot"),
]


def main():
    img = Image.new("RGB", (W, H), BG)
    d = ImageDraw.Draw(img)

    # Header panel
    d.rectangle([0, 0, W, 168], fill=HEADER)
    d.rectangle([0, 168, W, 176], fill=GOLD)
    f_title = font(FONT_BOLD, 54)
    f_date = font(FONT_BOLD, 30)
    f_sub = font(FONT_REG, 22)
    d.text((36, 26), "THE WORLD IN ONE DAY", font=f_title, fill=WHITE)
    d.text((36, 96), "Saturday 28 November 2026", font=f_date, fill=GOLD)
    d.text((36, 134), "Six stories from around the world, in one picture",
           font=f_sub, fill=(200, 210, 225))

    # Cards: 2 columns x 3 rows
    margin, gap = 24, 20
    cw = (W - 2 * margin - gap) // 2
    ch = (H - 176 - 2 * margin - 2 * gap - 36) // 3
    f_tag = font(FONT_BOLD, 19)
    f_head = font(FONT_BOLD, 24)
    f_body = font(FONT_REG, 20)

    for i, (tag, head, body, art) in enumerate(ITEMS):
        col, row = i % 2, i // 2
        x0 = margin + col * (cw + gap)
        y0 = 176 + margin + row * (ch + gap)
        x1, y1 = x0 + cw, y0 + ch
        d.rounded_rectangle([x0, y0, x1, y1], radius=14, fill=CARD)
        d.rectangle([x0, y0, x0 + 8, y1], fill=ACCENT)
        # illustration zone (top of card)
        ix, iy = x0 + 26, y0 + 12
        iw, ih = 150, 92
        d.rounded_rectangle([ix, iy, ix + iw, iy + ih], radius=10, fill=(226, 232, 240))
        cx, cy = ix + iw // 2, iy + ih // 2
        if art == "burst":
            draw_burst(d, cx, cy, 30, ACCENT)
        elif art == "missile":
            draw_missile(d, cx, cy)
        elif art == "drones":
            draw_drones(d, cx, cy - 8)
        elif art == "ship":
            draw_ship(d, cx, cy + 4)
        elif art == "school":
            draw_school(d, cx, cy + 6)
        elif art == "ballot":
            draw_ballot(d, cx, cy)
        # tag + headline to the right of illustration
        tx = ix + iw + 16
        d.text((tx, y0 + 16), tag, font=f_tag, fill=ACCENT)
        head_lines = wrap(d, head, f_head, x1 - tx - 18)
        for j, line in enumerate(head_lines):
            d.text((tx, y0 + 44 + j * 28), line, font=f_head, fill=INK)
        # body text below illustration and headline (never overlapping)
        by = max(y0 + 122, y0 + 44 + len(head_lines) * 28 + 8)
        for j, line in enumerate(wrap(d, body, f_body, cw - 52)[:4]):
            d.text((x0 + 26, by + j * 25), line, font=f_body, fill=MUTED)

    # Footer
    f_foot = font(FONT_REG, 18)
    d.text((36, H - 26), "Sources: AP, Reuters, RFE/RL, Japan Times  |  28 November 2026",
           font=f_foot, fill=(160, 170, 190))

    img.save("news.png", "PNG", optimize=True)
    print("saved news.png", img.size)


if __name__ == "__main__":
    main()
