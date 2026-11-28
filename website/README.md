# Spill or Thrill website

A static, multi-page site with no runtime dependencies besides Google Fonts.

| Page | What it covers |
| --- | --- |
| `index.html` | Hero, a playable sample card, moods, quick start, screenshots, Closer, features, 18+ note |
| `games.html` | All 14 games by mood (plus the 18+ Spicy versions and chaos moments), each with a real sample card |
| `how-to-play.html` | Setup, heat levels, the scoring table, what a turn looks like, settings |
| `closer.html` | The couples game: consent rules, sample cards per heat level, other couples games |
| `features.html` | Every app feature, with screenshots |
| `safety.html` | 18+ checks, house rules, reporting cards, ad policy near 18+ content |
| `faq.html` | Questions about the game, safety and the app |
| `contact.html` | Contact, reporting and card suggestions |
| `privacy.html`, `terms.html` | Draft privacy policy and terms of use |
| `404.html` | Not-found page for GitHub Pages |

Shared styles live in `css/site.css` and the card demo and phone menu in `js/site.js`. The logo is `img/logo.svg`, drawn from the app's launcher icon paths.

## Editing

The pages share a head, nav, download band and footer, so they are generated: edit `tools/build.py` and run

```
python3 website/tools/build.py website
```

Preview with `python3 -m http.server -d website` and open http://localhost:8000.

## Before launch

- Replace the "Coming soon / Google Play" buttons with the store link (`store_btn()` in `tools/build.py`).
- Add the support email on `contact.html` (and in the app's `AppConfig.SUPPORT_EMAIL`).
- Have `privacy.html` and `terms.html` reviewed. They describe how the app works today (local storage, AdMob with UMP consent, Play Billing).
- The screenshots predate the rename. Swap in new ones at 540×1200 WebP with the same file names in `img/`.

## Deploying

`.github/workflows/pages.yml` publishes `website/` to GitHub Pages. It runs only by hand for now (Actions > Deploy website > Run workflow). Pages must be set to Settings > Pages > Source: **GitHub Actions**.
