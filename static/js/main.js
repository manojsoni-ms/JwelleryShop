/**
 * main.js — Pooja Jewellers
 * Handles: dark mode, navbar scroll, mobile menu, scroll reveal.
 * No jQuery or heavy dependencies — pure vanilla JS.
 */

/* ── Dark Mode ─────────────────────────────────────────────────────── */
const HTML = document.getElementById('html-root') || document.documentElement;
const THEME_KEY = 'pj-theme';

function applyTheme(theme) {
  if (theme === 'dark') {
    HTML.classList.add('dark');
  } else {
    HTML.classList.remove('dark');
  }
  localStorage.setItem(THEME_KEY, theme);
}

function toggleTheme() {
  const current = HTML.classList.contains('dark') ? 'dark' : 'light';
  applyTheme(current === 'dark' ? 'light' : 'dark');
}

// Apply saved theme or system preference on load
(function initTheme() {
  const saved = localStorage.getItem(THEME_KEY);
  if (saved) {
    applyTheme(saved);
  } else if (window.matchMedia('(prefers-color-scheme: dark)').matches) {
    applyTheme('dark');
  }
})();

document.getElementById('theme-toggle')?.addEventListener('click', toggleTheme);


/* ── Navbar Scroll Effect ─────────────────────────────────────────── */
(function initNavbar() {
  const navbar = document.getElementById('navbar');
  if (!navbar) return;

  function onScroll() {
    if (window.scrollY > 20) {
      navbar.classList.add('scrolled');
    } else {
      navbar.classList.remove('scrolled');
    }
  }

  window.addEventListener('scroll', onScroll, { passive: true });
  onScroll(); // call once on init
})();


/* ── Mobile Menu ──────────────────────────────────────────────────── */
(function initMobileMenu() {
  const btn     = document.getElementById('mobile-menu-btn');
  const menu    = document.getElementById('mobile-menu');
  const openIco = document.getElementById('menu-open-icon');
  const closeIco = document.getElementById('menu-close-icon');
  if (!btn || !menu) return;

  btn.addEventListener('click', () => {
    const isOpen = !menu.classList.contains('hidden');
    menu.classList.toggle('hidden', isOpen);
    openIco?.classList.toggle('hidden', !isOpen);
    closeIco?.classList.toggle('hidden', isOpen);
  });

  // Close on outside click
  document.addEventListener('click', (e) => {
    if (!menu.classList.contains('hidden') && !btn.contains(e.target) && !menu.contains(e.target)) {
      menu.classList.add('hidden');
      openIco?.classList.remove('hidden');
      closeIco?.classList.add('hidden');
    }
  });
})();


/* ── Scroll Reveal ────────────────────────────────────────────────── */
(function initScrollReveal() {
  const els = document.querySelectorAll('.reveal-on-scroll');
  if (!els.length) return;

  const observer = new IntersectionObserver(
    (entries) => {
      entries.forEach((entry) => {
        if (entry.isIntersecting) {
          entry.target.classList.add('revealed');
          observer.unobserve(entry.target);
        }
      });
    },
    { threshold: 0.1, rootMargin: '0px 0px -40px 0px' }
  );

  els.forEach((el) => observer.observe(el));
})();


/* ── Lazy load images (native + polyfill hint) ────────────────────── */
(function initLazyImages() {
  // Native lazy loading is already set via loading="lazy" in HTML.
  // This adds a tiny fade-in effect when images load.
  document.querySelectorAll('img[loading="lazy"]').forEach((img) => {
    img.style.opacity = '0';
    img.style.transition = 'opacity 0.4s ease';
    if (img.complete) {
      img.style.opacity = '1';
    } else {
      img.addEventListener('load', () => { img.style.opacity = '1'; });
    }
  });
})();


/* ── Smooth scroll for anchor links ──────────────────────────────── */
document.querySelectorAll('a[href^="#"]').forEach((anchor) => {
  anchor.addEventListener('click', (e) => {
    const target = document.querySelector(anchor.getAttribute('href'));
    if (target) {
      e.preventDefault();
      target.scrollIntoView({ behavior: 'smooth', block: 'start' });
    }
  });
});


/* ── Auto-dismiss Django messages ─────────────────────────────────── */
// Already handled inline in base.html
