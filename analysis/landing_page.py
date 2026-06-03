"""Standalone landing page generator for decentralised.co."""

from pathlib import Path
from textwrap import dedent

from config import OUTPUT_DIR


def build_landing_page_html() -> str:
    """Return a self-contained Gutenberg-inspired landing page."""
    return dedent(
        """\
        <!DOCTYPE html>
        <html lang="en">
        <head>
          <meta charset="utf-8">
          <meta name="viewport" content="width=device-width, initial-scale=1">
          <title>decentralised.co - The hand press for modern crypto publishing</title>
          <meta
            name="description"
            content="A landing page concept for decentralised.co inspired by the deliberate, manual mechanics of Gutenberg's printing press."
          >
          <style>
            :root {
              --paper: #efe2c6;
              --paper-deep: #dbc39b;
              --ink: #19130d;
              --ink-soft: #463425;
              --gold: #ae7e39;
              --gold-soft: rgba(174, 126, 57, 0.18);
              --line: rgba(25, 19, 13, 0.16);
              --shadow: rgba(25, 19, 13, 0.22);
              --accent: #6a1e14;
              --panel: rgba(255, 252, 244, 0.76);
              --max-width: 1180px;
            }

            * {
              box-sizing: border-box;
            }

            html {
              scroll-behavior: smooth;
            }

            body {
              margin: 0;
              font-family: Georgia, "Times New Roman", serif;
              color: var(--ink);
              background:
                radial-gradient(circle at top, rgba(255, 248, 231, 0.92), transparent 38%),
                linear-gradient(180deg, #f7edd7 0%, #ead8b4 38%, #dcc095 100%);
              min-height: 100vh;
            }

            body::before {
              content: "";
              position: fixed;
              inset: 0;
              pointer-events: none;
              background:
                linear-gradient(rgba(25, 19, 13, 0.02), rgba(25, 19, 13, 0.02)),
                repeating-linear-gradient(
                  0deg,
                  transparent 0,
                  transparent 3px,
                  rgba(255, 255, 255, 0.05) 4px
                ),
                repeating-linear-gradient(
                  90deg,
                  transparent 0,
                  transparent 2px,
                  rgba(25, 19, 13, 0.018) 3px
                );
              mix-blend-mode: multiply;
              opacity: 0.6;
            }

            a {
              color: inherit;
              text-decoration: none;
            }

            .page {
              position: relative;
              max-width: var(--max-width);
              margin: 0 auto;
              padding: 28px 24px 80px;
            }

            .topbar {
              display: flex;
              align-items: center;
              justify-content: space-between;
              gap: 24px;
              padding: 12px 0 20px;
              border-bottom: 1px solid var(--line);
              text-transform: uppercase;
              letter-spacing: 0.18em;
              font-size: 0.76rem;
            }

            .brand {
              font-weight: 700;
            }

            .topbar nav {
              display: flex;
              gap: 18px;
              color: var(--ink-soft);
            }

            .hero {
              display: grid;
              grid-template-columns: 1.08fr 0.92fr;
              gap: 44px;
              padding: 56px 0 44px;
              align-items: center;
            }

            .eyebrow {
              display: inline-flex;
              align-items: center;
              gap: 10px;
              padding: 10px 14px;
              border: 1px solid var(--line);
              background: rgba(255, 250, 240, 0.54);
              border-radius: 999px;
              text-transform: uppercase;
              letter-spacing: 0.18em;
              font-size: 0.73rem;
              margin-bottom: 20px;
            }

            .hero h1 {
              margin: 0 0 18px;
              font-size: clamp(3rem, 7vw, 6rem);
              line-height: 0.94;
              letter-spacing: -0.04em;
              max-width: 10ch;
            }

            .hero p {
              max-width: 62ch;
              margin: 0 0 24px;
              font-size: 1.08rem;
              line-height: 1.8;
              color: var(--ink-soft);
            }

            .actions {
              display: flex;
              flex-wrap: wrap;
              gap: 14px;
              margin: 32px 0 28px;
            }

            .button {
              display: inline-flex;
              align-items: center;
              justify-content: center;
              gap: 12px;
              min-width: 180px;
              padding: 15px 22px;
              border-radius: 999px;
              border: 1px solid var(--ink);
              box-shadow: 0 12px 30px rgba(25, 19, 13, 0.08);
              transition: transform 180ms ease, box-shadow 180ms ease, background 180ms ease;
            }

            .button:hover {
              transform: translateY(-2px);
              box-shadow: 0 16px 34px rgba(25, 19, 13, 0.12);
            }

            .button.primary {
              background: var(--ink);
              color: var(--paper);
            }

            .button.secondary {
              background: rgba(255, 251, 242, 0.64);
            }

            .hero-note {
              display: grid;
              grid-template-columns: repeat(3, minmax(0, 1fr));
              gap: 14px;
            }

            .note-card {
              padding: 16px 18px;
              background: var(--panel);
              border: 1px solid var(--line);
              border-radius: 18px;
              box-shadow: 0 12px 30px rgba(25, 19, 13, 0.05);
            }

            .note-card strong {
              display: block;
              margin-bottom: 8px;
              font-size: 0.9rem;
              text-transform: uppercase;
              letter-spacing: 0.12em;
            }

            .note-card span {
              color: var(--ink-soft);
              line-height: 1.6;
              font-size: 0.95rem;
            }

            .press-frame {
              position: relative;
              padding: 30px;
              background:
                linear-gradient(180deg, rgba(255, 250, 240, 0.68), rgba(234, 216, 180, 0.62)),
                rgba(255, 250, 240, 0.34);
              border: 1px solid rgba(25, 19, 13, 0.12);
              border-radius: 32px;
              box-shadow:
                inset 0 1px 0 rgba(255, 255, 255, 0.56),
                0 22px 60px rgba(25, 19, 13, 0.12);
              overflow: hidden;
            }

            .press-frame::after {
              content: "Hand-operated logic";
              position: absolute;
              top: 20px;
              right: 22px;
              font-size: 0.72rem;
              letter-spacing: 0.16em;
              text-transform: uppercase;
              color: var(--ink-soft);
            }

            .press {
              position: relative;
              min-height: 530px;
            }

            .wood-post,
            .beam,
            .bed,
            .lever,
            .roller,
            .handle,
            .type-case {
              position: absolute;
              background: linear-gradient(180deg, #6d4a2a 0%, #4d311d 100%);
            }

            .wood-post {
              top: 80px;
              width: 28px;
              height: 290px;
              border-radius: 18px;
              box-shadow: inset 0 -10px 18px rgba(0, 0, 0, 0.24);
            }

            .wood-post.left {
              left: 56px;
            }

            .wood-post.right {
              right: 56px;
            }

            .beam {
              top: 88px;
              left: 72px;
              right: 72px;
              height: 24px;
              border-radius: 14px;
              box-shadow: inset 0 -4px 12px rgba(0, 0, 0, 0.24);
            }

            .screw {
              position: absolute;
              top: 110px;
              left: 50%;
              width: 24px;
              height: 116px;
              transform: translateX(-50%);
              border-radius: 14px;
              background:
                repeating-linear-gradient(
                  180deg,
                  #b98a3d 0,
                  #b98a3d 8px,
                  #8d652d 8px,
                  #8d652d 16px
                );
              box-shadow:
                0 8px 24px rgba(25, 19, 13, 0.18),
                inset 0 2px 0 rgba(255, 255, 255, 0.24);
            }

            .platen {
              position: absolute;
              top: 206px;
              left: 50%;
              width: min(76%, 370px);
              height: 34px;
              transform: translateX(-50%);
              border-radius: 14px;
              background: linear-gradient(180deg, #33251a 0%, #1f150d 100%);
              box-shadow: 0 10px 22px rgba(25, 19, 13, 0.22);
            }

            .bed {
              left: 68px;
              right: 68px;
              bottom: 112px;
              height: 24px;
              border-radius: 16px;
              box-shadow: inset 0 -4px 12px rgba(0, 0, 0, 0.24);
            }

            .sheet {
              position: absolute;
              left: 50%;
              top: 248px;
              width: min(72%, 340px);
              padding: 26px 24px;
              transform: translateX(-50%);
              background:
                linear-gradient(180deg, rgba(255, 255, 255, 0.86), rgba(247, 236, 214, 0.88));
              border: 1px solid rgba(25, 19, 13, 0.12);
              box-shadow:
                0 18px 40px rgba(25, 19, 13, 0.16),
                inset 0 1px 0 rgba(255, 255, 255, 0.72);
              animation: press-sheet 4.6s ease-in-out infinite;
              transform-origin: center top;
            }

            .sheet small,
            .sheet strong {
              display: block;
              text-transform: uppercase;
              letter-spacing: 0.16em;
            }

            .sheet small {
              margin-bottom: 12px;
              font-size: 0.72rem;
              color: var(--ink-soft);
            }

            .sheet strong {
              font-size: 1.55rem;
              line-height: 1.1;
              margin-bottom: 12px;
            }

            .sheet p {
              margin: 0;
              font-size: 0.98rem;
              line-height: 1.7;
              color: var(--ink-soft);
            }

            .type-case {
              left: 42px;
              bottom: 32px;
              width: 214px;
              padding: 12px;
              border-radius: 22px;
              box-shadow: 0 14px 34px rgba(25, 19, 13, 0.18);
            }

            .type-grid {
              display: grid;
              grid-template-columns: repeat(4, 1fr);
              gap: 8px;
            }

            .type-block {
              display: grid;
              place-items: center;
              aspect-ratio: 1;
              border-radius: 12px;
              background: linear-gradient(180deg, #ead3aa 0%, #c8a267 100%);
              color: #2d1a0d;
              font-size: 0.9rem;
              font-weight: 700;
              box-shadow: inset 0 -3px 10px rgba(25, 19, 13, 0.18);
            }

            .roller {
              right: 80px;
              bottom: 52px;
              width: 28px;
              height: 132px;
              border-radius: 20px;
            }

            .roller::before {
              content: "";
              position: absolute;
              left: -32px;
              top: 32px;
              width: 68px;
              height: 38px;
              border-radius: 999px;
              background: linear-gradient(180deg, #3a2818 0%, #20150c 100%);
              box-shadow: inset 0 -4px 10px rgba(0, 0, 0, 0.25);
            }

            .handle {
              right: 36px;
              top: 128px;
              width: 148px;
              height: 12px;
              border-radius: 999px;
              transform: rotate(-24deg);
              transform-origin: right center;
              animation: pull-bar 4.6s ease-in-out infinite;
              box-shadow: inset 0 -3px 8px rgba(0, 0, 0, 0.22);
            }

            .handle::after {
              content: "";
              position: absolute;
              left: -10px;
              top: -9px;
              width: 30px;
              height: 30px;
              border-radius: 50%;
              background: linear-gradient(180deg, #b98a3d 0%, #865a24 100%);
            }

            .press-caption {
              position: absolute;
              left: 34px;
              right: 34px;
              top: 26px;
              display: flex;
              justify-content: space-between;
              gap: 16px;
              font-size: 0.8rem;
              letter-spacing: 0.1em;
              text-transform: uppercase;
              color: var(--ink-soft);
            }

            .section {
              padding: 34px 0;
            }

            .section-heading {
              display: grid;
              grid-template-columns: 220px 1fr;
              gap: 24px;
              align-items: start;
              margin-bottom: 24px;
            }

            .section-heading .kicker {
              font-size: 0.82rem;
              letter-spacing: 0.18em;
              text-transform: uppercase;
              color: var(--ink-soft);
            }

            .section-heading h2 {
              margin: 0 0 10px;
              font-size: clamp(2rem, 4vw, 3.5rem);
              line-height: 1;
              letter-spacing: -0.03em;
            }

            .section-heading p {
              margin: 0;
              max-width: 70ch;
              color: var(--ink-soft);
              line-height: 1.8;
              font-size: 1.02rem;
            }

            .process-grid,
            .feature-grid,
            .manifesto-grid,
            .metric-grid,
            .footer-grid {
              display: grid;
              gap: 18px;
            }

            .process-grid {
              grid-template-columns: repeat(4, minmax(0, 1fr));
            }

            .feature-grid {
              grid-template-columns: repeat(3, minmax(0, 1fr));
            }

            .manifesto-grid {
              grid-template-columns: 1.1fr 0.9fr;
            }

            .metric-grid {
              grid-template-columns: repeat(4, minmax(0, 1fr));
            }

            .card {
              position: relative;
              padding: 22px;
              border-radius: 24px;
              border: 1px solid var(--line);
              background: var(--panel);
              box-shadow:
                inset 0 1px 0 rgba(255, 255, 255, 0.54),
                0 12px 32px rgba(25, 19, 13, 0.06);
            }

            .card .index {
              display: inline-flex;
              width: 42px;
              height: 42px;
              align-items: center;
              justify-content: center;
              border-radius: 50%;
              margin-bottom: 18px;
              background: var(--gold-soft);
              border: 1px solid rgba(174, 126, 57, 0.22);
              font-size: 0.84rem;
              font-weight: 700;
              letter-spacing: 0.12em;
              text-transform: uppercase;
            }

            .card h3 {
              margin: 0 0 12px;
              font-size: 1.4rem;
            }

            .card p,
            .card li {
              margin: 0;
              color: var(--ink-soft);
              line-height: 1.75;
              font-size: 0.98rem;
            }

            .feature-grid .card::before {
              content: "";
              position: absolute;
              inset: 16px;
              border: 1px solid rgba(25, 19, 13, 0.08);
              border-radius: 18px;
              pointer-events: none;
            }

            .feature-label {
              display: inline-flex;
              margin-bottom: 18px;
              padding: 8px 12px;
              border-radius: 999px;
              background: rgba(106, 30, 20, 0.08);
              color: var(--accent);
              font-size: 0.75rem;
              letter-spacing: 0.15em;
              text-transform: uppercase;
            }

            .feature-list {
              margin: 16px 0 0;
              padding-left: 18px;
            }

            .broadside {
              padding: 28px;
              border-radius: 28px;
              border: 1px solid var(--line);
              background:
                linear-gradient(180deg, rgba(255, 253, 246, 0.82), rgba(243, 229, 198, 0.72));
              box-shadow: 0 18px 42px rgba(25, 19, 13, 0.08);
            }

            .broadside .masthead {
              display: flex;
              align-items: baseline;
              justify-content: space-between;
              gap: 16px;
              padding-bottom: 18px;
              border-bottom: 1px solid var(--line);
              text-transform: uppercase;
              letter-spacing: 0.16em;
              font-size: 0.78rem;
            }

            .broadside h3 {
              margin: 20px 0 12px;
              font-size: 2rem;
              line-height: 1.05;
            }

            .broadside p {
              margin: 0;
              color: var(--ink-soft);
              line-height: 1.8;
            }

            .quote {
              display: flex;
              flex-direction: column;
              justify-content: space-between;
              min-height: 100%;
            }

            .quote blockquote {
              margin: 0;
              font-size: clamp(1.5rem, 3vw, 2.4rem);
              line-height: 1.15;
              letter-spacing: -0.02em;
            }

            .quote footer {
              margin-top: 22px;
              color: var(--ink-soft);
              text-transform: uppercase;
              letter-spacing: 0.14em;
              font-size: 0.8rem;
            }

            .metric {
              text-align: center;
              padding: 28px 18px;
            }

            .metric strong {
              display: block;
              margin-bottom: 10px;
              font-size: clamp(1.8rem, 4vw, 3rem);
              letter-spacing: -0.04em;
            }

            .metric span {
              color: var(--ink-soft);
              line-height: 1.6;
            }

            .cta {
              margin-top: 28px;
              padding: 32px;
              border-radius: 32px;
              color: var(--paper);
              background:
                radial-gradient(circle at top left, rgba(239, 226, 198, 0.12), transparent 34%),
                linear-gradient(135deg, #251912 0%, #140d08 100%);
              box-shadow: 0 22px 58px rgba(20, 13, 8, 0.32);
            }

            .cta h2,
            .cta p,
            .cta .kicker {
              color: inherit;
            }

            .cta .button.secondary {
              border-color: rgba(239, 226, 198, 0.42);
              color: var(--paper);
              background: rgba(239, 226, 198, 0.08);
            }

            .footer-grid {
              grid-template-columns: 1.2fr 0.8fr;
              align-items: center;
            }

            .footer-mark {
              color: rgba(239, 226, 198, 0.72);
              text-transform: uppercase;
              letter-spacing: 0.18em;
              font-size: 0.78rem;
            }

            .footer-note {
              color: rgba(239, 226, 198, 0.72);
              line-height: 1.8;
            }

            @keyframes pull-bar {
              0%,
              18%,
              100% {
                transform: rotate(-24deg);
              }
              46%,
              62% {
                transform: rotate(-6deg);
              }
            }

            @keyframes press-sheet {
              0%,
              18%,
              100% {
                transform: translateX(-50%) translateY(0) scale(1);
                box-shadow:
                  0 18px 40px rgba(25, 19, 13, 0.16),
                  inset 0 1px 0 rgba(255, 255, 255, 0.72);
              }
              46%,
              62% {
                transform: translateX(-50%) translateY(-12px) scale(0.985);
                box-shadow:
                  0 8px 22px rgba(25, 19, 13, 0.12),
                  inset 0 1px 0 rgba(255, 255, 255, 0.72);
              }
            }

            @media (max-width: 980px) {
              .hero,
              .section-heading,
              .manifesto-grid,
              .footer-grid {
                grid-template-columns: 1fr;
              }

              .process-grid,
              .metric-grid {
                grid-template-columns: repeat(2, minmax(0, 1fr));
              }

              .feature-grid {
                grid-template-columns: 1fr;
              }

              .hero h1 {
                max-width: 12ch;
              }
            }

            @media (max-width: 720px) {
              .page {
                padding-left: 16px;
                padding-right: 16px;
              }

              .topbar {
                flex-direction: column;
                align-items: flex-start;
              }

              .topbar nav {
                flex-wrap: wrap;
              }

              .hero-note,
              .process-grid,
              .metric-grid {
                grid-template-columns: 1fr;
              }

              .press {
                min-height: 440px;
              }

              .wood-post.left {
                left: 18px;
              }

              .wood-post.right {
                right: 18px;
              }

              .beam,
              .bed {
                left: 34px;
                right: 34px;
              }

              .type-case {
                left: 12px;
                width: 182px;
              }

              .roller {
                right: 34px;
              }
            }
          </style>
        </head>
        <body>
          <main class="page" id="top">
            <header class="topbar">
              <div class="brand">decentralised.co</div>
              <nav>
                <a href="#process">How it works</a>
                <a href="#edition">The edition</a>
                <a href="#workshop">Workshop</a>
                <a href="#publish">Publish</a>
              </nav>
            </header>

            <section class="hero">
              <div>
                <div class="eyebrow">Issue no. 01 / Manual craft for digital markets</div>
                <h1>Built like a hand press. Published for the onchain age.</h1>
                <p>
                  Gutenberg's press was powerful because it was systematic: letters were set by hand,
                  locked into place, inked deliberately, then pressed into a sheet that could travel.
                  decentralised.co turns fragmented crypto signals into something equally legible:
                  carefully composed theses, research editions, and launch narratives that people can act on.
                </p>
                <div class="actions">
                  <a class="button primary" href="#publish">Read the first edition</a>
                  <a class="button secondary" href="#workshop">Enter the workshop</a>
                </div>
                <div class="hero-note">
                  <div class="note-card">
                    <strong>Set the type</strong>
                    <span>Curate signals, market structure, and narratives one sharp thesis at a time.</span>
                  </div>
                  <div class="note-card">
                    <strong>Ink the forme</strong>
                    <span>Apply editorial pressure so insights land clearly instead of dissolving into noise.</span>
                  </div>
                  <div class="note-card">
                    <strong>Pull the bar</strong>
                    <span>Publish a finished edition that moves from idea to distribution without losing detail.</span>
                  </div>
                </div>
              </div>

              <div class="press-frame" aria-hidden="true">
                <div class="press">
                  <div class="press-caption">
                    <span>Wooden frame</span>
                    <span>Composed type</span>
                    <span>Printed sheet</span>
                  </div>
                  <div class="wood-post left"></div>
                  <div class="wood-post right"></div>
                  <div class="beam"></div>
                  <div class="screw"></div>
                  <div class="platen"></div>
                  <div class="sheet">
                    <small>decentralised.co / first pressing</small>
                    <strong>The market's scattered type, assembled into one clear page.</strong>
                    <p>
                      Research, creative direction, and crypto-native storytelling shaped through a manual,
                      repeatable publishing rhythm inspired by the first print workshops.
                    </p>
                  </div>
                  <div class="bed"></div>
                  <div class="type-case">
                    <div class="type-grid">
                      <div class="type-block">A</div>
                      <div class="type-block">R</div>
                      <div class="type-block">C</div>
                      <div class="type-block">H</div>
                      <div class="type-block">N</div>
                      <div class="type-block">O</div>
                      <div class="type-block">D</div>
                      <div class="type-block">E</div>
                    </div>
                  </div>
                  <div class="roller"></div>
                  <div class="handle"></div>
                </div>
              </div>
            </section>

            <section class="section" id="process">
              <div class="section-heading">
                <div class="kicker">The press logic</div>
                <div>
                  <h2>How a manual press becomes a modern landing page.</h2>
                  <p>
                    The earliest print shops did not rely on automation. They relied on sequence, discipline,
                    and touch. This concept borrows that structure: composition before amplification, craft before
                    scale, and a finished page that looks intentional from the first impression to the last.
                  </p>
                </div>
              </div>

              <div class="process-grid">
                <article class="card">
                  <div class="index">01</div>
                  <h3>Compose</h3>
                  <p>
                    Gutenberg's compositors assembled individual letters into a locked forme. We mirror that by
                    arranging research fragments, token narratives, and market signals into a single editorial frame.
                  </p>
                </article>
                <article class="card">
                  <div class="index">02</div>
                  <h3>Ink</h3>
                  <p>
                    Before paper touched the press, ink had to be applied evenly by hand. Here that becomes visual
                    hierarchy, tone, and pacing so the message arrives with density, not clutter.
                  </p>
                </article>
                <article class="card">
                  <div class="index">03</div>
                  <h3>Press</h3>
                  <p>
                    A strong pull of the bar created one decisive impression. The site uses bold headlines, framed
                    sections, and sharp calls to action to create the same sense of impact.
                  </p>
                </article>
                <article class="card">
                  <div class="index">04</div>
                  <h3>Distribute</h3>
                  <p>
                    Finished sheets were dried, stacked, and sent outward. decentralised.co extends that final step
                    into newsletters, launches, investor updates, and high-conviction publishing.
                  </p>
                </article>
              </div>
            </section>

            <section class="section" id="edition">
              <div class="section-heading">
                <div class="kicker">The edition</div>
                <div>
                  <h2>A broadsheet for crypto teams that need clarity.</h2>
                  <p>
                    The look is parchment and ink, but the positioning is practical. This landing page frames
                    decentralised.co as a publishing workshop for crypto-native brands, protocols, and researchers
                    that want better narrative machinery.
                  </p>
                </div>
              </div>

              <div class="feature-grid">
                <article class="card">
                  <div class="feature-label">Type case</div>
                  <h3>Editorial research</h3>
                  <p>
                    Every strong edition begins with arranged type. Build thought pieces, market explainers, and
                    strategic intelligence from scattered onchain inputs.
                  </p>
                  <ul class="feature-list">
                    <li>Market structure writeups</li>
                    <li>Narrative positioning</li>
                    <li>Signal-to-story synthesis</li>
                  </ul>
                </article>
                <article class="card">
                  <div class="feature-label">Press run</div>
                  <h3>Launch narratives</h3>
                  <p>
                    A press is only useful when it can reproduce a strong page consistently. Turn product launches
                    and ecosystem moments into cohesive campaigns with real publishing cadence.
                  </p>
                  <ul class="feature-list">
                    <li>Landing pages with editorial weight</li>
                    <li>Launch concepts and campaign arcs</li>
                    <li>Founder and protocol storytelling</li>
                  </ul>
                </article>
                <article class="card">
                  <div class="feature-label">Distribution ledger</div>
                  <h3>Audience delivery</h3>
                  <p>
                    The final sheet has to travel. Package the work for newsletters, investor memos, partner decks,
                    community drops, and whatever channel best carries the impression outward.
                  </p>
                  <ul class="feature-list">
                    <li>Newsletter-ready structure</li>
                    <li>Portable issue-based format</li>
                    <li>Clear conversion paths</li>
                  </ul>
                </article>
              </div>
            </section>

            <section class="section" id="workshop">
              <div class="section-heading">
                <div class="kicker">Inside the workshop</div>
                <div>
                  <h2>Manual mechanics, translated into digital trust.</h2>
                  <p>
                    What made the original press revolutionary was not only the machine. It was the workflow around
                    it. This concept uses that same workshop language to make decentralised.co feel crafted, rigorous,
                    and intentionally human in a landscape full of templates.
                  </p>
                </div>
              </div>

              <div class="manifesto-grid">
                <article class="broadside">
                  <div class="masthead">
                    <span>decentralised gazette</span>
                    <span>Vol. 1</span>
                  </div>
                  <h3>Publish fewer things. Print stronger ideas.</h3>
                  <p>
                    The page positions decentralised.co less like a generic agency and more like a specialist print
                    house for the crypto era: careful selection, strong point of view, and repeatable publishing
                    systems that can support both prestige and performance.
                  </p>
                </article>

                <article class="card quote">
                  <blockquote>
                    "The first presses won because every impression felt intentional. This landing page should make
                    decentralised.co feel the same way."
                  </blockquote>
                  <footer>Creative direction / Gutenberg-inspired system</footer>
                </article>
              </div>
            </section>

            <section class="section">
              <div class="metric-grid">
                <article class="card metric">
                  <strong>4</strong>
                  <span>Manual press stages translated into the site's visual and messaging structure.</span>
                </article>
                <article class="card metric">
                  <strong>1</strong>
                  <span>Clear editorial thesis driving the page instead of a generic crypto homepage stack.</span>
                </article>
                <article class="card metric">
                  <strong>0</strong>
                  <span>Template tropes, neon clutter, or exchange-style dashboard noise.</span>
                </article>
                <article class="card metric">
                  <strong>100%</strong>
                  <span>Self-contained HTML that can be reviewed quickly, shared instantly, and adapted later.</span>
                </article>
              </div>
            </section>

            <section class="section cta" id="publish">
              <div class="footer-grid">
                <div>
                  <div class="kicker">Ready for the next issue?</div>
                  <h2>Give decentralised.co a front page that feels printed with conviction.</h2>
                  <p>
                    Use this concept as the foundation for a live site, a launch microsite, or an editorial home for
                    research-led crypto publishing.
                  </p>
                </div>
                <div>
                  <div class="actions">
                    <a class="button primary" href="mailto:editor@decentralised.co">Commission the edition</a>
                    <a class="button secondary" href="#top">Back to masthead</a>
                  </div>
                  <div class="footer-mark">decentralised.co / hand press concept</div>
                  <p class="footer-note">
                    Crafted as a standalone artifact so it can be reviewed immediately, then moved into a production
                    stack whenever the site is ready.
                  </p>
                </div>
              </div>
            </section>
          </main>
        </body>
        </html>
        """
    )


def generate_decentralised_landing_page(output_path: Path | None = None) -> Path:
    """Write the landing page HTML to disk and return the path."""
    target = output_path or OUTPUT_DIR / "decentralised_co_landing_page.html"
    target.write_text(build_landing_page_html(), encoding="utf-8")
    print(f"Landing page saved: {target}")
    return target
