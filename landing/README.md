# Decentralised.co — "Movable Type" Landing Page

A concept landing page for [decentralised.co](https://www.decentralised.co) themed
around the **manual operation of Gutenberg's printing press** (c. 1440).

The metaphor: just as Gutenberg's press took knowledge out of the hands of the few,
decentralised.co presses crypto/Web3 research out into the world — for builders, by
builders. Every section maps a stage of hand-press printing onto how the publication
actually works.

## What's inside

- **Interactive press (hero)** — click **"Pull the bar"** and the platen descends, the
  forme is inked, and a clean impression of `decentralised.co` is printed on the sheet,
  which then feeds out. It also auto-prints once on load.
- **Movable-type ticker** — a marquee of reversed metal "sorts" and keywords.
- **The Process** — the four manual pulls (Compose → Ink → Press → Pull) mapped to
  research → distillation → publication → distribution, each with a small CSS animation.
- **Press run** — count-up stats (143 countries, 250k readers/yr, 3 articles/wk, 0 tokens shilled).
- **Specimen** — a wooden type case of mirror-image sorts you can hover to "lift".
- **Impressions** — recent-article cards.
- **Subscribe** — a letterpress-styled "Join the print run" form (front-end validation demo).

## Design

- **Type:** `UnifrakturCook` (blackletter masthead), `IM Fell English` (historic press body),
  `EB Garamond` (clean serif), via Google Fonts.
- **Palette:** parchment, deep ink, oxblood (rubrication), and gilt accents.
- **Texture:** layered SVG noise + laid-paper lines for an authentic printed feel.
- **Accessible:** semantic HTML, keyboard-operable press, focus styles, count-up via
  `IntersectionObserver`, and full `prefers-reduced-motion` support.

## Run it

It's a static site — no build step. Open `index.html`, or serve the folder:

```bash
cd landing
python3 -m http.server 8000
# visit http://localhost:8000
```

## Files

| File | Purpose |
| --- | --- |
| `index.html` | Markup & content |
| `styles.css` | All styling, animations, responsive rules |
| `script.js` | Press sequence, ticker, type case, counters, scroll reveals, form |

> A landing-page concept built for the love of the craft. Not affiliated branding.
