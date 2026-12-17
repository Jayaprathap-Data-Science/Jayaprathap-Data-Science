#!/usr/bin/env python3
"""
Turn a photo into a GitHub-contribution-square pixel portrait for the profile
README, as pure SVG (no JavaScript, no services, no hosting).

Run it with no photo and it writes the "JP" monogram placeholder that ships by
default, so the README is never broken by a missing face:

    python3 tools/make_portrait.py

Run it with a photo and it overwrites the same two files, so the README needs
no edit at all:

    python3 tools/make_portrait.py my-photo.jpg --preview portrait-preview.png

Tips for a good result: a head-and-shoulders shot, plain background, face
filling most of the frame, even light. The grid is small (28 x 32 squares), so
big shapes survive and small detail does not.

Needs Pillow:  pip install pillow
"""

import argparse
import os

from PIL import Image, ImageOps

# Same palette and geometry as the name banner.
THEMES = {
    "light": ["#ebedf0", "#9be9a8", "#40c463", "#30a14e", "#216e39"],
    "dark": ["#161b22", "#0e4429", "#006d32", "#26a641", "#39d353"],
}

COLS, ROWS = 28, 32
CELL, GAP = 6, 1
PITCH = CELL + GAP
RX = 1

# 5x7 letters, used only for the no-photo monogram placeholder.
FONT = {
    "J": ["00111", "00010", "00010", "00010", "00010", "10010", "01100"],
    "P": ["11110", "10001", "10001", "11110", "10000", "10000", "10000"],
}

# Ordered dithering keeps the pixel grid from banding into flat blobs.
BAYER = [
    [0, 8, 2, 10],
    [12, 4, 14, 6],
    [3, 11, 1, 9],
    [15, 7, 13, 5],
]


def photo_levels(path, cols, rows, gamma, top_bias, crop=None):
    """Read the photo and return a rows x cols grid of levels 0-4 (0 = empty)."""
    img = Image.open(path)
    img = ImageOps.exif_transpose(img).convert("L")
    target = cols / rows
    w, h = img.size
    if crop:                                 # explicit crop as fractions of width/height
        x0, y0, x1, y1 = crop
        img = img.crop((int(w * x0), int(h * y0), int(w * x1), int(h * y1)))
        w, h = img.size
    if w / h > target:                       # too wide: crop the sides
        new_w = int(h * target)
        left = (w - new_w) // 2
        img = img.crop((left, 0, left + new_w, h))
    else:                                    # too tall: crop top and bottom
        new_h = int(w / target)
        top = int((h - new_h) * top_bias)    # bias the crop toward the head
        img = img.crop((0, top, w, top + new_h))
    img = img.resize((cols, rows), Image.LANCZOS)
    img = ImageOps.autocontrast(img, cutoff=1)   # spread the tones so the face reads

    grid = []
    for y in range(rows):
        row = []
        for x in range(cols):
            v = 1.0 - img.getpixel((x, y)) / 255.0   # darkness: 0 = empty, 4 = ink
            if gamma != 1.0:
                v = v ** gamma
            scaled = v * 4
            level = int(scaled)
            # dither only in the middle tones, so flat backgrounds stay clean
            if 0.05 < scaled < 0.95 and scaled - level > (BAYER[y % 4][x % 4] + 0.5) / 16:
                level += 1
            if v < 0.05:
                level = 0
            row.append(min(level, 4))
        grid.append(row)
    return grid


def quantised_levels(path, cols, rows, crop, k, background):
    """Flat-colour art: cluster the cell colours, then rank clusters by
    darkness so each region becomes one clean level instead of dithered noise."""
    import numpy as np

    img = Image.open(path)
    img = ImageOps.exif_transpose(img).convert("RGB")
    w, h = img.size
    if crop:
        x0, y0, x1, y1 = crop
        img = img.crop((int(w * x0), int(h * y0), int(w * x1), int(h * y1)))
    img = img.resize((cols, rows), Image.LANCZOS)
    px = np.asarray(img, dtype=float).reshape(-1, 3)

    # k-means++ style spread for the starting centres
    rng = np.random.default_rng(7)
    centres = [px[rng.integers(len(px))]]
    for _ in range(k - 1):
        d = np.min(((px[:, None, :] - np.array(centres)[None, :, :]) ** 2).sum(2), axis=1)
        centres.append(px[int(np.argmax(d))] if d.sum() else px[rng.integers(len(px))])
    centres = np.array(centres)
    for _ in range(20):
        labels = np.argmin(((px[:, None, :] - centres[None, :, :]) ** 2).sum(2), axis=1)
        for i in range(k):
            if (labels == i).any():
                centres[i] = px[labels == i].mean(0)

    lum = centres @ np.array([0.299, 0.587, 0.114])
    counts = np.bincount(labels, minlength=k)
    rank = {}
    if background:
        # the dominant colour is the background: leave those squares empty
        bg = int(np.argmax(counts))
        rank[bg] = 0
        rest = [i for i in np.argsort(-lum) if i != bg]        # brightest first
        levels = [1, 2, 4] if k == 4 else [1, 2, 3, 4]
        for i, c in enumerate(rest):
            rank[int(c)] = levels[min(i, len(levels) - 1)]
    else:
        order = np.argsort(lum)                                # brightest first
        levels = [0, 2, 3, 4] if k == 4 else [0, 1, 2, 3, 4]
        for i, c in enumerate(order):
            rank[int(c)] = levels[min(i, len(levels) - 1)]

    grid = []
    for y in range(rows):
        row = []
        for x in range(cols):
            row.append(rank[int(labels[y * cols + x])])
        grid.append(row)
    return grid


def despeckle(grid):
    """Drop isolated squares so edge pixels and anti-aliasing do not leave grit."""
    rows, cols = len(grid), len(grid[0])
    out = [row[:] for row in grid]
    for y in range(rows):
        for x in range(cols):
            if grid[y][x] == 0:
                continue
            n = 0
            for dy in (-1, 0, 1):
                for dx in (-1, 0, 1):
                    if dx == 0 and dy == 0:
                        continue
                    yy, xx = y + dy, x + dx
                    if 0 <= yy < rows and 0 <= xx < cols and grid[yy][xx] != 0:
                        n += 1
            if n < 3:
                out[y][x] = 0
    return out


def posterised_levels(path, cols, rows, crop, key, tol, thresholds, dark=4, mid=2):
    """Flat artwork or a mascot: key out a background colour, then posterise the
    rest at fixed luminance thresholds so shapes stay crisp at this size."""
    img = Image.open(path)
    img = ImageOps.exif_transpose(img).convert("RGB")
    w, h = img.size
    if crop:
        x0, y0, x1, y1 = crop
        img = img.crop((int(w * x0), int(h * y0), int(w * x1), int(h * y1)))
    img = img.resize((cols, rows), Image.LANCZOS)

    t1, t2 = thresholds[0], thresholds[1]
    light = int(thresholds[2]) if len(thresholds) > 2 else 1
    grid = []
    for y in range(rows):
        row = []
        for x in range(cols):
            r, g, b = img.getpixel((x, y))
            if key and ((r - key[0]) ** 2 + (g - key[1]) ** 2 + (b - key[2]) ** 2) <= tol * tol:
                row.append(0)
                continue
            lum = (0.299 * r + 0.587 * g + 0.114 * b) / 255.0
            row.append(dark if lum < t1 else (mid if lum < t2 else light))
        grid.append(row)
    return grid


def monogram_levels():
    """Empty grid with a JP monogram in the middle: the no-photo placeholder."""
    cols, rows = 24, 28
    grid = [[0] * cols for _ in range(rows)]
    scale = 2
    letters = ["J", "P"]
    width = (5 * scale) * len(letters) + scale * (len(letters) - 1)
    height = 7 * scale
    x0 = (cols - width) // 2
    y0 = (rows - height) // 2
    for i, ch in enumerate(letters):
        gx = x0 + i * (5 * scale + scale)
        for r, line in enumerate(FONT[ch]):
            for c, bit in enumerate(line):
                if bit != "1":
                    continue
                for dy in range(scale):
                    for dx in range(scale):
                        grid[y0 + r * scale + dy][gx + c * scale + dx] = 4
    return grid


def to_svg(grid, theme, cols, rows):
    """One <rect> per square, colour mapped so light areas stay readable."""
    ramp = THEMES[theme]
    out = [
        f'<svg xmlns="http://www.w3.org/2000/svg" '
        f'width="{cols * PITCH - GAP}" height="{rows * PITCH - GAP}" '
        f'viewBox="0 0 {cols * PITCH - GAP} {rows * PITCH - GAP}" '
        f'role="img" aria-labelledby="ttl">',
        '<title id="ttl">Portrait drawn as GitHub contribution squares</title>',
        '<!-- Portrait drawn from the image given to tools/make_portrait.py. '
        "To swap it, re-run that script with a photo and upload the result. -->",
    ]
    by_level = {}
    for y in range(rows):
        for x in range(cols):
            idx = grid[y][x]
            by_level.setdefault(idx, []).append(
                f'<rect x="{x * PITCH}" y="{y * PITCH}" width="{CELL}" '
                f'height="{CELL}" rx="{RX}"/>'
            )
    for idx in sorted(by_level):
        out.append(f'<g fill="{ramp[idx]}">' + "".join(by_level[idx]) + "</g>")
    out.append("</svg>")
    return "".join(out) + "\n"


def preview_png(grid, theme, cols, rows, path, scale=4):
    ramp = THEMES[theme]
    bg = "#ffffff" if theme == "light" else "#0d1117"
    img = Image.new("RGB", (cols * PITCH * scale, rows * PITCH * scale), bg)
    from PIL import ImageDraw

    draw = ImageDraw.Draw(img)
    for y in range(rows):
        for x in range(cols):
            idx = grid[y][x]
            x0 = x * PITCH * scale
            y0 = y * PITCH * scale
            draw.rounded_rectangle(
                [x0, y0, x0 + CELL * scale - 1, y0 + CELL * scale - 1],
                radius=RX * scale,
                fill=ramp[idx],
            )
    img.save(path)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("photo", nargs="?", help="path to a photo (omit for the JP placeholder)")
    ap.add_argument("--cols", type=int, default=COLS)
    ap.add_argument("--rows", type=int, default=ROWS)
    ap.add_argument("--gamma", type=float, default=1.0, help="below 1 brightens a dark photo")
    ap.add_argument("--top", type=float, default=0.35, help="0-1: how far down the frame the crop starts; lower keeps more headroom")
    ap.add_argument("--crop", help="explicit crop as x0,y0,x1,y1 fractions, e.g. 0.17,0.03,0.83,0.80")
    ap.add_argument("--quantize", type=int, default=0, metavar="K",
                    help="flat-colour art (cartoons, logos): cluster into K colours and skip dithering")
    ap.add_argument("--bg", action="store_true",
                    help="with --quantize: treat the dominant colour as background and leave it empty")
    ap.add_argument("--key", metavar="RRGGBB",
                    help="background colour to key out (leave those squares empty)")
    ap.add_argument("--key-tol", type=int, default=70, help="how close a colour must be to --key (default 70)")
    ap.add_argument("--no-despeckle", action="store_true",
                    help="keep isolated squares instead of dropping them (posterise mode cleans them by default)")
    ap.add_argument("--posterize", metavar="T1,T2[,L[,A,B]]",
                    help="luminance thresholds for flat art: below T1 -> level A (default 4), below T2 -> level B (default 2), above T2 -> level L (default 1; 0 leaves light areas empty)")
    ap.add_argument("--preview", help="also write a PNG preview at this path")
    ap.add_argument("--out", default=os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "assets"))
    args = ap.parse_args()
    os.makedirs(args.out, exist_ok=True)

    if args.photo:
        crop = tuple(float(v) for v in args.crop.split(",")) if args.crop else None
        if args.key or args.posterize:
            key = tuple(int(args.key[i:i + 2], 16) for i in (0, 2, 4)) if args.key else None
            thresholds = tuple(float(v) for v in args.posterize.split(",")) if args.posterize else (0.3, 0.85)
            grid = posterised_levels(args.photo, args.cols, args.rows, crop, key, args.key_tol, thresholds,
                                     *(tuple(int(v) for v in thresholds[3:5]) if len(thresholds) > 3 else ()))
            if not args.no_despeckle:
                grid = despeckle(grid)
        elif args.quantize:
            grid = quantised_levels(args.photo, args.cols, args.rows, crop, args.quantize, args.bg)
        else:
            grid = photo_levels(args.photo, args.cols, args.rows, args.gamma, args.top, crop)
    else:
        grid = monogram_levels()
    rows, cols = len(grid), len(grid[0])

    for theme in ("light", "dark"):
        p = os.path.join(args.out, f"portrait-{theme}.svg")
        with open(p, "w", encoding="utf-8") as fh:
            fh.write(to_svg(grid, theme, cols, rows))
        print("wrote", p, os.path.getsize(p), "bytes")
        if args.preview:
            root, ext = os.path.splitext(args.preview)
            preview_png(grid, theme, cols, rows, f"{root}-{theme}{ext}")


if __name__ == "__main__":
    main()
