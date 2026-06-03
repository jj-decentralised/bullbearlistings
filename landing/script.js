/* =========================================================
   Decentralised.co — "Movable Type" interactions
   ========================================================= */
(function () {
  "use strict";

  const reduceMotion = window.matchMedia("(prefers-reduced-motion: reduce)").matches;
  const $ = (sel, ctx = document) => ctx.querySelector(sel);
  const $$ = (sel, ctx = document) => Array.from(ctx.querySelectorAll(sel));

  /* ---------- Loader ---------- */
  window.addEventListener("load", () => {
    const loader = $("#loader");
    if (!loader) return;
    setTimeout(() => loader.classList.add("done"), reduceMotion ? 0 : 900);
  });

  /* ---------- Set the type in the forme (mirror image) ---------- */
  const typeRow = $("#typeRow");
  if (typeRow) {
    typeRow.textContent = "FOR BUILDERS \u00B7 BY BUILDERS";
  }

  /* =========================================================
     THE PRESS — manual print sequence
     idle -> inking -> printing -> done -> (feed out) -> reset
     ========================================================= */
  const press = $("#press");
  const pressBar = $("#pressBar");
  const pressHint = $("#pressHint");
  let printing = false;
  let pulls = 0;

  function setPull(v) {
    if (press) press.style.setProperty("--pull", String(v));
  }

  function wait(ms) {
    return new Promise((res) => setTimeout(res, reduceMotion ? Math.min(ms, 60) : ms));
  }

  async function runPress() {
    if (printing || !press) return;
    printing = true;
    pulls += 1;

    // 1. Ink the forme
    press.dataset.state = "inking";
    if (pressHint) pressHint.textContent = "Charging the ink\u2026";
    await wait(650);

    // 2. Pull the bar — platen descends
    press.dataset.state = "printing";
    if (pressHint) pressHint.textContent = "Pulling the bar\u2026";
    setPull(1);
    await wait(560);

    // 3. Hold the impression
    await wait(260);

    // 4. Release — platen rises, sheet revealed
    setPull(0);
    press.dataset.state = "done";
    if (pressHint) pressHint.textContent = "A clean impression \u2014 pull again";
    await wait(620);

    // 5. Feed the sheet out, then reset for the next pull
    press.classList.add("feeding");
    await wait(780);
    press.classList.remove("feeding");
    press.dataset.state = "idle";
    if (pressHint) {
      pressHint.textContent = pulls === 1
        ? "That\u2019s how a story leaves our shop \u2014 pull again"
        : "Pull the bar \u2192 print an impression";
    }
    printing = false;
  }

  if (pressBar) {
    pressBar.addEventListener("click", runPress);
  }

  // Auto-demo: run one print shortly after load so the hero feels alive
  if (!reduceMotion) {
    window.addEventListener("load", () => setTimeout(runPress, 1900));
  } else if (press) {
    // Static reduced-motion state: show a finished impression
    press.dataset.state = "done";
  }

  /* =========================================================
     MOVABLE TYPE TICKER
     ========================================================= */
  const tickerTrack = $("#tickerTrack");
  if (tickerTrack) {
    const words = [
      "RESEARCH", "DEPTH", "SIGNAL", "WEB3", "NO SHILLING", "CONVICTION",
      "FOUNDERS", "ON-CHAIN", "DENSITY", "IMPRESSIONS", "BUILT TO LAST",
    ];
    // Two identical halves give a seamless -50% loop.
    const buildHalf = () => {
      words.forEach((w) => {
        const word = document.createElement("span");
        word.className = "tick-sort word";
        word.textContent = w;
        tickerTrack.appendChild(word);
        const sep = document.createElement("span");
        sep.className = "tick-sort";
        sep.textContent = "\u2767";
        tickerTrack.appendChild(sep);
      });
    };
    buildHalf();
    buildHalf();
  }

  /* =========================================================
     TYPE CASE / SPECIMEN
     ========================================================= */
  const typeCase = $("#typeCase");
  if (typeCase) {
    const phrase = "DECENTRALISEDCO"; // featured sorts
    const extra = "ABCDEFGHIJKLMNOPQRSTUVWXYZ&\u2014?!".split("");
    const letters = (phrase + " " + extra.join("")).split("");
    letters.forEach((ch) => {
      const sort = document.createElement("span");
      if (ch === " ") {
        sort.className = "sort empty";
      } else {
        sort.className = "sort";
        sort.textContent = ch;
      }
      typeCase.appendChild(sort);
    });
  }

  /* =========================================================
     SCROLL REVEAL
     ========================================================= */
  const revealEls = $$(".step, .card, .colophon, .section-head, .stat, .type-case");
  revealEls.forEach((el) => el.classList.add("reveal"));

  if ("IntersectionObserver" in window && !reduceMotion) {
    const io = new IntersectionObserver(
      (entries) => {
        entries.forEach((e) => {
          if (e.isIntersecting) {
            e.target.classList.add("in");
            io.unobserve(e.target);
          }
        });
      },
      { threshold: 0.18 }
    );
    revealEls.forEach((el) => io.observe(el));
  } else {
    revealEls.forEach((el) => el.classList.add("in"));
  }

  /* =========================================================
     COUNT-UP STATS
     ========================================================= */
  const stats = $$(".stat-num");
  const formatNum = (n) => n.toLocaleString("en-US");

  function countUp(el) {
    const target = parseInt(el.dataset.count, 10) || 0;
    const suffix = el.dataset.suffix || "";
    const zeroWord = el.dataset.zero;

    if (target === 0 && zeroWord) {
      el.textContent = zeroWord;
      return;
    }
    if (reduceMotion) {
      el.textContent = formatNum(target) + suffix;
      return;
    }

    const dur = 1500;
    const start = performance.now();
    function tick(now) {
      const p = Math.min((now - start) / dur, 1);
      const eased = 1 - Math.pow(1 - p, 3);
      el.textContent = formatNum(Math.round(target * eased)) + (p === 1 ? suffix : "");
      if (p < 1) requestAnimationFrame(tick);
    }
    requestAnimationFrame(tick);
  }

  if (stats.length) {
    if ("IntersectionObserver" in window) {
      const sio = new IntersectionObserver(
        (entries) => {
          entries.forEach((e) => {
            if (e.isIntersecting) {
              countUp(e.target);
              sio.unobserve(e.target);
            }
          });
        },
        { threshold: 0.5 }
      );
      stats.forEach((s) => sio.observe(s));
    } else {
      stats.forEach(countUp);
    }
  }

  /* =========================================================
     MOBILE NAV
     ========================================================= */
  const navToggle = $("#navToggle");
  const nav = $(".nav");
  if (navToggle && nav) {
    navToggle.addEventListener("click", () => {
      const open = nav.classList.toggle("open");
      navToggle.setAttribute("aria-expanded", String(open));
    });
    $$("a", nav).forEach((a) =>
      a.addEventListener("click", () => {
        nav.classList.remove("open");
        navToggle.setAttribute("aria-expanded", "false");
      })
    );
  }

  /* =========================================================
     SUBSCRIBE FORM (front-end demo only)
     ========================================================= */
  const form = $("#subscribeForm");
  const note = $("#formNote");
  if (form && note) {
    form.addEventListener("submit", (e) => {
      e.preventDefault();
      const email = $("#email", form).value.trim();
      const valid = /^[^\s@]+@[^\s@]+\.[^\s@]+$/.test(email);
      note.classList.remove("ok", "err");
      if (!valid) {
        note.textContent = "That ink smudged \u2014 please enter a valid email.";
        note.classList.add("err");
        return;
      }
      note.textContent = "Set in type! Your name is on the next print run. \u2767";
      note.classList.add("ok");
      form.reset();
    });
  }
})();
