/* ============================================================================
   europeanunion.pk — main.js
   Newsroom Wire | Site 15 / 16
   - Mobile nav toggle
   - Dropdown keyboard accessibility
   - FAQ accordion (click + keyboard)
   - Dateline auto-fill (current date)
   - Smooth in-page anchor scrolling
   No <form>, no external requests.
   ============================================================================ */

(function () {
  'use strict';

  // --------------------------------------------------------------------
  // Mobile nav toggle
  // --------------------------------------------------------------------
  function initNavToggle() {
    var toggle = document.querySelector('.nav-toggle');
    var list = document.querySelector('.nav-list');
    if (!toggle || !list) return;
    toggle.addEventListener('click', function () {
      var open = list.classList.toggle('is-open');
      toggle.setAttribute('aria-expanded', open ? 'true' : 'false');
      toggle.textContent = open ? 'Close' : 'Menu';
    });
  }

  // --------------------------------------------------------------------
  // Dropdown keyboard support — focus opens, Escape closes
  // --------------------------------------------------------------------
  function initDropdowns() {
    var items = document.querySelectorAll('.nav-item');
    items.forEach(function (item) {
      var trigger = item.querySelector('.nav-link');
      var dropdown = item.querySelector('.nav-dropdown');
      if (!trigger || !dropdown) return;

      trigger.setAttribute('aria-haspopup', 'true');
      trigger.setAttribute('aria-expanded', 'false');

      item.addEventListener('keydown', function (e) {
        if (e.key === 'Escape') {
          trigger.setAttribute('aria-expanded', 'false');
          trigger.focus();
        }
      });
      item.addEventListener('focusin', function () {
        trigger.setAttribute('aria-expanded', 'true');
      });
      item.addEventListener('focusout', function (e) {
        if (!item.contains(e.relatedTarget)) {
          trigger.setAttribute('aria-expanded', 'false');
        }
      });
    });
  }

  // --------------------------------------------------------------------
  // FAQ accordion — click or Enter/Space toggle
  // --------------------------------------------------------------------
  function initFaq() {
    var questions = document.querySelectorAll('.faq-q');
    questions.forEach(function (q) {
      if (!q.hasAttribute('aria-expanded')) {
        q.setAttribute('aria-expanded', 'false');
      }
      q.setAttribute('type', 'button');
      q.addEventListener('click', function () {
        var expanded = q.getAttribute('aria-expanded') === 'true';
        q.setAttribute('aria-expanded', expanded ? 'false' : 'true');
      });
      q.addEventListener('keydown', function (e) {
        if (e.key === 'Enter' || e.key === ' ') {
          e.preventDefault();
          q.click();
        }
      });
    });
  }

  // --------------------------------------------------------------------
  // Dateline current-date — newspaper style "WEDNESDAY, JUNE 3 2026"
  // --------------------------------------------------------------------
  function initDateline() {
    var el = document.querySelector('[data-dateline]');
    if (!el) return;
    var d = new Date();
    var days = ['Sunday','Monday','Tuesday','Wednesday','Thursday','Friday','Saturday'];
    var months = ['January','February','March','April','May','June',
                  'July','August','September','October','November','December'];
    var s = days[d.getDay()] + ', ' + months[d.getMonth()] + ' ' + d.getDate() + ' ' + d.getFullYear();
    el.textContent = s.toUpperCase();
  }

  // --------------------------------------------------------------------
  // Smooth scroll for in-page anchors (#id)
  // --------------------------------------------------------------------
  function initSmoothScroll() {
    document.addEventListener('click', function (e) {
      var a = e.target.closest('a[href^="#"]');
      if (!a) return;
      var href = a.getAttribute('href');
      if (href === '#' || href.length < 2) return;
      var target = document.getElementById(href.slice(1));
      if (!target) return;
      e.preventDefault();
      target.scrollIntoView({ behavior: 'smooth', block: 'start' });
      // Move focus for accessibility
      target.setAttribute('tabindex', '-1');
      target.focus({ preventScroll: true });
    });
  }

  // --------------------------------------------------------------------
  // External link rel hygiene — every off-site link gets rel="noopener"
  // (Backlinks intentionally do NOT get rel="nofollow" or "sponsored" per spec.)
  // --------------------------------------------------------------------
  function initExternalLinks() {
    var host = window.location.host.replace(/^www\./, '');
    var links = document.querySelectorAll('a[href^="http"]');
    links.forEach(function (a) {
      var href = a.getAttribute('href') || '';
      var external = !href.includes('://' + host) && !href.includes('://www.' + host);
      if (external) {
        a.setAttribute('rel', 'noopener');
        // Only add target=_blank if not explicitly set
        if (!a.hasAttribute('target')) a.setAttribute('target', '_blank');
      }
    });
  }

  // --------------------------------------------------------------------
  // Init
  // --------------------------------------------------------------------
  function ready(fn) {
    if (document.readyState !== 'loading') fn();
    else document.addEventListener('DOMContentLoaded', fn);
  }

  ready(function () {
    initNavToggle();
    initDropdowns();
    initFaq();
    initDateline();
    initSmoothScroll();
    initExternalLinks();
  });
})();
