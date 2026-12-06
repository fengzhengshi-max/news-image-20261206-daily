#!/usr/bin/env python3
"""Today's News in One Image: Sunday 6 December 2026.

Draws a single newspaper-style front page (1024x1024 PNG) summing up the
world news of Sunday 6 December 2026, as first reported that day by the
Associated Press, Reuters and Agence France-Presse. The news is baked into
this file: the program runs with no network. Output: /output/entry.png.
"""
import os
from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
PAPER = (247, 243, 234)
INK = (22, 22, 22)
RULE = (22, 22, 22)
ACCENT = (158, 27, 24)
MUTED = (96, 90, 80)
CARD_BG = (255, 255, 255)
SKY = (176, 205, 224)
SEA = (38, 84, 112)

SERIF = "/usr/share/fonts/truetype/dejavu/DejaVuSerif.ttf"
SERIF_B = "/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf"
SANS = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
SANS_B = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"


def font(path, size):
    return ImageFont.truetype(path, size)


def wrap(draw, text, fnt, max_w):
    words = text.split()
    lines, cur = [], ""
    for word in words:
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


def draw_text_block(draw, x, y, lines, fnt, fill=INK, leading=None):
    if leading is None:
        leading = int(fnt.size * 1.28)
    for line in lines:
        draw.text((x, y), line, font=fnt, fill=fill)
        y += leading
    return y


def scene_hormuz(draw, x, y, w, h):
    """Dusk sea, tanker, smoke plumes and a jet silhouette."""
    draw.rectangle([x, y, x + w, y + h], fill=SKY)
    draw.ellipse([x + w - 78, y + 14, x + w - 18, y + 74], fill=(242, 196, 90))
    draw.rectangle([x, y + int(h * 0.62), x + w, y + h], fill=SEA)
    for i in range(3):
        yy = y + int(h * 0.62) + 8 + i * 12
        draw.line([x + 8, yy, x + w - 8, yy], fill=(120, 165, 190), width=2)
    # tanker hull and deck
    draw.rectangle([x + 18, y + int(h * 0.52), x + w - 60, y + int(h * 0.66)],
                   fill=(52, 52, 52))
    draw.rectangle([x + w - 96, y + int(h * 0.38), x + w - 66, y + int(h * 0.52)],
                   fill=(52, 52, 52))
    draw.rectangle([x + 30, y + int(h * 0.46), x + 66, y + int(h * 0.52)],
                   fill=(120, 120, 120))
    # smoke plumes
    for cx, cy, r in [(x + 60, y + 26, 16), (x + 84, y + 12, 20),
                      (x + w - 78, y + 30, 14)]:
        draw.ellipse([cx - r, cy - r, cx + r, cy + r], fill=(90, 88, 84))
        draw.ellipse([cx - r + 8, cy - r - 6, cx + r + 8, cy + r - 6],
                     fill=(110, 108, 102))
    # flame on the tanker deck
    draw.polygon([(x + 40, y + int(h * 0.52)), (x + 52, y + int(h * 0.30)),
                  (x + 64, y + int(h * 0.52))], fill=(232, 120, 40))
    draw.polygon([(x + 46, y + int(h * 0.52)), (x + 52, y + int(h * 0.40)),
                  (x + 58, y + int(h * 0.52))], fill=(245, 190, 60))
    # jet silhouette crossing the sky
    jx, jy = x + w - 190, y + 96
    draw.polygon([(jx, jy), (jx + 58, jy - 12), (jx + 66, jy - 4),
                  (jx + 18, jy + 10)], fill=(30, 30, 34))
    draw.polygon([(jx + 30, jy - 2), (jx + 44, jy - 22), (jx + 50, jy - 4)],
                 fill=(30, 30, 34))


def scene_columns(draw, x, y, w, h):
    """Courthouse columns under a flag stripe."""
    draw.rectangle([x, y, x + w, y + h], fill=(214, 206, 188))
    draw.rectangle([x, y, x + w, y + 22], fill=(158, 27, 24))
    for i in range(5):
        cx = x + 24 + i * ((w - 48) // 4)
        draw.rectangle([cx - 9, y + 34, cx + 9, y + h - 18], fill=(250, 248, 240))
        draw.rectangle([cx - 14, y + 30, cx + 14, y + 38], fill=(250, 248, 240))
        draw.rectangle([cx - 14, y + h - 22, cx + 14, y + h - 14],
                       fill=(250, 248, 240))
    draw.rectangle([x, y + h - 12, x + w, y + h], fill=(120, 110, 96))


def scene_tunnel(draw, x, y, w, h):
    """Road tunnel mouth with fire glow."""
    draw.rectangle([x, y, x + w, y + h], fill=(96, 92, 84))
    draw.pieslice([x + w // 2 - 52, y + 6, x + w // 2 + 52, y + h + 30],
                  180, 360, fill=(12, 12, 12))
    draw.polygon([(x + w // 2 - 26, y + h - 8), (x + w // 2 - 6, y + h - 52),
                  (x + w // 2 + 8, y + h - 30), (x + w // 2 + 26, y + h - 8)],
                 fill=(232, 120, 40))
    draw.polygon([(x + w // 2 - 12, y + h - 8), (x + w // 2, y + h - 34),
                  (x + w // 2 + 12, y + h - 8)], fill=(245, 190, 60))
    draw.rectangle([x, y + h - 8, x + w, y + h], fill=(60, 58, 52))
    for i in range(4):
        draw.line([x + 10 + i * 14, y + 12, x + 10 + i * 14, y + 30],
                  fill=(200, 196, 186), width=3)


def scene_mine(draw, x, y, w, h):
    """Mountain ridge and a mine headframe."""
    draw.rectangle([x, y, x + w, y + h], fill=(196, 178, 150))
    draw.polygon([(x, y + h), (x + w // 3, y + 12), (x + 2 * w // 3, y + h)],
                 fill=(122, 102, 78))
    draw.polygon([(x + w // 2, y + h), (x + 5 * w // 6, y + 26),
                  (x + w, y + h)], fill=(98, 82, 62))
    draw.polygon([(x + w // 3 - 14, y + 12), (x + w // 3 + 14, y + 12),
                  (x + w // 3, y + 30)], fill=(250, 250, 246))
    # headframe
    hx = x + w - 52
    draw.line([hx, y + h - 6, hx + 26, y + 22], fill=(40, 40, 40), width=4)
    draw.line([hx + 34, y + h - 6, hx + 8, y + 22], fill=(40, 40, 40), width=4)
    draw.line([hx, y + h - 6, hx + 34, y + h - 6], fill=(40, 40, 40), width=4)
    draw.rectangle([hx + 6, y + 14, hx + 28, y + 26], fill=(40, 40, 40))
    draw.rectangle([x, y + h - 6, x + w, y + h], fill=(70, 64, 54))


def scene_podium(draw, x, y, w, h):
    """White House podium with microphones and flag backdrop."""
    draw.rectangle([x, y, x + w, y + h], fill=(28, 52, 84))
    for i in range(7):
        stripe_y = y + 10 + i * 8
        draw.rectangle([x + 10, stripe_y, x + 58, stripe_y + 4],
                       fill=(255, 255, 255) if i % 2 == 0 else (178, 34, 34))
    draw.rectangle([x + 10, y + 10, x + 58, y + 34], fill=(28, 52, 84))
    draw.rectangle([x + w // 2 - 46, y + h - 44, x + w // 2 + 46, y + h],
                   fill=(96, 66, 40))
    draw.rectangle([x + w // 2 - 52, y + h - 52, x + w // 2 + 52, y + h - 44],
                   fill=(120, 84, 52))
    draw.line([x + w // 2 - 14, y + h - 52, x + w // 2 - 26, y + h - 78],
              fill=(30, 30, 30), width=3)
    draw.line([x + w // 2 + 14, y + h - 52, x + w // 2 + 26, y + h - 78],
              fill=(30, 30, 30), width=3)
    draw.ellipse([x + w // 2 - 30, y + h - 84, x + w // 2 - 22, y + h - 76],
                 fill=(30, 30, 30))
    draw.ellipse([x + w // 2 + 22, y + h - 84, x + w // 2 + 30, y + h - 76],
                 fill=(30, 30, 30))


def scene_fields(draw, x, y, w, h):
    """Blue sky over golden wheat fields, with a distant fence."""
    draw.rectangle([x, y, x + w, y + int(h * 0.45)], fill=(112, 158, 198))
    draw.ellipse([x + w - 46, y + 10, x + w - 14, y + 42], fill=(245, 214, 120))
    draw.rectangle([x, y + int(h * 0.45), x + w, y + h], fill=(212, 164, 62))
    for i in range(9):
        sx = x + 8 + i * ((w - 16) // 8)
        draw.line([sx, y + h - 6, sx + 4, y + int(h * 0.55)],
                  fill=(176, 132, 40), width=2)
    draw.line([x, y + int(h * 0.62), x + w, y + int(h * 0.62)],
              fill=(80, 70, 58), width=3)
    for i in range(6):
        px = x + 12 + i * ((w - 24) // 5)
        draw.line([px, y + int(h * 0.52), px, y + int(h * 0.72)],
                  fill=(80, 70, 58), width=3)


def card(draw, x, y, w, h, kicker, headline, body, source, scene):
    draw.rectangle([x, y, x + w, y + h], fill=CARD_BG, outline=(190, 182, 168))
    draw.rectangle([x, y, x + w, y + 5], fill=ACCENT)
    pad = 12
    cx, cy = x + pad, y + 14
    draw.text((cx, cy), kicker, font=font(SANS_B, 12), fill=ACCENT)
    cy += 20
    hl = wrap(draw, headline, font(SERIF_B, 20), w - 2 * pad)
    cy = draw_text_block(draw, cx, cy, hl, font(SERIF_B, 20), leading=24)
    cy += 4
    bl = wrap(draw, body, font(SANS, 14), w - 2 * pad)
    cy = draw_text_block(draw, cx, cy, bl, font(SANS, 14), fill=(52, 48, 44),
                         leading=18)
    scene_h = 64
    scene(draw, x + pad, y + h - scene_h - 26, w - 2 * pad, scene_h)
    draw.text((cx, y + h - 20), source, font=font(SANS, 12), fill=MUTED)


def main():
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)
    m = 28  # page margin

    # ---- masthead ----
    d.rectangle([m, 18, W - m, 22], fill=RULE)
    title = "THE WORLD TODAY"
    tf = font(SERIF_B, 62)
    tw = d.textlength(title, font=tf)
    d.text(((W - tw) / 2, 30), title, font=tf, fill=INK)
    sub = "SUNDAY, 6 DECEMBER 2026  •  WORLD NEWS IN ONE PAGE"
    sf = font(SANS_B, 17)
    sw = d.textlength(sub, font=sf)
    d.text(((W - sw) / 2, 108), sub, font=sf, fill=ACCENT)
    d.rectangle([m, 134, W - m, 138], fill=RULE)
    d.rectangle([m, 141, W - m, 143], fill=RULE)

    # ---- lead story ----
    lx, ly, lw, lh = m, 156, W - 2 * m, 300
    d.rectangle([lx, ly, lx + lw, ly + lh], fill=CARD_BG,
                outline=(190, 182, 168))
    d.rectangle([lx, ly, lx + lw, ly + 6], fill=ACCENT)
    tx = lx + 18
    d.text((tx, ly + 16), "LEAD  •  MIDDLE EAST", font=font(SANS_B, 13),
           fill=ACCENT)
    lead_head = wrap(d, "F-16 DOWN OVER THE STRAIT OF HORMUZ",
                   font(SERIF_B, 36), 520)
    hy = draw_text_block(d, tx, ly + 40, lead_head, font(SERIF_B, 36),
                         leading=42)
    lead_body = ("A US F-16 fighter jet went down over the Strait of "
                 "Hormuz and its pilot was pulled from the sea with help "
                 "from a drone boat, as explosions and fires were reported "
                 "aboard five oil tankers in the strait. A Saudi-led "
                 "coalition said it shot down a missile bound for Riyadh.")
    bl = wrap(d, lead_body, font(SANS, 17), 520)
    draw_text_block(d, tx, hy + 10, bl, font(SANS, 17), fill=(52, 48, 44),
                    leading=22)
    d.text((tx, ly + lh - 24),
           "Source: Associated Press / Reuters  •  6 December 2026",
           font=font(SANS, 13), fill=MUTED)
    scene_hormuz(d, lx + 566, ly + 16, 380, 268)

    # ---- smaller stories: 3 across, then 2 across ----
    gy = ly + lh + 14
    gw = W - 2 * m
    gap = 12
    cw3 = (gw - 2 * gap) // 3
    ch = 236
    card(d, m, gy, cw3, ch,
         "UNITED STATES",
         "Fort Hood shooter executed",
         "Former Army Major Nidal Hasan was executed by firing squad at "
         "Fort Hood, Texas, where he killed 13 people.",
         "Source: Associated Press  •  6 December 2026",
         scene_columns)
    card(d, m + cw3 + gap, gy, cw3, ch,
         "ASIA  •  DISASTER",
         "26 killed in China tunnel fire",
         "A blaze in an expressway tunnel in eastern China killed 26 "
         "people, the world's deadliest road tunnel fire.",
         "Source: Agence France-Presse  •  6 December 2026",
         scene_tunnel)
    card(d, m + 2 * (cw3 + gap), gy, cw3, ch,
         "SOUTH ASIA  •  SECURITY",
         "Pakistan mine attack ends: 8 hostages dead",
         "Pakistan said all the militants in the Reko Diq gold mine "
         "attack were killed, and eight hostages died in the rescue.",
         "Source: Associated Press  •  6 December 2026",
         scene_mine)

    gy2 = gy + ch + gap
    cw2 = (gw - gap) // 2
    card(d, m, gy2, cw2, ch,
         "UNITED STATES  •  POLITICS",
         "Trump names Waltz press secretary",
         "President Donald Trump picked UN Ambassador Mike Waltz as the "
         "next White House press secretary, starting 1 January 2027. "
         "Waltz said there is plenty of work to do at the UN.",
         "Source: Associated Press  •  6 December 2026",
         scene_podium)
    card(d, m + cw2 + gap, gy2, cw2, ch,
         "EUROPE  •  UKRAINE WAR",
         "600,000 Russian troops killed, UK spy chief says",
         "Britain's spy chief said over 600,000 Russian troops have "
         "been killed in Ukraine, as allies pressed for stronger "
         "defences.",
         "Source: Reuters  •  6 December 2026",
         scene_fields)

    # ---- footer ----
    fy = gy2 + ch + 14
    d.rectangle([m, fy, W - m, fy + 2], fill=RULE)
    foot = ("All stories first reported Sunday 6 December 2026 (UTC).  "
            "Sources: Associated Press • Reuters • Agence France-Presse.")
    ff = font(SANS, 13)
    fw = d.textlength(foot, font=ff)
    d.text(((W - fw) / 2, fy + 10), foot, font=ff, fill=MUTED)

    out = os.environ.get("OUTPUT_PATH", "/output/entry.png")
    os.makedirs(os.path.dirname(out), exist_ok=True)
    img.save(out, "PNG", optimize=True)
    print("wrote", out, img.size, os.path.getsize(out), "bytes")


if __name__ == "__main__":
    main()
