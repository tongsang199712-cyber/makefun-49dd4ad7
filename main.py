"""Draw Your Wisp Open Golf Card.

The card itself (card.png, 1024x1024) ships in this repository: golfer
ACHAI, the ten holes with the byte count (par) of each, bytes treated
as strokes, fewer better.  make_card.py draws it with Pillow; this
program copies the finished picture to /output/entry.png, byte for
byte, so every run writes exactly the same card.  When /output is not
writable (a local run, say) it falls back to ./entry.png instead.
MAKEFUN_OUTPUT_DIR, when set, overrides the destination folder.
"""

import os
import shutil


def entry_destination():
    override = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if override:
        os.makedirs(override, exist_ok=True)
        return os.path.join(override, "entry.png")
    try:
        os.makedirs("/output", exist_ok=True)
        probe = os.path.join("/output", ".write-probe")
        with open(probe, "wb"):
            pass
        os.remove(probe)
        return "/output/entry.png"
    except OSError:
        return "entry.png"


def main():
    here = os.path.dirname(os.path.abspath(__file__))
    source = os.path.join(here, "card.png")
    destination = entry_destination()
    shutil.copyfile(source, destination)
    size = os.path.getsize(destination)
    print(f"wrote {destination}: {size} bytes, square 1024x1024")


if __name__ == "__main__":
    main()
