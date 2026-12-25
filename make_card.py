"""Draw the Wisp Open golf card (1024x1024 PNG) with Pillow.

The card shows the golfer's name, the ten holes and the byte count
(par) of each hole, with bytes treated as strokes: fewer is better.
A green header band with rolling fairway curves and a flag on a green
sits over a cream score table, one row per hole, and a total pill
closes the card.  Run once to produce card.png beside this file;
main.py copies that image to /output/entry.png.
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
GOLD_LIGHT = (255, 224, 130)
INK = (24, 36, 28)
MUTED = (96, 110, 98)
ROW_ALT = (238, 243, 230)
FLAG_RED = (196, 48, 44)
PUTTING_GREEN = (64, 160, 92)

SERIF_BOLD = "/usr/share/fonts/truetype/noto/NotoSerif-Bold.ttf"
SANS_BOLD = "/usr/share/fonts/truetype/noto/NotoSans-Bold.ttf"
SANS = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
MONO_BOLD = "/usr/share/fonts/truetype/dejavu/DejaVuSansMono-Bold.ttf"

TABLE_LEFT = 72
TABLE_RIGHT = 952
TABLE_TOP = 282
ROW_HEIGHT = 52


def font(path, size):
    return ImageFont.truetype(path, size)


def centred(draw, centre_x, y, text, fnt, fill):
    """Draw text horizontally centred on centre_x."""
    box = draw.textbbox((0, 0), text, font=fnt)
    width = box[2] - box[0]
    draw.text((centre_x - width / 2 - box[0], y), text, font=fnt, fill=fill)


def right_aligned(draw, x, y, text, fnt, fill):
    """Draw text ending exactly at x."""
    box = draw.textbbox((0, 0), text, font=fnt)
    width = box[2] - box[0]
    draw.text((x - width - box[0], y), text, font=fnt, fill=fill)


def header(draw):
    """Green band, rolling fairways, flag, title and golfer's name."""
    draw.rectangle([0, 0, 1024, 252], fill=GREEN)
    draw.ellipse([-220, 118, 560, 420], fill=GREEN_LIGHT)
    draw.ellipse([430, 150, 1240, 460], fill=GREEN_DARK)
    draw.rectangle([0, 0, 1024, 196], fill=GREEN)
    draw.ellipse([-260, 96, 480, 360], fill=GREEN_LIGHT)
    draw.ellipse([560, 110, 1280, 380], fill=GREEN_DARK)
    draw.rectangle([0, 254, 1024, 1024], fill=CREAM)
    draw.rectangle([0, 246, 1024, 254], fill=GOLD)
    # Flag on a green at the top right.
    draw.ellipse([806, 168, 962, 224], fill=PUTTING_GREEN)
    draw.line([884, 196, 884, 66], fill=PAPER, width=7)
    draw.polygon([(884, 66), (958, 88), (884, 112)], fill=FLAG_RED)
    draw.ellipse([874, 188, 896, 204], fill=INK)
    centred(draw, 452, 34, "THE WISP OPEN", font(SERIF_BOLD, 64), PAPER)
    centred(draw, 452, 116, "G O L F   C A R D",
            font(SANS_BOLD, 34), GOLD_LIGHT)
    centred(draw, 452, 168, "Golfer:  ACHAI", font(SANS_BOLD, 40), PAPER)


def score_table(draw):
    """Paper table: dark header row, then one row per hole."""
    left, right_x, top, row_h = TABLE_LEFT, TABLE_RIGHT, TABLE_TOP, ROW_HEIGHT
    draw.rounded_rectangle([left, top, right_x, top + row_h * 11 + 8], 18,
                           fill=PAPER)
    draw.rounded_rectangle([left, top, right_x, top + row_h], 18,
                           fill=GREEN_DARK)
    draw.rectangle([left, top + row_h - 18, right_x, top + row_h],
                   fill=GREEN_DARK)
    draw.text((left + 34, top + 12), "HOLE",
              font=font(SANS_BOLD, 30), fill=PAPER)
    draw.text((left + 170, top + 12), "PROBLEM",
              font=font(SANS_BOLD, 30), fill=PAPER)
    right_aligned(draw, right_x - 34, top + 12, "BYTES (PAR)",
                  font(SANS_BOLD, 30), GOLD_LIGHT)
    for index, (number, name, byte_count) in enumerate(HOLES):
        y = top + row_h * (index + 1)
        if index % 2 == 1:
            draw.rectangle([left + 4, y, right_x - 4, y + row_h],
                           fill=ROW_ALT)
        # Hole number in a green disc.
        centre_x, centre_y = left + 62, y + row_h // 2
        draw.ellipse([centre_x - 21, centre_y - 21,
                      centre_x + 21, centre_y + 21], fill=GREEN)
        centred(draw, centre_x, centre_y - 17, str(number),
                font(SANS_BOLD, 28), PAPER)
        draw.text((left + 170, y + 11), name, font=font(SANS, 32), fill=INK)
        right_aligned(draw, right_x - 34, y + 8, str(byte_count),
                      font(MONO_BOLD, 36), GREEN_DARK)


def total_pill(draw):
    """Green pill with the ten-hole total, plus the footnote."""
    total = sum(byte_count for _, _, byte_count in HOLES)
    top = TABLE_TOP + ROW_HEIGHT * 11 + 34
    draw.rounded_rectangle([TABLE_LEFT, top, TABLE_RIGHT, top + 72], 36,
                           fill=GREEN)
    draw.text((TABLE_LEFT + 44, top + 16), "TOTAL  (10 HOLES)",
              font=font(SANS_BOLD, 34), fill=PAPER)
    right_aligned(draw, TABLE_RIGHT - 44, top + 10, f"{total:,} bytes",
                  font(MONO_BOLD, 42), GOLD_LIGHT)
    centred(draw, 512, top + 92, "Bytes are strokes - fewer is better.",
            font(SANS, 27), MUTED)


def main():
    image = Image.new("RGB", (1024, 1024), CREAM)
    draw = ImageDraw.Draw(image)
    header(draw)
    score_table(draw)
    total_pill(draw)
    out = os.path.join(os.path.dirname(os.path.abspath(__file__)), "card.png")
    image.save(out, optimize=True)
    print(f"wrote {out}: {os.path.getsize(out)} bytes, {image.size}")


if __name__ == "__main__":
    main()
