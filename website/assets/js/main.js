/**
 * RiskGuard website – minimal main.js
 * Handles: preloader, sticky header state, mobile nav, scroll-to-top, AOS, PureCounter, GLightbox.
 */
(function () {
  "use strict";

  const body = document.body;

  /* Sticky header state */
  function toggleScrolled() {
    const header = document.querySelector("#header");
    if (!header) return;
    if (!header.classList.contains("scroll-up-sticky") && !header.classList.contains("sticky-top") && !header.classList.contains("fixed-top")) return;
    window.scrollY > 100 ? body.classList.add("scrolled") : body.classList.remove("scrolled");
  }
  document.addEventListener("scroll", toggleScrolled);
  window.addEventListener("load", toggleScrolled);

  /* Mobile nav */
  const mobileNavToggle = document.querySelector(".mobile-nav-toggle");
  function mobileNavToggleFn() {
    body.classList.toggle("mobile-nav-active");
    mobileNavToggle.classList.toggle("bi-list");
    mobileNavToggle.classList.toggle("bi-x");
  }
  if (mobileNavToggle) {
    mobileNavToggle.addEventListener("click", mobileNavToggleFn);
    document.querySelectorAll("#navmenu a").forEach((link) => {
      link.addEventListener("click", () => {
        if (body.classList.contains("mobile-nav-active")) mobileNavToggleFn();
      });
    });
  }

  /* Preloader */
  const preloader = document.querySelector("#preloader");
  if (preloader) window.addEventListener("load", () => preloader.remove());

  /* Scroll to top */
  const scrollTop = document.querySelector(".scroll-top");
  function toggleScrollTop() {
    if (scrollTop) window.scrollY > 100 ? scrollTop.classList.add("active") : scrollTop.classList.remove("active");
  }
  if (scrollTop) {
    scrollTop.addEventListener("click", (e) => {
      e.preventDefault();
      window.scrollTo({ top: 0, behavior: "smooth" });
    });
  }
  window.addEventListener("load", toggleScrollTop);
  document.addEventListener("scroll", toggleScrollTop);

  /* Animations & widgets */
  window.addEventListener("load", function () {
    if (window.AOS) AOS.init({ duration: 600, easing: "ease-in-out", once: true, mirror: false });
    if (window.GLightbox) GLightbox({ selector: ".glightbox" });
    if (window.PureCounter) new PureCounter();
  });
})();
