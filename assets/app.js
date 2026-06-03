const pressMachine = document.querySelector("[data-press-machine]");
const pressTriggers = document.querySelectorAll("[data-press-trigger]");
const printedSheet = document.querySelector("[data-printed-sheet]");

const impressions = [
  {
    label: "Fresh proof",
    title: "Signal over noise",
    detail: "Wallets. Liquidity. Momentum.",
  },
  {
    label: "Second pull",
    title: "Whales leave type",
    detail: "Concentrated moves become readable.",
  },
  {
    label: "Third sheet",
    title: "Cycles take form",
    detail: "Launch. Expansion. Exhaustion.",
  },
];

let impressionIndex = 0;
let resetTimer;

function setImpression() {
  if (!printedSheet) {
    return;
  }

  impressionIndex = (impressionIndex + 1) % impressions.length;
  const impression = impressions[impressionIndex];

  printedSheet.innerHTML = `
    <p>${impression.label}</p>
    <h2>${impression.title}</h2>
    <span>${impression.detail}</span>
  `;
}

function pullPress() {
  if (!pressMachine) {
    return;
  }

  window.clearTimeout(resetTimer);
  setImpression();
  pressMachine.classList.add("is-pressed");

  resetTimer = window.setTimeout(() => {
    pressMachine.classList.remove("is-pressed");
  }, 850);
}

pressTriggers.forEach((trigger) => {
  trigger.addEventListener("click", pullPress);
});
