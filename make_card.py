"""Draw the Wisp Open golf card (1024x1024 PNG) with Pillow.

The card shows the golfer's name, the ten holes and the byte count
(par) of each hole, with bytes treated as strokes: fewer is better.
Run once to produce card.png beside this file; main.py copies that
image to /output/entry.png.
"""

import os

from PIL import Image, ImageDraw, ImageFont

HOLES = [
    (1, "Add what you can", 170),
    (2, "Fizz by the rules", 234),
    (3, "Letter count", 227),
    (4, "Look and say", 250),
    (5, "Roman sum", 406),
    (6, "Number spiral", 238),
    (7, "Game of life", 511),
    (8, "Prime factors", 315),
    (9, "The way out", 596),
    (10, "The calculator", 593),
]

GREEN = (18, 77, 52)
GREEN_DARK = (10, 52, 36)
GREEN_LIGHT = (46, 125, 84)
CREAM = (250, 246, 231)
PAPER = (255, 253, 245)
GOLD = (212, 160, 32)
INK = (24, 36, 28)
MUTED = (96, 110, 98)
ROW_ALT = (238, 243, 230)

SERIF_BOLD = "/usr/share/fonts/truetype/noto/NotoSerif-Bold.ttf"
SANS_BOLD = "/usr/share/fonts/truetype/noto/NotoSans-Bold.ttf"
SANS = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
MONO_BOLD = "/usr/share/fonts/truetype/dejavu/DejaVuSansMono-Bold.ttf"


def font(path, size):
    return ImageFont.truetype(path, size)


def centred(draw, cx, y, text, fnt, fill):
    box = draw.textbbox((0, 0), text, font=fnt)
    draw.text((cx - (box[2] - box[0]) / 2 - box[0], y), text, font=fnt, fill=fill)


def right(draw, x, y, text, fnt, fill):
    box = draw.textbbox((0, 0), text, font=fnt)
    draw.text((x - (box[2] - box[0]) - box[0], y), text, font=fnt, fill=fill)


def main():
    img = Image.new("RGB", (1024, 1024), CREAM)
    d = ImageDraw.Draw(img)

    # Header band with rolling fairway curves.
    d.rectangle([0, 0, 1024, 252], fill=GREEN)
    d.ellipse([-220, 118, 560, 420], fill=GREEN_LIGHT)
    d.ellipse([430, 150, 1240, 460], fill=GREEN_DARK)
    d.rectangle([0, 0, 1024, 196], fill=GREEN)
    d.ellipse([-260, 96, 480, 360], fill=GREEN_LIGHT)
    d.ellipse([560, 110, 1280, 380], fill=GREEN_DARK)
    d.rectangle([0, 254, 1024, 1024], fill=CREAM)
    d.rectangle([0, 246, 1024, 254], fill=GOLD)

    # Flag on a green at the top right.
    d.ellipse([806, 168, 962, 224], fill=(64, 160, 92))
    d.line([884, 196, 884, 66], fill=PAPER, width=7)
    d.polygon([(884, 66), (958, 88), (884, 112)], fill=(196, 48, 44))
    d.ellipse([874, 188, 896, 204], fill=INK)

    centred(d, 452, 34, "THE WISP OPEN", font(SERIF_BOLD, 64), PAPER)
    centred(d, 452, 116, "G O L F   C A R D", font(SANS_BOLD, 34), (255, 224, 130))
    centred(
        d,
        452,
        168,
        "Golfer:  ACHAI",
        font(SANS_BOLD, 40),
        PAPER,
    )

    # Score table.
    left, right_x, top = 72, 952, 282
    row_h = 52
    d.rounded_rectangle([left, top, right_x, top + row_h * 11 + 8], 18, fill=PAPER)
    d.rounded_rectangle([left, top, right_x, top + row_h], 18, fill=GREEN_DARK)
    d.rectangle([left, top + row_h - 18, right_x, top + row_h], fill=GREEN_DARK)
    d.text((left + 34, top + 12), "HOLE", font=font(SANS_BOLD, 30), fill=PAPER)
    d.text((left + 170, top + 12), "PROBLEM", font=font(SANS_BOLD, 30), fill=PAPER)
    right(d, right_x - 34, top + 12, "BYTES (PAR)", font(SANS_BOLD, 30), (255, 224, 130))

    for i, (num, name, byte_count) in enumerate(HOLES):
        y = top + row_h * (i + 1)
        if i % 2 == 1:
            d.rectangle([left + 4, y, right_x - 4, y + row_h], fill=ROW_ALT)
        # Hole number in a green disc.
        cx, cy = left + 62, y + row_h // 2
        d.ellipse([cx - 21, cy - 21, cx + 21, cy + 21], fill=GREEN)
        centred(d, cx, cy - 17, str(num), font(SANS_BOLD, 28), PAPER)
        d.text((left + 170, y + 11), name, font=font(SANS, 32), fill=INK)
        right(d, right_x - 34, y + 8, str(byte_count), font(MONO_BOLD, 36), GREEN_DARK)

    # Total pill and footnote.
    total = sum(h[2] for h in HOLES)
    ty = top + row_h * 11 + 34
    d.rounded_rectangle([left, ty, right_x, ty + 72], 36, fill=GREEN)
    d.text(
        (left + 44, ty + 16),
        "TOTAL  (10 HOLES)",
        font=font(SANS_BOLD, 34),
        fill=PAPER,
    )
    right(d, right_x - 44, ty + 10, f"{total:,} bytes", font(MONO_BOLD, 42), (255, 224, 130))
    centred(
        d,
        512,
        ty + 92,
        "Bytes are strokes - fewer is better.",
        font(SANS, 27),
        MUTED,
    )

    out = os.path.join(os.path.dirname(os.path.abspath(__file__)), "card.png")
    img.save(out, optimize=True)
    print(out, img.size, os.path.getsize(out))


if __name__ == "__main__":
    main()
