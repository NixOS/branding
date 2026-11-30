"""Write a dithered wallpaper SVG in screen pixels.

Args: <out.svg> <centre #rrggbb> <edge #rrggbb> <width> <height> [crop]

The 1920x1080 design is scaled to the screen's shorter side and centred; with "crop"
it is scaled to cover the screen, like Noctalia's crop fill mode. One SVG unit
is one screen pixel, so the dither noise is per pixel.
"""

import re
import sys

out, start, end = sys.argv[1], sys.argv[2], sys.argv[3]
width, height = int(sys.argv[4]), int(sys.argv[5])
crop = sys.argv[6:] == ["crop"]
src = open(sys.argv[0].rsplit("/", 1)[0] + "/src/simple-dark-gray.svg").read()
polygons = re.findall(r"      <polygon [^>]*/>\n", src)
assert len(polygons) == 6
attribution = re.search(
    r'    "NixOS Logomark".*?Changes: scaled and centred\.\n', src, re.S
).group(0)

k = max(width / 1920, height / 1080) if crop else min(width, height) / 1080
cx, cy, r, logo_scale = width / 2, height / 2, 590 * k, 0.04600694 * k


def rgb(hexcolour):
    return [int(hexcolour[i : i + 2], 16) / 255 for i in (1, 3, 5)]


funcs = ""
for ch, s, e in zip("RGB", rgb(start), rgb(end)):
    slope = (s - e) / 0.8
    funcs += f'        <feFunc{ch} type="linear" slope="{slope:.6f}" intercept="{e - 0.15 * slope:.6f}"/>\n'

open(
    out, "w"
).write(f"""<svg xmlns="http://www.w3.org/2000/svg" width="{width}" height="{height}" viewBox="0 0 {width} {height}">
  <!--
    NixOS "simple-dark-gray" wallpaper in Nord colours, dithered, for a {width}x{height} screen.
    Derived from wallpapers/simple-dark-gray.svg in https://github.com/louwers/branding
    at b74b2f86ed3a1c23672ed418089c99a27798ac17.

    colour(t) = {end} + ({start} - {end}) * (1 - t)^1.91
    with t = distance from the centre / {r:g}

    The filter takes v = 1 - t from the gradient and computes u = v^1.91,
    w = 0.15 + 0.8 u + 0.1 (noise - 0.5) and colour = edge + (centre - edge) (w - 0.15) / 0.8.
    The noise comes before the final rounding to 8 bits, which dithers away the bands.

{attribution}  -->
  <defs>
    <radialGradient id="falloff" gradientUnits="userSpaceOnUse" cx="{cx:g}" cy="{cy:g}" r="{r:g}">
      <stop offset="0" stop-color="#fff"/>
      <stop offset="1" stop-color="#000"/>
    </radialGradient>
    <filter id="background" x="0" y="0" width="100%" height="100%" color-interpolation-filters="sRGB">
      <feComponentTransfer result="u">
        <feFuncR type="gamma" exponent="1.91"/>
        <feFuncG type="gamma" exponent="1.91"/>
        <feFuncB type="gamma" exponent="1.91"/>
      </feComponentTransfer>
      <feTurbulence type="fractalNoise" baseFrequency="0.7071" numOctaves="1" seed="1"/>
      <feColorMatrix values="0 0 0 1 0  0 0 0 1 0  0 0 0 1 0  0 0 0 0 1" result="noise"/>
      <feComposite in="u" in2="noise" operator="arithmetic" k2="0.8" k3="0.1" k4="0.1"/>
      <feComponentTransfer>
{funcs}      </feComponentTransfer>
    </filter>
    <g id="logomark" transform="translate({cx:g} {cy:g}) scale({logo_scale:.8f})">
{"".join(polygons)}    </g>
  </defs>
  <rect width="{width}" height="{height}" fill="url(#falloff)" filter="url(#background)"/>
  <use href="#logomark" fill="#fff"/>
</svg>
""")
