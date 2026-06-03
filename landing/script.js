/* =========================================================
   decentralised.co — Gutenberg press interaction
   Drives a 5‑step animation across the SVG apparatus.
   ========================================================= */
(function () {
  "use strict";

  const stage = document.querySelector(".press__stage");
  const stepEls = Array.from(document.querySelectorAll(".press__step"));
  const readout = document.getElementById("pressReadout");
  const pullBtn = document.getElementById("pullLever");

  if (!stage || !stepEls.length) return;

  const STEP_NAMES = ["Compose", "Lock the forme", "Ink", "Press", "Reveal"];
  const ROMAN = ["I", "II", "III", "IV", "V"];
  let current = 1;
  let auto = null;

  function setStep(n) {
    current = ((n - 1 + 5) % 5) + 1;
    stage.dataset.stage = String(current);
    stepEls.forEach((el) => {
      const i = Number(el.dataset.step);
      el.classList.toggle("is-active", i === current);
    });
    if (readout) {
      readout.textContent = `Step ${ROMAN[current - 1]} of V — ${STEP_NAMES[current - 1]}`;
    }
  }

  // Click any step to jump there (and stop auto sequence)
  stepEls.forEach((el) => {
    const btn = el.querySelector("button[data-go]");
    if (!btn) return;
    btn.addEventListener("click", () => {
      stopAuto();
      setStep(Number(btn.dataset.go));
    });
  });

  function startAuto() {
    stopAuto();
    setStep(1);
    let i = 1;
    auto = setInterval(() => {
      i += 1;
      if (i > 5) {
        stopAuto();
        return;
      }
      setStep(i);
    }, 1100);
  }

  function stopAuto() {
    if (auto) {
      clearInterval(auto);
      auto = null;
    }
  }

  if (pullBtn) {
    pullBtn.addEventListener("click", startAuto);
  }

  // Initialise
  setStep(1);

  // Auto-run once on first scroll into view, for delight
  const io = "IntersectionObserver" in window
    ? new IntersectionObserver(
        (entries) => {
          entries.forEach((e) => {
            if (e.isIntersecting) {
              startAuto();
              io.disconnect();
            }
          });
        },
        { threshold: 0.4 }
      )
    : null;
  if (io) io.observe(stage);

  /* ------------ Subscribe form (front-end only) ------------ */
  const form = document.getElementById("subscribeForm");
  const note = document.getElementById("subscribeNote");
  if (form && note) {
    form.addEventListener("submit", (e) => {
      e.preventDefault();
      const email = (form.elements.namedItem("email") || {}).value || "";
      const ok = /^[^\s@]+@[^\s@]+\.[^\s@]+$/.test(email);
      if (!ok) {
        note.textContent = "✠ A valid email, please — the press won't pull without one.";
        note.classList.remove("is-success");
        return;
      }
      note.textContent = `✠ Thank you. Your impression will be pulled this Friday at dawn.`;
      note.classList.add("is-success");
      form.reset();
    });
  }

  /* ------------ Year ------------ */
  const yearEl = document.getElementById("year");
  if (yearEl) yearEl.textContent = new Date().getFullYear();

  /* ------------ Smooth-scroll for in-page anchors ------------ */
  document.querySelectorAll('a[href^="#"]').forEach((a) => {
    a.addEventListener("click", (e) => {
      const id = a.getAttribute("href");
      if (!id || id === "#") return;
      const target = document.querySelector(id);
      if (!target) return;
      e.preventDefault();
      target.scrollIntoView({ behavior: "smooth", block: "start" });
    });
  });
})();
