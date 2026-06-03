# decentralised.co — "A press, re-pressed."

A landing-page concept for [decentralised.co](https://decentralised.co)
that uses Gutenberg's printing press — the original technology for
distributing trustworthy information — as the page's spine.

The press isn't decoration. It's the thesis: in 1450 a goldsmith in Mainz
broke a thousand-year monopoly on what could be read; decentralised.co
covers the networks doing roughly the same job for value, today.

## The press → the page

Each of the six stages of operating a Gutenberg press maps to one
section, in order:

| Press stage | Page section |
|---|---|
| 1. Composing the type | **Hero / The Forme** — the brand mark composes itself letter-by-letter from movable-type sorts, mirrored as a real forme would be set, then flips right-side-up and stamps. |
| 2. Inking the forme | **Manifesto / Ink the Type** — a two-column statement with a Garamond drop-cap and a small rubric for the by-line. |
| 3. Laying the sheet | **The Broadsheet** — four lead stories laid out as a newspaper front page with column rules and red rubrics. |
| 4. Running the bed | **Featured Research** — a horizontal drag-to-slide rail of archive cards. |
| 5. Pulling the bar | **Newsletter / Pull the Bar** — the signup form. The form's lever pulls and "stamps" your e-mail onto a fresh sheet on submit. |
| 6. The colophon | **Footer** — printed-in-this-house mark, edition number in Roman numerals. |

There's a working press SVG in the hero. Click the bar (or the "Pull the
bar →" caption) and the lever rotates, the platen descends, the bed
slides back under the screw, and a freshly-printed sheet emerges. As an
Easter egg, pulling the bar also advances the reader to the next
section.

## Stack

Plain HTML, CSS, JS. No build step. No framework. No tracking.

```
landing/
├── index.html      semantic structure, hand-drawn SVG of the press
├── styles.css      antique-paper palette, letterpress aesthetic, mechanical motion
├── script.js       composing-the-forme animation, bar pull, drag-rail, subscribe form
└── README.md
```

## Type

- **EB Garamond** — running text
- **IM Fell English / SC** — pull-quotes, kickers, rubrics
- **UnifrakturMaguntia** — the masthead and drop-caps
- **JetBrains Mono** — the movable-type sorts that spell the brand

All loaded from Google Fonts.

## Run it

```bash
cd landing
python3 -m http.server 8000
# then open http://localhost:8000
```

Or just open `index.html` directly — fonts will load from the CDN.

## Notes

- Respects `prefers-reduced-motion`: animations collapse to instant
  states, the composing-the-forme sequence settles immediately.
- All interactivity is keyboard-reachable; the lever has an accessible
  button, the bed rail supports keyboard scrolling via tab + arrow keys
  on its scroll container.
- The subscribe form is wired to validate but not actually submit — drop
  in your provider (Substack, Beehiiv, ConvertKit) in `wireLever()` in
  `script.js`.
