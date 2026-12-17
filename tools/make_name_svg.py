#!/usr/bin/env python3
"""
Build the animated "contribution square" name banner (and the section divider)
for a GitHub profile README.

Pure SVG: rounded squares laid out like GitHub's contribution graph, with a CSS
animation that lights them up in a wave. No JavaScript, no external files, no
web fonts, no services, nothing to host or build.

Usage:
    python3 tools/make_name_svg.py                    # writes assets/*.svg
    python3 tools/make_name_svg.py --first JAYAPRATHAP --last NAGARAJ
"""

import argparse
import os

# 5x7 bitmap font, one string per row.
FONT = {
    "A": ["01110", "10001", "10001", "11111", "10001", "10001", "10001"],
    "B": ["11110", "10001", "10001", "11110", "10001", "10001", "11110"],
    "C": ["01110", "10001", "10000", "10000", "10000", "10001", "01110"],
    "D": ["11110", "10001", "10001", "10001", "10001", "10001", "11110"],
    "E": ["11111", "10000", "10000", "11110", "10000", "10000", "11111"],
    "F": ["11111", "10000", "10000", "11110", "10000", "10000", "10000"],
    "G": ["01110", "10001", "10000", "10111", "10001", "10001", "01110"],
    "H": ["10001", "10001", "10001", "11111", "10001", "10001", "10001"],
    "I": ["11111", "00100", "00100", "00100", "00100", "00100", "11111"],
    "J": ["00111", "00010", "00010", "00010", "00010", "10010", "01100"],
    "K": ["10001", "10010", "10100", "11000", "10100", "10010", "10001"],
    "L": ["10000", "10000", "10000", "10000", "10000", "10000", "11111"],
    "M": ["10001", "11011", "10101", "10101", "10001", "10001", "10001"],
    "N": ["10001", "11001", "10101", "10011", "10001", "10001", "10001"],
    "O": ["01110", "10001", "10001", "10001", "10001", "10001", "01110"],
    "P": ["11110", "10001", "10001", "11110", "10000", "10000", "10000"],
    "Q": ["01110", "10001", "10001", "10001", "10101", "10010", "01101"],
    "R": ["11110", "10001", "10001", "11110", "10100", "10010", "10001"],
    "S": ["01111", "10000", "10000", "01110", "00001", "00001", "11110"],
    "T": ["11111", "00100", "00100", "00100", "00100", "00100", "00100"],
    "U": ["10001", "10001", "10001", "10001", "10001", "10001", "01110"],
    "V": ["10001", "10001", "10001", "10001", "10001", "01010", "00100"],
    "W": ["10001", "10001", "10001", "10101", "10101", "11011", "10001"],
    "X": ["10001", "10001", "01010", "00100", "01010", "10001", "10001"],
    "Y": ["10001", "10001", "01010", "00100", "00100", "00100", "00100"],
    "Z": ["11111", "00001", "00010", "00100", "01000", "10000", "11111"],
}

# GitHub's own contribution palette, so the banner reads as part of the site.
THEMES = {
    "light": {"empty": "#ebedf0", "base": "#40c463", "lit": "#2da44e", "empty_opacity": "0.4",
              "track": "#d0d7de"},
    "dark": {"empty": "#21262d", "base": "#26a641", "lit": "#56d364", "empty_opacity": "0.55",
             "track": "#30363d"},
}

CELL, GAP = 9, 1            # square size and the gap between squares
PITCH = CELL + GAP          # 10px per grid step
RX = 2                      # corner radius, like GitHub's squares
MARGIN = 26
LETTER_ROWS = 7
LETTER_GAP = 2              # blank grid columns between letters
LINE_GAP_ROWS = 5           # blank grid rows between the two name lines
EMIT_EMPTY = False         # draw the empty cells of the graph too
BUCKETS = 36                # animation delay buckets
STEP = 0.1                  # seconds between buckets
CYCLE = BUCKETS * STEP      # 3.6s


def text_rows(text):
    """Return (bitmap rows, column count) for one line of text."""
    cols = 0
    glyphs = []
    for i, ch in enumerate(text.upper()):
        if ch == " ":
            cols += 3
            continue
        g = FONT[ch]
        glyphs.append((cols, g))
        cols += 5 + (LETTER_GAP if i < len(text) - 1 else 0)
    rows = ["0" * cols for _ in range(LETTER_ROWS)]
    for offset, g in glyphs:
        for r in range(LETTER_ROWS):
            rows[r] = rows[r][:offset] + g[r] + rows[r][offset + 5:]
    return rows, cols


def rect(x, y, extra=""):
    return (
        f'<rect x="{x}" y="{y}" width="{CELL}" height="{CELL}" rx="{RX}"{extra}/>'
    )


def name_svg(first, last, theme_name):
    t = THEMES[theme_name]
    line1, w1 = text_rows(first)
    line2, w2 = text_rows(last) if last else ([], 0)
    width = max(w1, w2)
    rows_total = LETTER_ROWS + (LINE_GAP_ROWS + LETTER_ROWS if line2 else 0)

    out = []
    out.append(
        '<svg xmlns="http://www.w3.org/2000/svg" '
        f'width="{MARGIN * 2 + width * PITCH - GAP}" '
        f'height="{MARGIN * 2 + rows_total * PITCH - GAP}" '
        f'viewBox="0 0 {MARGIN * 2 + width * PITCH - GAP} '
        f'{MARGIN * 2 + rows_total * PITCH - GAP}" '
        'role="img" aria-labelledby="ttl dsc">'
    )
    out.append(f"<title id=\"ttl\">{first.title()} {last.title()}".strip() + "</title>")
    out.append(
        '<desc id="dsc">The name drawn as GitHub contribution squares, '
        "with a light wave moving across it.</desc>"
    )
    out.append(
        "<style>"
        f".c{{animation:lit {CYCLE:.1f}s linear infinite}}"
        + "".join(f".d{i}{{animation-delay:-{i * STEP:.1f}s}}" for i in range(BUCKETS))
        + "@keyframes lit{0%,100%{fill:" + t["base"] + "}"
        "5%{fill:" + t["lit"] + "}"
        "16%{fill:" + t["base"] + "}}"
        "</style>"
    )

    lines = [(line1, w1, 0)]
    if line2:
        lines.append((line2, w2, LETTER_ROWS + LINE_GAP_ROWS))

    empty, cells = [], []
    for rows, cols, row_offset in lines:
        pad = (width - cols) // 2
        for r in range(LETTER_ROWS):
            y = MARGIN + (row_offset + r) * PITCH
            for c in range(cols):
                x = MARGIN + (pad + c) * PITCH
                if rows[r][c] == "1":
                    bucket = (c + r * 3) % BUCKETS
                    cells.append(rect(x, y, f' class="c d{bucket}"'))
                else:
                    empty.append(rect(x, y))

    if EMIT_EMPTY:
        out.append(
            f'<g fill="{t["empty"]}" opacity="{t["empty_opacity"]}">'
            + "".join(empty)
            + "</g>"
        )
    out.append(f'<g fill="{t["base"]}">' + "".join(cells) + "</g>")
    out.append("</svg>")
    return "".join(out) + "\n"


def divider_svg(theme_name, squares=34):
    t = THEMES[theme_name]
    w = squares * PITCH - GAP
    h = CELL
    out = [
        f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" '
        f'viewBox="0 0 {w} {h}" role="img" aria-label="Section divider">',
        "<style>"
        f".c{{animation:lit {CYCLE:.1f}s linear infinite}}"
        + "".join(f".d{i}{{animation-delay:-{i * STEP:.1f}s}}" for i in range(BUCKETS))
        + "@keyframes lit{0%,100%{fill:" + t["track"] + "}"
        "4%{fill:" + t["base"] + "}"
        "14%{fill:" + t["track"] + "}}"
        "</style>",
        f'<g fill="{t["track"]}">',
    ]
    out += [rect(i * PITCH, 0) for i in range(squares)]
    out.append("</g>")
    out.append(f'<g fill="{t["track"]}">')
    out += [rect(i * PITCH, 0, f' class="c d{i % BUCKETS}"') for i in range(squares)]
    out.append("</g></svg>")
    return "".join(out) + "\n"


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--first", default="JAYAPRATHAP")
    ap.add_argument("--last", default="NAGARAJ")
    ap.add_argument("--out", default=os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "assets"))
    args = ap.parse_args()
    os.makedirs(args.out, exist_ok=True)

    written = []
    for theme in ("light", "dark"):
        p = os.path.join(args.out, f"name-{theme}.svg")
        with open(p, "w", encoding="utf-8") as fh:
            fh.write(name_svg(args.first, args.last, theme))
        written.append(p)
        p = os.path.join(args.out, f"divider-{theme}.svg")
        with open(p, "w", encoding="utf-8") as fh:
            fh.write(divider_svg(theme))
        written.append(p)
    for p in written:
        print("wrote", p, os.path.getsize(p), "bytes")


if __name__ == "__main__":
    main()
