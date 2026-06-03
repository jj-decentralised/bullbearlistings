/* ─────────────────────────────────────────────────────────────────────────────
   decentralised.co — landing page interactivity
   Minimal, no dependencies. Everything graceful-degrades.
   ───────────────────────────────────────────────────────────────────────────── */

(() => {
  'use strict';

  const $  = (sel, ctx = document) => ctx.querySelector(sel);
  const $$ = (sel, ctx = document) => Array.from(ctx.querySelectorAll(sel));
  const prefersReducedMotion = window.matchMedia('(prefers-reduced-motion: reduce)').matches;

  /* ── 1. Composing the forme ────────────────────────────────────────────────
     Drop individual movable-type sorts into place one by one (mirrored),
     then flip the whole row, then stamp it.                                 */
  function composeForme() {
    const row = $('#formeRow');
    if (!row) return;
    const sorts = $$('.sort', row);

    if (prefersReducedMotion) {
      row.classList.add('is-flipped');
      sorts.forEach(s => s.classList.add('is-set'));
      return;
    }

    sorts.forEach((sort, i) => {
      // Random tiny rotation per sort to feel hand-set
      const tilt = (Math.random() - 0.5) * 4;
      sort.style.setProperty('--tilt', `${tilt}deg`);
      setTimeout(() => sort.classList.add('is-set'), 220 + i * 70);
    });

    // After the last sort lands, give it a beat (admire the mirrored forme),
    // then flip the chase right-side-up, then stamp.
    const lastLanded = 220 + (sorts.length - 1) * 70 + 520;
    setTimeout(() => row.classList.add('is-flipped'),  lastLanded + 500);
    setTimeout(() => row.classList.add('is-stamped'),  lastLanded + 500 + 900 + 150);
  }

  /* ── 2. The press: pull the bar, advance to the next section ────────────── */
  function wirePress() {
    const press     = $('.press');
    const pullBtn   = $('#pressPull');
    if (!press || !pullBtn) return;

    let cooling = false;
    function pull() {
      if (cooling) return;
      cooling = true;
      press.classList.add('is-pulling');

      // Hold the impression, then release.
      setTimeout(() => press.classList.remove('is-pulling'), 1200);
      setTimeout(() => { cooling = false; }, 1500);

      // Easter egg: a pulled bar advances the reader one section.
      const sections = $$('main > section');
      const viewportMid = window.scrollY + window.innerHeight * 0.4;
      const next = sections.find(s => s.offsetTop > viewportMid);
      if (next) {
        setTimeout(() => next.scrollIntoView({ behavior: 'smooth', block: 'start' }), 350);
      }
    }
    pullBtn.addEventListener('click', pull);

    // Tap anywhere on the bar of the SVG itself.
    const bar = $('#pressBar');
    if (bar) {
      bar.style.cursor = 'pointer';
      bar.addEventListener('click', pull);
    }
  }

  /* ── 3. Scroll-driven rail (the bed sliding under the press) ────────────── */
  function wireRail() {
    const rail = $('#railBed');
    if (!rail) return;
    let ticking = false;

    function update() {
      const h = document.documentElement;
      const max = h.scrollHeight - h.clientHeight;
      const pct = max > 0 ? (window.scrollY / max) * 100 : 0;
      rail.style.width = pct + '%';
      ticking = false;
    }
    window.addEventListener('scroll', () => {
      if (!ticking) { requestAnimationFrame(update); ticking = true; }
    }, { passive: true });
    update();
  }

  /* ── 4. Run the bed: drag-to-scroll the horizontal rail ─────────────────── */
  function wireBed() {
    const rail = $('#bedRail');
    if (!rail) return;

    let isDown = false, startX = 0, startScroll = 0;

    rail.addEventListener('pointerdown', e => {
      isDown = true;
      startX = e.clientX;
      startScroll = rail.scrollLeft;
      rail.classList.add('is-dragging');
      rail.setPointerCapture(e.pointerId);
    });
    rail.addEventListener('pointermove', e => {
      if (!isDown) return;
      rail.scrollLeft = startScroll - (e.clientX - startX);
    });
    ['pointerup', 'pointercancel', 'pointerleave'].forEach(ev =>
      rail.addEventListener(ev, () => {
        isDown = false;
        rail.classList.remove('is-dragging');
      })
    );
  }

  /* ── 5. Pull the bar: subscribe form ────────────────────────────────────── */
  function wireLever() {
    const form   = $('#leverForm');
    const lever  = $('#lever');
    const status = $('#leverStatus');
    const email  = $('#leverEmail');
    if (!form || !lever) return;

    // Hover preview of the pull.
    form.addEventListener('mouseenter', () => lever.classList.add('is-hover'));
    form.addEventListener('mouseleave', () => lever.classList.remove('is-hover'));

    form.addEventListener('submit', e => {
      e.preventDefault();
      const value = email.value.trim();
      const ok = /^[^\s@]+@[^\s@]+\.[^\s@]+$/.test(value);
      if (!ok) {
        status.textContent = 'A working e-mail, please — the press needs an address to send to.';
        status.style.color = '#a31621';
        email.focus();
        return;
      }
      lever.classList.add('is-pulled');
      status.textContent = `Impression made. Look for issue № 184 in ${value.split('@')[1]} shortly.`;
      status.style.color = '';
      email.disabled = true;

      setTimeout(() => lever.classList.remove('is-pulled'), 2200);
    });
  }

  /* ── 6. Section headings: reveal with a brief "stamp" on first sight ───── */
  function wireStampReveals() {
    if (prefersReducedMotion || !('IntersectionObserver' in window)) return;
    const targets = $$('.section-title, .broadsheet__title, .story__head');
    targets.forEach(t => {
      t.style.transition = 'transform 360ms cubic-bezier(.6,.05,.4,1), opacity 360ms';
      t.style.opacity = '0';
      t.style.transform = 'translateY(8px)';
    });
    const io = new IntersectionObserver(entries => {
      entries.forEach(entry => {
        if (entry.isIntersecting) {
          const el = entry.target;
          el.style.opacity = '1';
          el.style.transform = 'translateY(0)';
          io.unobserve(el);
        }
      });
    }, { threshold: 0.2 });
    targets.forEach(t => io.observe(t));
  }

  /* ── Boot ────────────────────────────────────────────────────────────────── */
  document.addEventListener('DOMContentLoaded', () => {
    composeForme();
    wirePress();
    wireRail();
    wireBed();
    wireLever();
    wireStampReveals();
  });
})();
