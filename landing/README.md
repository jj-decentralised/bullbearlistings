# decentralised.co — Gutenberg landing page

A static, self‑contained landing page concept for **decentralised.co** that
borrows the visual grammar of a 15th‑century printing shop:

- **Parchment paper** with subtle laid‑paper grain and warm, off‑white tone.
- **Lamp‑black** ink on the page, with a single **vermillion rubrication** —
  the same two‑colour treatment used in incunabula like the B42 Bible.
- **Blackletter (Fraktur)** display sorts for drop caps and ornamental glyphs,
  set against an italic Garamond text face.
- An **interactive Gutenberg press** rendered entirely in inline SVG. Clicking
  *Pull the lever* — or any of the five steps — animates the apparatus through
  the canonical motions of letterpress printing:

  1. **Compose** — letters set into a stick.
  2. **Lock the forme** — the type is wedged into a frame.
  3. **Ink** — leather ink balls dab the raised faces (the type darkens).
  4. **Press** — the lever pulls, the screw drives the platen down.
  5. **Reveal** — the frisket lifts and the printed sheet appears, set in
     blackletter.

Each step is paired with a short caption that maps the mechanical action to
how an essay actually moves through the decentralised.co editorial process.

## Files

- `index.html` — single document with semantic landmarks.
- `styles.css` — paper, ink, type, press apparatus, layout.
- `script.js` — drives the 5‑step animation, the subscribe form, smooth scroll.

## Running it

It's pure static HTML — open `index.html` in a browser, or serve the folder:

```bash
cd landing
python3 -m http.server 8000
# then visit http://localhost:8000
```

No build step, no framework. Fonts come from Google Fonts (EB Garamond,
Cormorant Garamond, IBM Plex Mono, UnifrakturCook).

## Notes on accessibility

- The press animation honours `prefers-reduced-motion`.
- Each step is a real `<button>`, focusable from the keyboard, with a live
  region (`#pressReadout`) announcing the current step.
- The hero drop cap is duplicated in an `.sr-only` span so screen readers
  don't pronounce "ecentralised".
