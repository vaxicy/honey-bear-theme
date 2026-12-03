<p align="center">
  <img src="logo/logo128.png" width="128" alt="Honey Bear Theme logo">
</p>

<h1 align="center">Honey Bear Theme</h1>

<p align="center">
  A cozy autumn Chrome theme with honey gold, oak brown, soft cream and a little bear hugging an acorn.
</p>

<p align="center">
  <img src="https://img.shields.io/badge/manifest-v3-8c5a24" alt="Manifest V3">
  <img src="https://img.shields.io/badge/version-1.0.0-f6ead3" alt="Version 1.0.0">
  <img src="https://img.shields.io/badge/background-wallpaper-fbf3e3" alt="Wallpaper theme">
  <img src="https://img.shields.io/badge/license-non--commercial-d9a558" alt="Non-commercial license">
</p>

<p align="center">
  <img src="https://raw.githubusercontent.com/vaxicy/honey-bear-theme/main/store-assets/promo-1400x560.png" alt="Honey Bear Theme promo" width="700">
</p>

## Overview

Honey Bear is late autumn by a warm window: an oak-brown frame, a soft cream toolbar, and a New Tab Page where sparse oak leaves and acorns settle along a low ground, with a scarf-wearing bear sitting to the right. The scene is one illustration, anchored to the bottom of the page and never tiled.

This is a **wallpaper theme** rather than a solid-colour one: `manifest.json` points to a 1x/2x pair of fitted PNGs for the New Tab background, so the artwork stays sharp on high-DPI screens.

## Design Concept

| Color | Hex | RGB | Role |
|---|---|---|---|
| Oak Brown | `#8C5A24` | 140, 90, 36 | Frame, links |
| Oat Brown | `#B48048` | 180, 128, 72 | Inactive frame |
| Soft Cream | `#F6EAD3` | 246, 234, 211 | Toolbar |
| Pale Cream | `#FBF3E3` | 251, 243, 227 | New Tab base, tab text, address bar |
| Honey Gold | `#D9A558` | 217, 165, 88 | Buttons |
| Cocoa Ink | `#53371E` | 83, 55, 30 | Text / icons |

Three choices keep it cozy rather than cluttered:

1. **The illustration occupies the lower band only** — a warm gray-to-cream sky above, leaves and acorns along a low ground, so the Google mark and shortcuts still have air.
2. **The frame is oak, not gold** — honey gold appears on buttons and inside the artwork, so the chrome never glows.
3. **One ink colour throughout** — cocoa `#53371E` reads on the cream toolbar and on the pale page alike; links step up to the oak brown.

Chrome draws its own treatment over image backgrounds, so the native scrim is softened by the warm artwork but not disabled. Check the installed result on your own display before judging the store artwork.

## Features

- Autumn illustration on the New Tab Page, anchored bottom and never tiled
- Separate 1x and 2x background PNGs for crisp high-DPI rendering
- Oak-brown frame with a soft cream toolbar and honey-gold buttons
- Cocoa ink keeps tabs, bookmarks and toolbar icons readable
- Transparent 128×128 bear icon
- No scripts, no permissions, no data collection

## Screenshots

| Browser | Introduction |
|:-:|:-:|
| <img src="https://raw.githubusercontent.com/vaxicy/honey-bear-theme/main/store-assets/screenshot-1-browser.png" width="420" alt="Honey Bear new tab"> | <img src="https://raw.githubusercontent.com/vaxicy/honey-bear-theme/main/store-assets/screenshot-2-introduction.png" width="420" alt="Honey Bear palette"> |

## Installation

### Load unpacked (development)

1. Download or clone this repository.
2. Open `chrome://extensions` in Chrome.
3. Enable **Developer mode** in the top right.
4. Click **Load unpacked** and select this folder (`honey-bear-theme`).
5. The theme is active immediately.

### Package for the Chrome Web Store

The upload zip needs `manifest.json`, `logo/logo128.png` and the two background images referenced by the manifest (`images/fitted-100.png`, `images/fitted-200.png`).

## Store listing copy

Suggested summary (also the manifest description):

> A cozy autumn theme with honey gold, oak brown, soft cream and a little bear hugging an acorn.

Suggested description:

> Honey Bear brings an autumn afternoon to Chrome: an oak-brown frame, a soft cream toolbar, and a New Tab Page with sparse oak leaves, acorns and a scarf-wearing bear along the bottom. Cocoa ink keeps tabs, bookmarks and icons readable. Wallpaper only — no scripts, no permissions, no data collection.

## Project structure

| File | Purpose |
|---|---|
| `manifest.json` | Theme definition (inlined `theme` field, 1x/2x wallpaper, bottom-centred) |
| `images/fitted-100.png` | New Tab background used by the theme, 1x |
| `images/fitted-200.png` | New Tab background used by the theme, 2x |
| `images/autumn-*.png` | Illustration sources and earlier variants (not referenced by the manifest) |
| `images/bear.png` | Earlier transparent bear, retained but unused |
| `logo/logo128.png` | 128×128 transparent store icon |
| `store-assets/screenshot-1-browser.png` | Browser screenshot (1280×800) |
| `store-assets/screenshot-2-introduction.png` | Palette introduction (1280×800) |
| `store-assets/promo-1400x560.png` | Marquee promo tile |
| `store-assets/promo-440x280.png` | Small promo tile |
| `vector-handoff/` | SVG and PNG handoff of the bear and background for future edits |
| `build-store.py` | Regenerate screenshots and promo tiles (Pillow + Playwright) |
| `LICENSE` | Non-Commercial License (English / 中文) |

## Regenerating assets

```bash
py -3 build-store.py
```

`build-store.py` rebuilds the browser screenshot from the supplied raw capture and renders the introduction and promo tiles with Playwright. It needs Pillow and Playwright with a local Chromium install.

The icon and the artwork were generated with the built-in image tool. Icon prompt: round caramel bear hugging an acorn, honey scarf, cream muzzle, minimal warm storybook illustration, transparent background, no text.

## License

Honey Bear Theme is released under the Non-Commercial License. See `LICENSE` for full text (English / 中文).
