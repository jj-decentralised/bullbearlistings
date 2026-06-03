/* =========================================================
   Decentralised.co — press mechanics
   ========================================================= */
(function () {
  "use strict";

  const prefersReduced = window.matchMedia(
    "(prefers-reduced-motion: reduce)"
  ).matches;

  /* ---------- 1. Compose the hero headline letter by letter ---------- */
  function composeHeadline() {
    const composers = document.querySelectorAll(".composer");
    let globalDelay = 0;

    composers.forEach((node) => {
      const text = node.getAttribute("data-text") || "";
      node.textContent = "";
      [...text].forEach((ch) => {
        const span = document.createElement("span");
        span.className = "glyph" + (ch === " " ? " space" : "");
        span.textContent = ch === " " ? "\u00a0" : ch;
        if (!prefersReduced) {
          span.style.animationDelay = globalDelay + "ms";
          globalDelay += 38;
        } else {
          span.style.animation = "none";
          span.style.opacity = "1";
          span.style.transform = "none";
        }
        node.appendChild(span);
      });
    });
  }

  /* ---------- 2. Fill the composing stick with movable type ---------- */
  function fillComposingStick() {
    const row = document.getElementById("slugRow");
    if (!row) return;
    const phrase = "DECENTRALISED";
    [...phrase].forEach((ch, i) => {
      const sort = document.createElement("span");
      sort.className = "sort";
      sort.textContent = ch;
      sort.style.animationDelay = prefersReduced ? "0ms" : 700 + i * 70 + "ms";
      // a couple of sorts shown face-forward for legibility/charm
      row.appendChild(sort);
    });
  }

  /* ---------- 3. The interactive press ---------- */
  function initPress() {
    const machine = document.getElementById("pressMachine");
    const lever = document.getElementById("lever");
    const stateLabel = document.getElementById("pressState");
    const counter = document.getElementById("impressionCount");
    if (!machine || !lever) return;

    let impressions = 0;
    let busy = false;

    const setState = (state, label) => {
      machine.dataset.state = state;
      if (stateLabel) stateLabel.textContent = label;
    };

    function pull() {
      if (busy) return;
      busy = true;

      // motion 1: ink the forme
      setState("inked", "Inking");

      const t1 = prefersReduced ? 0 : 450;
      const t2 = prefersReduced ? 0 : 600;
      const t3 = prefersReduced ? 0 : 700;

      setTimeout(() => {
        // motion 2: pull the bar, platen bites down
        setState("pressing", "Pressing");
        setTimeout(() => {
          // motion 3: lift + reveal the printed sheet
          setState("printed", "Printed");
          impressions += 1;
          if (counter) counter.textContent = impressions;

          setTimeout(() => {
            // reset to ready for the next pull, keep the print visible briefly
            setState("ready", "Ready");
            busy = false;
          }, prefersReduced ? 0 : 1600);
        }, t2);
      }, t1);

      void t3;
    }

    lever.addEventListener("click", pull);
    lever.addEventListener("keydown", (e) => {
      if (e.key === "Enter" || e.key === " ") {
        e.preventDefault();
        pull();
      }
    });

    // also let the "Pull the press" hero button trigger a pull + scroll
    document.querySelectorAll('a[href="#press"]').forEach((a) => {
      a.addEventListener("click", () => {
        // small delay so the section is in view before the dramatic pull
        setTimeout(pull, prefersReduced ? 0 : 650);
      });
    });
  }

  /* ---------- 4. Reveal-on-scroll for steps & sheets ---------- */
  function initReveal() {
    if (prefersReduced || !("IntersectionObserver" in window)) return;
    const targets = document.querySelectorAll(".step, .sheet");
    targets.forEach((el) => {
      el.style.opacity = "0";
      el.style.transform = "translateY(24px)";
      el.style.transition = "opacity 0.6s ease, transform 0.6s ease";
    });
    const io = new IntersectionObserver(
      (entries) => {
        entries.forEach((entry, i) => {
          if (entry.isIntersecting) {
            const el = entry.target;
            el.style.transitionDelay = (i % 4) * 90 + "ms";
            el.style.opacity = "1";
            el.style.transform = "none";
            io.unobserve(el);
          }
        });
      },
      { threshold: 0.18 }
    );
    targets.forEach((el) => io.observe(el));
  }

  /* ---------- 5. Subscribe form ---------- */
  function initSubscribe() {
    const form = document.getElementById("subForm");
    const note = document.getElementById("subNote");
    const input = document.getElementById("subEmail");
    if (!form || !note || !input) return;

    form.addEventListener("submit", (e) => {
      e.preventDefault();
      const value = input.value.trim();
      const valid = /^[^\s@]+@[^\s@]+\.[^\s@]+$/.test(value);
      if (!valid) {
        note.textContent = "That impression smudged — check the address.";
        note.className = "sub-note err";
        input.focus();
        return;
      }
      note.textContent = "Set in type. Your first sheet is on the press.";
      note.className = "sub-note ok";
      form.reset();
    });
  }

  /* ---------- boot ---------- */
  document.addEventListener("DOMContentLoaded", () => {
    composeHeadline();
    fillComposingStick();
    initPress();
    initReveal();
    initSubscribe();
  });
})();
