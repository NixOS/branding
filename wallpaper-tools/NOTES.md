# Wallpaper generator: what was done

These files were made on 2026-11-27 while setting up a Noctalia desktop in the NixOS configuration repository
djacu/theonecfg. They were copied here on 2026-11-29 so the work can be reused for NixOS branding. Nothing in this
directory is wired into this repository's packages yet.

`README.md` says how to run the generator. This file records how it came about and what was measured.

## Result

Four wallpapers, committed in theonecfg as `homeModules/programs/noctalia/wallpaper-<width>x<height>.svg`:
2880x1920, 7680x2160, 3840x2160 and 2160x3840. Rebuilding all four from the files in this directory on 2026-11-29
gave files identical to the committed ones, byte for byte:

```
nix shell .#python3 .#svgo -c ./build.sh wallpaper-2880x1920.svg 2880 1920
```

(`.#python3` and `.#svgo` are theonecfg's package set; any python3 and svgo will do, but another svgo version may
not give the same bytes.)

## Starting point

`src/simple-dark-gray.svg` is `wallpapers/simple-dark-gray.svg` from louwers/branding at commit
b74b2f86ed3a1c23672ed418089c99a27798ac17 (`./fetch.sh` downloads it again). This repository ignores SVG files,
so the SVG files in this directory were added with `git add -f`. It is a radial gradient with the
NixOS logomark in the centre, and it carries an attribution comment for the logomark, which the generator copies
into every output. The licence of that file was not checked before it was used privately; check it before
publishing anything derived from it.

## What the generator changes

1. Colours. The gradient runs from Nord's nord3 `#4c566a` at the centre to nord0 `#2e3440` at the edge. nord0 is
   the window background of Noctalia's Nord theme, so the wallpaper's edge meets the windows. `make.py` takes the
   two colours as arguments; `build.sh` passes the Nord pair.
1. Dithering. A gradient between two dark colours that close has only a few dozen 8-bit steps across a screen, and
   the steps show as rings. An SVG filter adds noise to the gradient before the renderer rounds to 8 bits, which
   breaks the rings up. The noise has to be added before the rounding; added afterwards it only puts grain on top
   of rings that are already there.
1. Pixel-exact size. One SVG unit is one screen pixel, so the noise is per pixel. This matters because Noctalia
   rasterizes an SVG wallpaper once at the SVG's own size and then scales the bitmap, so a wallpaper has to be
   generated for each screen size.
1. Framing. The 1920x1080 design is scaled by `min(width, height) / 1080` and centred, so the logo has the same
   size relative to the shorter side on every screen. With `crop` it is scaled to cover the screen instead. The
   7680x2160 monitor uses the default; the crop variant was tried and not chosen (`exploration/dp1-crop.svg`
   against `exploration/dp1-height.svg`).
1. Size on disk. `svgo` with `svgo.config.mjs` keeps the attribution comment and the filter constants and rounds
   path coordinates to one decimal. `build.sh` then puts the comment's opening and closing back on their own lines.

## Measurements

`render.sh` renders an SVG with librsvg and dumps raw RGB. `radial.py` averages the rendered colour over rings
around the centre and compares each ring with the intended curve. The mean error per ring was about 0.29 for the
banded gradient and about 0.06 for the dithered one. `pixdiff.py` compares two renders.

`render.sh` has the store path of librsvg 2.63.0 written into it, the version Noctalia used at the time. Point it
at a current `rsvg-convert` before using it.

## Other attempts

Two SVGs produced by Gemini were reviewed before the filter above was written (`exploration/gemini-1.svg`,
`exploration/gemini-2.svg`, and `gemini-2-ns-fixed.svg` with its namespace corrected). The first rendered the same
image as the original. The second had a wrong XML namespace, added its noise after the rounding, and used an
overlay that shifted the colours.

## Files in `exploration/`

Kept as they were, for reference. The descriptions below go by the file names and the notes from the session; the
files were not opened again when this was written.

- `nord-2.svg`, `nord-3.svg`, `nord-3-plain.svg`: colour iterations; `plain` is without the dither.
- `nord-3-2880x1920*.svg`: the first screen-sized version. `-src` is before svgo, `-min` after, `-plain` without
  the dither, and `-p0` to `-p3` are path precisions 0 to 3. Precision 1 was chosen.
- `dither-test.svg`, `noise.svg`: filter experiments.
- `check-laptop.svg`, `check-original-colours.svg`: comparison renders.
- `dp1-crop.svg`, `dp1-height.svg`: the two framings for the 7680x2160 monitor.
- `dell-main.svg`, `dell-portrait.svg`: the 3840x2160 and 2160x3840 outputs.
- `analyze.py`: an earlier measurement script, replaced by `radial.py`.

## To use it for NixOS branding

- The colours are arguments of `make.py`, so the NixOS palette can be passed in place of the Nord pair.
- The logo geometry is read from `src/simple-dark-gray.svg` by regular expression. `make.py` asserts that it finds
  six polygons and the attribution text, and stops if the source file changes shape.
- Nothing here is packaged. `build.sh` expects `python3` and `svgo` on `PATH`.
