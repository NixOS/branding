"""Mean red level per 1 px ring around the centre, against the ideal continuous curve.

A banded image follows a staircase (error up to 0.5 level, RMS about 0.29).
A properly dithered image follows the curve itself.
Args: <file.rgb> <width> <height> <radius> <edge red 0-255> <centre red 0-255> <logo radius>
"""

import sys

path = sys.argv[1]
W, H = int(sys.argv[2]), int(sys.argv[3])
R, END, START, LOGO = (
    float(sys.argv[4]),
    float(sys.argv[5]),
    float(sys.argv[6]),
    float(sys.argv[7]),
)
CX, CY = W / 2, H / 2
data = open(path, "rb").read()
assert len(data) == W * H * 3


def ideal(r):
    t = min(r / R, 1.0)
    return END + (START - END) * (1 - t) ** 1.91


sums, counts = {}, {}
for y in range(H):
    for x in range(W):
        ring = int((((x + 0.5) - CX) ** 2 + ((y + 0.5) - CY) ** 2) ** 0.5)
        if ring < LOGO or ring >= min(CX, CY):  # skip the logo; whole rings only
            continue
        sums[ring] = sums.get(ring, 0) + data[(y * W + x) * 3]
        counts[ring] = counts.get(ring, 0) + 1
errs = [sums[k] / counts[k] - ideal(k + 0.5) for k in sorted(sums)]
rms = (sum(e * e for e in errs) / len(errs)) ** 0.5
print(
    f"{path.split('/')[-1]:28} ring-mean error vs curve: RMS {rms:.3f}  max {max(map(abs, errs)):.3f}  bias {sum(errs) / len(errs):+.3f} levels"
)
