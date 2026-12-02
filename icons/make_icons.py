"""Generate the app icons: a pixel heart inked on graph paper. Run: python3 icons/make_icons.py
Requires Pillow.

- icon-192.png / icon-512.png ("any"): rounded tile, the picture fills most of it.
- icon-maskable-512.png ("maskable"): full-bleed paper, picture inside the central
  safe zone so Android's circle or squircle masks never clip it.
"""
from pathlib import Path
from PIL import Image, ImageDraw

HEART = [
    "..........",
    ".XX....XX.",
    "XXXX..XXXX",
    "XXXXXXXXXX",
    "XXXXXXXXXX",
    ".XXXXXXXX.",
    "..XXXXXX..",
    "...XXXX...",
    "....XX....",
    "..........",
]
PAPER, GRID, MAJOR, INK = (238, 238, 231), (196, 210, 214), (79, 100, 102), (68, 95, 98)
SCALE = 4  # draw large, then downsample for smooth edges


def draw_board(d: ImageDraw.ImageDraw, off: float, board: float) -> None:
    n = len(HEART)
    step = board / n
    minor = max(1, round(step * 0.05))
    for k in range(n + 1):  # graph-paper rules, heavier every 5 and on the border
        w = minor * 3 if k % 5 == 0 else minor
        col = MAJOR if k % 5 == 0 else GRID
        p = off + k * step
        d.rectangle([p - w / 2, off - minor, p + w / 2, off + board + minor], fill=col)
        d.rectangle([off - minor, p - w / 2, off + board + minor, p + w / 2], fill=col)
    gap = step * 0.1
    for r, row in enumerate(HEART):
        for c, ch in enumerate(row):
            if ch == "X":
                x0, y0 = off + c * step + gap, off + r * step + gap
                d.rectangle([x0, y0, x0 + step - 2 * gap, y0 + step - 2 * gap], fill=INK)


def make(size: int, name: str, maskable: bool) -> None:
    big = size * SCALE
    img = Image.new("RGBA", (big, big), (0, 0, 0, 0))
    d = ImageDraw.Draw(img)
    if maskable:
        d.rectangle([0, 0, big, big], fill=PAPER)
        board = big * 0.56
    else:
        d.rounded_rectangle([0, 0, big - 1, big - 1], radius=big * 0.2, fill=PAPER)
        board = big * 0.72
    draw_board(d, (big - board) / 2, board)
    img = img.resize((size, size), Image.LANCZOS)
    img.save(Path(__file__).with_name(name), optimize=True)


make(192, "icon-192.png", False)
make(512, "icon-512.png", False)
make(512, "icon-maskable-512.png", True)
