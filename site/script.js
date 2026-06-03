const pressButton = document.getElementById("press-toggle");
const pressMachine = document.getElementById("press-machine");
const pressStatus = document.getElementById("press-status");
const dispatchForm = document.querySelector(".dispatch-form");
const steps = Array.from(document.querySelectorAll(".press-steps li"));
const initialStatus = "Ready for impression";

const states = [
  "Composing the forme",
  "Inking the surface",
  "Applying pressure",
  "Sheet released",
];

let stepIndex = 0;
let isAnimating = false;

function setActiveStep(index) {
  steps.forEach((step, current) => {
    step.classList.toggle("active", current === index);
  });
  pressStatus.textContent = states[index] ?? initialStatus;
}

function runPressCycle() {
  if (isAnimating || !pressMachine) {
    return;
  }

  isAnimating = true;
  stepIndex = (stepIndex + 1) % states.length;
  pressMachine.dataset.state = "pressed";
  setActiveStep(stepIndex);

  window.setTimeout(() => {
    pressMachine.dataset.state = "idle";
  }, 540);

  window.setTimeout(() => {
    isAnimating = false;
  }, 860);
}

if (pressButton) {
  pressButton.addEventListener("click", runPressCycle);
}

if (pressMachine) {
  pressMachine.addEventListener("mouseenter", () => {
    if (!isAnimating) {
      pressStatus.textContent = "Pull to print";
    }
  });

  pressMachine.addEventListener("mouseleave", () => {
    if (!isAnimating) {
      pressStatus.textContent = stepIndex === 0 ? initialStatus : states[stepIndex];
    }
  });
}

if (dispatchForm) {
  dispatchForm.addEventListener("submit", (event) => {
    event.preventDefault();
    pressStatus.textContent = "Dispatch locked for delivery";
  });
}

steps.forEach((_, index) => {
  steps[index].addEventListener("mouseenter", () => {
    if (!isAnimating) {
      pressStatus.textContent = states[index];
    }
  });
});

pressStatus.textContent = initialStatus;

window.setInterval(() => {
  if (!document.hidden) {
    runPressCycle();
  }
}, 5200);
