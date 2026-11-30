"""Count differing pixels between two RGB dumps and report their bounding box. Args: a.rgb b.rgb width."""

import sys

a, b = open(sys.argv[1], "rb").read(), open(sys.argv[2], "rb").read()
w = int(sys.argv[3])
assert len(a) == len(b)
xs, ys, worst = [], [], 0
for i in range(0, len(a), 3):
    d = max(abs(a[i] - b[i]), abs(a[i + 1] - b[i + 1]), abs(a[i + 2] - b[i + 2]))
    if d:
        p = i // 3
        xs.append(p % w)
        ys.append(p // w)
        worst = max(worst, d)
if xs:
    print(
        f"{len(xs)} pixels differ (max {worst} levels), within x {min(xs)}..{max(xs)}, y {min(ys)}..{max(ys)}"
    )
else:
    print("identical")
