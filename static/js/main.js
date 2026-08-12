/**
 * main.js – AI Job Hunter core scripts
 * Handles: nav toggle, flash auto-dismiss, loading states, helpers.
 */

'use strict';

/* ── Mobile Navigation Toggle ─────────────────────────────────────────────── */
(function initNav() {
  const toggle = document.getElementById('navToggle');
  const links  = document.getElementById('navLinks');
  if (!toggle || !links) return;

  toggle.addEventListener('click', () => {
    const isOpen = links.classList.toggle('open');
    toggle.setAttribute('aria-expanded', String(isOpen));
  });

  // Close menu when a link is clicked
  links.querySelectorAll('.nav-link').forEach(link => {
    link.addEventListener('click', () => {
      links.classList.remove('open');
      toggle.setAttribute('aria-expanded', 'false');
    });
  });

  // Close menu on outside click
  document.addEventListener('click', (e) => {
    if (!toggle.contains(e.target) && !links.contains(e.target)) {
      links.classList.remove('open');
      toggle.setAttribute('aria-expanded', 'false');
    }
  });
})();

/* ── Flash Auto-dismiss ────────────────────────────────────────────────────── */
(function initFlash() {
  const flashes = document.querySelectorAll('.flash');
  flashes.forEach((flash, i) => {
    setTimeout(() => {
      flash.style.transition = 'opacity 0.4s ease, transform 0.4s ease';
      flash.style.opacity = '0';
      flash.style.transform = 'translateX(20px)';
      setTimeout(() => flash.remove(), 400);
    }, 5000 + i * 300);
  });
})();

/* ── Scroll: Navbar shadow ─────────────────────────────────────────────────── */
(function initNavbarShadow() {
  const navbar = document.getElementById('navbar');
  if (!navbar) return;

  window.addEventListener('scroll', () => {
    if (window.scrollY > 8) {
      navbar.style.boxShadow = '0 4px 20px rgba(0,0,0,0.4)';
    } else {
      navbar.style.boxShadow = 'none';
    }
  }, { passive: true });
})();

/* ── Loading overlay helpers ──────────────────────────────────────────────── */
window.showLoading = function(msg = 'Loading…') {
  let overlay = document.getElementById('loadingOverlay');
  if (!overlay) {
    overlay = document.createElement('div');
    overlay.id = 'loadingOverlay';
    overlay.className = 'loading-overlay';
    overlay.innerHTML = `
      <div class="spinner" aria-hidden="true"></div>
      <p class="loading-text" id="loadingText">${msg}</p>
    `;
    document.body.appendChild(overlay);
  } else {
    document.getElementById('loadingText').textContent = msg;
    overlay.hidden = false;
  }
};

window.hideLoading = function() {
  const overlay = document.getElementById('loadingOverlay');
  if (overlay) overlay.hidden = true;
};

/* ── Score badge utility ────────────────────────────────────────────────────── */
window.scoreBadgeClass = function(score) {
  if (score >= 75) return 'score-badge--excellent';
  if (score >= 50) return 'score-badge--medium';
  return 'score-badge--low';
};

window.scoreLabel = function(score) {
  if (score >= 75) return '⭐ Excellent';
  if (score >= 50) return '👍 Good';
  return '⚠️ Low';
};
