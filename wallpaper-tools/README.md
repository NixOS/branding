# Wallpaper generator

Makes the Nord-coloured NixOS wallpapers in theonecfg's `homeModules/programs/noctalia/wallpaper-*.svg`.

Design: `src/simple-dark-gray.svg` from louwers/branding, recoloured from nord0 `#2e3440` at the edge (Noctalia's
Nord window background) to nord3 `#4c566a` at the centre. An SVG filter dithers the gradient by adding noise before
the final 8-bit rounding, which removes the banding. One SVG unit is one screen pixel. By default the
1920x1080 design is scaled to the screen's shorter side and centred; `crop` scales it to cover the screen, like
Noctalia's crop fill mode. The 7680x2160 monitor uses the default.

Build one wallpaper (needs python3 and svgo, for example `nix shell .#python3 .#svgo` in theonecfg):

```
./build.sh wallpaper-2880x1920.svg 2880 1920 [crop]
```

`./fetch.sh` downloads the source design in `src/` again at its pinned commit.

`make.py` does the geometry and colours. `svgo.config.mjs` keeps the comment and the filter constants and sets
path precision to one decimal. Rebuilding 2880x1920 from these files matched the committed file byte for byte
on 2026-11-27.

Checking the output:

- `render.sh <svg>...` renders with librsvg and dumps raw RGB. It hardcodes the librsvg 2.63.0 store path that
  Noctalia used; point it at a current `rsvg-convert` first.
- `radial.py` measures mean error per ring against the intended curve: about 0.29 when banded, 0.06 when dithered.
- `pixdiff.py` compares two renders.

Noctalia rasterizes an SVG wallpaper once at its intrinsic size, so the SVG size must match the screen.
