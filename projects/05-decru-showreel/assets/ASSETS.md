# DECRU assets (found before animating)

Sources: live decru.co (Playwright, 2x, captured 2026-11-29) and files already in this repo (03-decru, 04-decru-launch).

## Brand system (read from the live site CSS)
- Ink `rgb(26,22,20)` #1A1614, burgundy `rgb(107,32,40)` #6B2028 (accent), warm off-white `rgb(235,232,228)`, white.
- Font: **Montserrat** only (Light headlines, SemiBold wordmark, tracked caps for labels).
- Tagline: "Fashion, found. Not fed." Site copy: "Your all in one fashion intelligence platform." Buttons: DOWNLOAD THE APP, JOIN THE LIST.

## Live captures (`site-live/`)
desktop-fold.png (2880x1800), desktop-full.png, mobile-fold.png, mobile-full.png.

## Logo
**Current identity (live decru.co, used in the film):** `logo/live/icon9.png` (the D-arrow mark, white on alpha;
also `icon.png`, `apple-icon.png`, `opengraph.png` from the site) + "DECRU" set in Montserrat SemiBold caps.

**Retired, not used (client instruction):** the serif "DeCru" files `logo/wordmark.png`, `logo/dcruw.png`.
`logo/full-logow.png` and `logo/small-logow.png` are another brand (HOMGRWN). The app's feed recording is cropped below
its header row (`prep_assets.py`) because that row still shows the old serif logo.

## Real app UI
- `rec/feed.mp4`, `rec/mall.mp4`: DECRU's own screen recordings (home feed with brand swipes; Your Mall).
- `rec/tile_*.jpg`: 6 storefront tiles from the Your Mall recording.
- `site/mock_feed.webp`, `mock_discover.webp` (visual-search results), `mock_mall.webp`: decru.co's own app mockups.

## Photography
- `brands/` 28 brand images (named from site alt text), `site/home_*.webp` 14 homepage hero photos, `site/pick_*.webp` 5 product picks, `lookbook/` 26 photos.

## Fonts / libs
`fonts/Montserrat.woff2`, `vendor/gsap.min.js`.

## The "proof" number (decision needed)
decru.co has **no hard user/stat figure**; it says "thousands of brands you've never seen". Verifiable on the page:
**28** named independent brands in the live marquee (counted), the 7-step Find/Keep/Buy list, a 4-layer stack, "no ad-tech SDKs".
Proposed: odometer to **28** (brands in the live marquee) with "never ad spend" under it. "1000" is not on the site, so it is not used.
