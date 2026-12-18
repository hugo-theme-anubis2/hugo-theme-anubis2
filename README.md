# Anubis2 image assets

Source files for the theme's images. Not part of the theme; nothing on `main` depends on this branch.

## readme-shots/

The README screenshots, as on `main` in `images/`. Taken in a macOS browser at 2x against the demo site (https://hugo-theme-anubis2.netlify.app/).

## promo/

Sources for the Hugo themes site images `images/screenshot.png` (1500×1000) and `images/tn.png` (900×600).

`promo/raw/` holds the captures from the demo site, all at 2x in a macOS browser:

| File | Page | Viewport | Mode |
| --- | --- | --- | --- |
| `home-light.jpg` | `/` | 860 wide | light |
| `code-dark.jpg` | `/posts/demo-multiline-codes/` | 860 wide | dark |
| `split-light.jpg`, `split-dark.jpg` | `/posts/demo-diagram/` | 960 wide | light, dark |
| `phone-dark.jpg` | `/posts/demo-diagram/`, full page | 440 wide | dark, with an iOS status bar injected at the top |

It also holds the logo: `logo-200.png` is the original, and `logo-{lockup,stacked,mark}.svg` are traced from it (`fill="currentColor"`).

The device frames (MacBook Pro 14-inch, iPad mini, iPhone Pro Max) are drawn in `compose.py`; no third-party device artwork is used.

```sh
python -m venv .venv && .venv/bin/pip install pillow cairosvg numpy potracer
# only when the logo changes:
.venv/bin/python promo/scripts/trace.py promo/raw/logo-200.png promo/raw/logo-trace.json
.venv/bin/python promo/scripts/lockup.py promo/raw/logo-trace.json promo/raw
# every time:
.venv/bin/python promo/scripts/render_logo.py promo/raw
mkdir -p out && .venv/bin/python promo/scripts/compose.py promo/raw out
```

Then copy `out/screenshot.png` and `out/tn.png` to `images/` on `main`.
