// Sample placeholder data — swap this out for real saved workouts later.
const SAMPLE_WORKOUTS = [
  {
    title: "Heavy Leg Day",
    category: "Legs",
    image: "images/placeholder-legs.png",
  },
  {
    title: "20-Min HIIT Cardio",
    category: "Cardio",
    image: "images/placeholder-cardio.png",
  },
  {
    title: "Push/Pull Arms",
    category: "Arms",
    image: "images/placeholder-arms.png",
  },
];

function renderCards(workouts) {
  const grid = document.getElementById("card-grid");
  grid.innerHTML = workouts
    .map(
      (w) => `
      <article class="workout-card">
        <img class="thumb" src="${w.image}" alt="${w.title}" loading="lazy">
        <div class="card-body">
          <p class="card-title">${w.title}</p>
          <span class="tag" data-tag="${w.category.toLowerCase()}">${w.category}</span>
        </div>
      </article>
    `
    )
    .join("");
}

function initTabs() {
  const navButtons = document.querySelectorAll(".nav-btn");
  const views = document.querySelectorAll(".view");

  navButtons.forEach((btn) => {
    btn.addEventListener("click", () => {
      const target = btn.dataset.view;

      navButtons.forEach((b) => b.classList.toggle("active", b === btn));
      views.forEach((v) => v.classList.toggle("active", v.id === `view-${target}`));
    });
  });
}

function showToast(message) {
  const toast = document.getElementById("toast");
  toast.textContent = message;
  toast.classList.add("visible");
  clearTimeout(showToast._timer);
  showToast._timer = setTimeout(() => toast.classList.remove("visible"), 2200);
}

function initAddForm() {
  const form = document.getElementById("add-form");
  form.addEventListener("submit", (e) => {
    e.preventDefault();
    // Saving isn't wired up yet — this is just the UI for now.
    showToast("Saved! (not hooked up to storage yet)");
    form.reset();
  });
}

function initServiceWorker() {
  if ("serviceWorker" in navigator) {
    window.addEventListener("load", () => {
      navigator.serviceWorker.register("service-worker.js").catch(() => {
        // Fails silently over plain HTTP on a non-localhost host — expected.
      });
    });
  }
}

renderCards(SAMPLE_WORKOUTS);
initTabs();
initAddForm();
initServiceWorker();
