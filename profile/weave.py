#!/usr/bin/env python3
"""Draws profile/weave.png: Penelope at her loom, and the cloth is the history of the repository Penelope.

One thread is one Rust file that exists today. One step to the right is one commit (merges left out).
A knot stands where the commit changed the file: 1 to 20 lines, 21 to 100 lines, more than 100 lines.
The oldest files lie in the middle, every new file joins at the edge. Four tones, so two bits per pixel.

    python3 profile/weave.py PATH/TO/Penelope        needs Pillow
"""
import subprocess
import sys
from pathlib import Path

from PIL import Image

HERE = Path(__file__).parent
TONES = [(12, 11, 11), (74, 37, 24), (224, 118, 74), (255, 212, 186)]  # ground, thread, knot, large knot
BAYER = [[0, 8, 2, 10], [12, 4, 14, 6], [3, 11, 1, 9], [15, 7, 13, 5]]
W, H = 2560, 880
LOOM = 690   # the cloth leaves the picture here
PITCH = 3    # pixels per thread: two of yarn, one between


def history(repo):
    git = lambda *a: subprocess.run(["git", "-C", repo, *a], capture_output=True, text=True, check=True).stdout
    name = {f: f for f in git("ls-files", "*.rs").splitlines()}   # path at that time -> path today
    commits, day = [], []
    # From today back to the start, so that a moved file keeps its thread.
    for line in git("log", "--no-merges", "-M40%", "--format=@%ad", "--date=short", "--numstat", "-z", "--", "*.rs").replace("\0@", "\n@").split("\n"):
        parts = [t for t in line.split("\0")]
        if line.startswith("@"):
            commits.append({})
            day.append(parts[0][1:])
            parts = parts[1:]
        i = 0
        while i < len(parts):
            if parts[i].count("\t") != 2:
                i += 1
                continue
            plus, minus, path = parts[i].split("\t")
            if path:
                i += 1
            else:                                   # "-z" writes a move as: numbers, old path, new path
                old, path = parts[i + 1], parts[i + 2]
                i += 3
                if path in name:
                    name[old] = name[path]
            if path in name:
                commits[-1][name[path]] = int(plus) + int(minus) if plus != "-" else 1
    commits.reverse()
    day.reverse()
    return commits, day


def cloth(img, commits):
    order = []
    for c in commits:
        order += [f for f in c if f not in order]
    half = len(order) // 2
    place = {f: half + (i // 2 + 1 if i % 2 else -(i // 2)) for i, f in enumerate(order)}
    top = (H - (len(order) + 1) * PITCH) // 2
    step = (W - LOOM) / len(commits)
    px = img.load()
    seen = set()
    for i, c in enumerate(commits):
        seen |= set(c)
        x0, x1 = round(LOOM + i * step), round(LOOM + (i + 1) * step)
        for f in seen:
            y = top + place[f] * PITCH
            n = c.get(f, 0)
            tone = 0 if n == 0 else 2 if n <= 100 else 3
            for x in range(x0, x1):
                if n:
                    for dy in range(PITCH if n > 20 else PITCH - 1):
                        px[x, y + dy] = TONES[tone]
                elif (x // 3 + place[f]) % 4:   # over three, under one: the thread itself
                    px[x, y] = px[x, y + 1] = TONES[1]
    return len(order)


def painter(img):
    art = Image.open(HERE / "penelope.webp").convert("L")
    unit = 2
    side = H // unit
    art = art.resize((side, side), Image.LANCZOS)
    a, px = art.load(), img.load()
    for y in range(side):
        for x in range(side):
            v = (a[x, y] / 255) ** 0.86 * 3.3 - 0.42
            v -= max(0, x / side - 0.74) * 6        # behind the loom the picture goes dark
            level = int(v + (BAYER[y % 4][x % 4] + 0.5) / 16)
            level = max(0, min(3, level))
            if level:
                for dy in range(unit):
                    for dx in range(unit):
                        px[x * unit + dx, y * unit + dy] = TONES[level]


def main(repo):
    commits, day = history(repo)
    img = Image.new("RGB", (W, H), TONES[0])
    threads = cloth(img, commits)
    painter(img)
    pal = Image.new("P", (1, 1))
    pal.putpalette([v for t in TONES for v in t])
    img.quantize(palette=pal, dither=Image.Dither.NONE).save(HERE / "weave.png", optimize=True, bits=2)
    print(f"{threads} files, {len(commits)} commits, {day[0]} to {day[-1]}")


if __name__ == "__main__":
    main(sys.argv[1] if len(sys.argv) > 1 else "../Penelope")
