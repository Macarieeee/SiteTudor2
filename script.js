// Schimbă aici cele 3 imagini pentru fiecare pagină de serviciu.
// Cheia trebuie să corespundă atributului data-hero-slider din pagina HTML.
const HERO_SLIDES = {
  home: [
    "assets/optimized/bun-3-min-70a6a9e8-2560.webp",
    "assets/optimized/bun-4-min-3ef7464b-2560.webp",
    "assets/optimized/bun-min-e9b7cd20-2560.webp",
  ],
  "business-events": [
    "assets/optimized/corporateevents-slider1-e7f698b5-2560.webp",
    "assets/optimized/corporateevents-slider2-c27f59a1-2560.webp",
    "assets/optimized/corporateevents-slider3-5e3150dd-2077.webp",
  ],
  "marketing-pr": [
    "assets/optimized/marketing-pr-slider1-b618afd9-2560.webp",
    "assets/optimized/marketing-pr-slider2-d1b9048a-2048.webp",
    "assets/optimized/marketing-pr-slider3-9190329a-2560.webp",
  ],
  teambuilding: [
    "assets/optimized/teambuilding-slider1-6f95e071-2560.webp",
    "assets/optimized/teambuilding-slider2-4e8704c1-2560.webp",
    "assets/optimized/teambuilding-slider3-dd5a6d87-2560.webp",
  ],
  incentives: [
    "assets/optimized/incentives-slider1-fb0b7b84-2560.webp",
    "assets/optimized/ab0a9352-a9fda31a-2560.webp",
    "assets/optimized/total-napoca-rally-academy-0006-848b28ed-2560.webp",
  ],
  "ab-experiences": [
    "assets/optimized/abexperience-slider1-449546b8-2560.webp",
    "assets/optimized/abexperience-slider2-44b25043-2560.webp",
    "assets/optimized/abexperience-slider3-99dd3603-2560.webp",
  ],
  "business-travel": [
    "assets/optimized/businesstravelmanagement-slider1-26606f39-2560.webp",
    "assets/optimized/businesstravelmanagement-slider2-6e605338-2560.webp",
    "assets/optimized/businesstravelmanagement-slider3-3c736e6d-2560.webp",
  ],
  "business-travel-management": [
    "assets/optimized/businesstravelmanagement-slider1-26606f39-2560.webp",
    "assets/optimized/businesstravelmanagement-slider2-6e605338-2560.webp",
    "assets/optimized/businesstravelmanagement-slider3-3c736e6d-2560.webp",
  ],
  "leisure-travel": [
    "assets/optimized/bun-3-min-70a6a9e8-2560.webp",
    "assets/optimized/bun-4-min-3ef7464b-2560.webp",
    "assets/optimized/bun-min-e9b7cd20-2560.webp",
  ],
  "exclusive-leisure": [
    "assets/optimized/aleisure-slider-1-c3bf08ae-2560.webp",
    "assets/optimized/aleisure-slider-2-a394ef11-2560.webp",
    "assets/optimized/aleisure-slider-3-dc1a9531-2481.webp",
  ],
  service: [
    "assets/optimized/corporateevents-slider1-e7f698b5-2560.webp",
    "assets/optimized/corporateevents-slider2-c27f59a1-2560.webp",
    "assets/optimized/corporateevents-slider3-5e3150dd-2077.webp",
  ],
};

document.addEventListener("DOMContentLoaded", function () {
  function initHeroSlider(hero, images, intervalTime = 5000) {
    if (!hero || !Array.isArray(images) || images.length === 0) return;

    hero.classList.add("smooth-hero-slider");

    const layerA = document.createElement("div");
    const layerB = document.createElement("div");

    layerA.className = "hero-bg-layer active";
    layerB.className = "hero-bg-layer";

    hero.prepend(layerB);
    hero.prepend(layerA);

    let current = 0;
    let showingA = true;

    const sourceFor = (index) => window.AvantMedia
      ? window.AvantMedia.background(images[index], hero)
      : images[index];

    layerA.style.backgroundImage = `url("${sourceFor(0)}")`;
    layerB.style.backgroundImage = `url("${sourceFor(images[1] ? 1 : 0)}")`;

    function changeSlide() {
      const next = (current + 1) % images.length;
      const activeLayer = showingA ? layerA : layerB;
      const nextLayer = showingA ? layerB : layerA;

      nextLayer.style.backgroundImage = `url("${sourceFor(next)}")`;

      activeLayer.classList.remove("active");
      nextLayer.classList.add("active");

      current = next;
      showingA = !showingA;
    }

    if (images.length > 1) {
      setInterval(changeSlide, intervalTime);
    }

    // Re-evaluate only the source resolution; preserve slide timing and transitions.
    let resizeFrame = 0;
    window.addEventListener('resize', () => {
      cancelAnimationFrame(resizeFrame);
      resizeFrame = requestAnimationFrame(() => {
        const activeLayer = showingA ? layerA : layerB;
        activeLayer.style.backgroundImage = `url("${sourceFor(current)}")`;
      });
    }, { passive: true });
  }

  document.querySelectorAll("[data-hero-slider]").forEach(function (hero) {
    const sliderName = hero.dataset.heroSlider;
    const intervalTime = Number(hero.dataset.heroInterval) || 5000;
    initHeroSlider(hero, HERO_SLIDES[sliderName], intervalTime);
  });
});

  document.addEventListener("DOMContentLoaded", () => {
    const reveals = document.querySelectorAll(".corporate-success .reveal");

    const observer = new IntersectionObserver(
      (entries) => {
        entries.forEach((entry) => {
          if (entry.isIntersecting) {
            entry.target.classList.add("is-visible");
            observer.unobserve(entry.target);
          }
        });
      },
      {
        threshold: 0.2,
      }
    );

    reveals.forEach((el) => observer.observe(el));
  });


  document.addEventListener("DOMContentLoaded", function () {
    const dot = document.querySelector(".custom-cursor-dot");
    const outline = document.querySelector(".custom-cursor-outline");

    if (!dot || !outline) return;

    let mouseX = 0;
    let mouseY = 0;

    let outlineX = 0;
    let outlineY = 0;

    document.addEventListener("mousemove", function (e) {
      mouseX = e.clientX;
      mouseY = e.clientY;

      dot.style.transform = `translate(${mouseX}px, ${mouseY}px) translate(-50%, -50%)`;
    });

    function animateCursor() {
      outlineX += (mouseX - outlineX) * 0.12;
      outlineY += (mouseY - outlineY) * 0.12;

      outline.style.transform = `translate(${outlineX}px, ${outlineY}px) translate(-50%, -50%)`;

      requestAnimationFrame(animateCursor);
    }

    animateCursor();
  });
