"""Compare rendered wallpapers pixel by pixel. Args: out/<name>.rgb files (1920x1080 RGB)."""

import sys
from collections import Counter

W, H = 1920, 1080


def load(path):
    with open(path, "rb") as f:
        data = f.read()
    assert len(data) == W * H * 3, (path, len(data))
    return data


def px(img, x, y):
    i = (y * W + x) * 3
    return tuple(img[i : i + 3])


def outside_logo(x, y):
    # The logo spans roughly 106 px around the centre.
    return (x - 960) ** 2 + (y - 540) ** 2 > 70**2


def row_profile(name, img):
    row = [px(img, x, 540) for x in range(1031, W)]
    runs = []
    for p in row:
        if runs and runs[-1][0] == p:
            runs[-1][1] += 1
        else:
            runs.append([p, 1])
    levels = sorted({p[0] for p in row})
    print(
        f"{name}: centre row x=1031..1919, {len(runs)} runs, R levels {levels[0]}..{levels[-1]} ({len(levels)} distinct)"
    )
    print("  widest runs (px):", sorted((r[1] for r in runs), reverse=True)[:6])


def diff(name_a, a, name_b, b):
    hist = [Counter(), Counter(), Counter()]
    changed = 0
    total = 0
    for y in range(0, H):
        for x in range(0, W):
            if not outside_logo(x, y):
                continue
            pa, pb = px(a, x, y), px(b, x, y)
            total += 1
            if pa != pb:
                changed += 1
            for c in range(3):
                hist[c][pb[c] - pa[c]] += 1
    print(
        f"{name_b} minus {name_a}: {changed}/{total} pixels differ ({100 * changed / total:.2f}%)"
    )
    for c, ch in enumerate("RGB"):
        mean = sum(k * v for k, v in hist[c].items()) / total
        print(f"  {ch}: deltas {dict(sorted(hist[c].items()))}  mean {mean:+.4f}")


imgs = {p.split("/")[-1].removesuffix(".rgb"): load(p) for p in sys.argv[1:]}
for n, img in imgs.items():
    print(f"{n}: centre {px(img, 1031, 540)} corner {px(img, 0, 0)}")
    row_profile(n, img)
names = list(imgs)
for n in names[1:]:
    diff(names[0], imgs[names[0]], n, imgs[n])
