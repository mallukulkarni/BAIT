/**
 * BAIT Cyber Safety Platform
 * Navigation Helper Module
 *
 * Handles:
 *  - Mobile hamburger menu toggle
 *  - Closing mobile menu on overlay/backdrop click
 *  - Smooth scroll for in-page anchor links
 *  - Language selector initialization
 *  - Theme toggle initialization
 *  - Auth navbar state (auth.updateNavbar)
 *
 * Must be loaded after theme.js, i18n.js, auth.js, and api.js.
 * Runs on DOMContentLoaded.
 */

(function () {
  'use strict';

  function initBaitWatermark() {
    var scene = '<div class="bait-watermark-stage">' +
      '<div class="bait-watermark-card bait-watermark-step-1"><div class="bait-watermark-kicker">BAIT SAFETY CHECK <span>01 / 05</span></div><strong>Pause before you click.</strong><p>A second look helps you choose safely.</p></div>' +
      '<div class="bait-watermark-card bait-watermark-step-2"><div class="bait-watermark-kicker">MESSAGE REVIEW <span>02 / 05</span></div><strong>“Verify today or lose access.”</strong><p>Urgent messages can be a warning sign.</p></div>' +
      '<div class="bait-watermark-card bait-watermark-step-3"><div class="bait-watermark-kicker">LINK CHECK <span>03 / 05</span></div><strong>secure-bait.example / verify</strong><div class="bait-watermark-scan"><i></i></div><p>Check the real address before opening it.</p></div>' +
      '<div class="bait-watermark-card bait-watermark-step-4"><div class="bait-watermark-kicker">RISK RESULT <span>04 / 05</span></div><strong>Potential phishing</strong><p>Review warning signs before sharing details.</p></div>' +
      '<div class="bait-watermark-card bait-watermark-step-5"><div class="bait-watermark-kicker">SAFER NEXT STEP <span>05 / 05</span></div><strong>Use an official channel.</strong><p>Pause · Investigate · Think</p></div>' +
      '</div>';
    document.querySelectorAll('[data-bait-watermark]').forEach(function (placeholder) {
      placeholder.innerHTML = scene;
    });
  }

  // ---------------------------------------------------------------------------
  // Hamburger / Mobile Menu
  // ---------------------------------------------------------------------------
  function initMobileMenu() {
    var hamburger = document.querySelector('.hamburger-btn, .nav-hamburger, [data-hamburger]');
    var mobileMenu = document.querySelector('.mobile-menu, .nav-mobile, [data-mobile-menu]');
    var overlay = document.querySelector('.mobile-overlay, .nav-overlay, [data-nav-overlay]');

    if (!hamburger || !mobileMenu) return;

    function openMenu() {
      mobileMenu.classList.add('is-open');
      hamburger.setAttribute('aria-expanded', 'true');
      hamburger.classList.add('is-active');
      if (overlay) overlay.classList.add('is-visible');
      document.body.classList.add('menu-open');
    }

    function closeMenu() {
      mobileMenu.classList.remove('is-open');
      hamburger.setAttribute('aria-expanded', 'false');
      hamburger.classList.remove('is-active');
      if (overlay) overlay.classList.remove('is-visible');
      document.body.classList.remove('menu-open');
    }

    hamburger.addEventListener('click', function () {
      var isOpen = mobileMenu.classList.contains('is-open');
      if (isOpen) {
        closeMenu();
      } else {
        openMenu();
      }
    });

    // Close on overlay click
    if (overlay) {
      overlay.addEventListener('click', closeMenu);
    }

    mobileMenu.querySelectorAll('[data-menu-close]').forEach(function (button) {
      button.addEventListener('click', closeMenu);
    });

    // Close when a nav link inside the mobile menu is clicked
    mobileMenu.querySelectorAll('a').forEach(function (link) {
      link.addEventListener('click', closeMenu);
    });

    // Close on Escape key
    document.addEventListener('keydown', function (e) {
      if (e.key === 'Escape' && mobileMenu.classList.contains('is-open')) {
        closeMenu();
      }
    });
  }

  // Legacy authenticated pages use a sidebar drawer on small screens.
  function initDashboardSidebarMenu() {
    var sidebar = document.querySelector('.dashboard-layout .sidebar');
    var toggle = document.querySelector('.navbar .hamburger');
    if (!sidebar || !toggle) return;

    function setOpen(open) {
      sidebar.classList.toggle('mobile-open', open);
      document.body.classList.toggle('sidebar-open', open);
      toggle.setAttribute('aria-expanded', String(open));
      toggle.setAttribute('aria-label', open ? 'Close navigation menu' : 'Open navigation menu');
    }

    toggle.addEventListener('click', function () {
      setOpen(!sidebar.classList.contains('mobile-open'));
    });
    document.addEventListener('click', function (event) {
      if (sidebar.classList.contains('mobile-open') && !sidebar.contains(event.target) && !toggle.contains(event.target)) {
        setOpen(false);
      }
    });
    document.addEventListener('keydown', function (event) {
      if (event.key === 'Escape') setOpen(false);
    });
    sidebar.querySelectorAll('a').forEach(function (link) {
      link.addEventListener('click', function () { setOpen(false); });
    });
  }

  // ---------------------------------------------------------------------------
  // Smooth Scroll for Anchor Links
  // ---------------------------------------------------------------------------
  function initSmoothScroll() {
    document.querySelectorAll('a[href^="#"]').forEach(function (anchor) {
      anchor.addEventListener('click', function (e) {
        var href = anchor.getAttribute('href');
        // Ignore bare "#" links and links handled by JS router
        if (!href || href === '#') return;

        var target = document.querySelector(href);
        if (!target) return;

        e.preventDefault();
        target.scrollIntoView({ behavior: 'smooth', block: 'start' });

        // Update URL hash without jump
        if (history.pushState) {
          history.pushState(null, '', href);
        }
      });
    });
  }

  // ---------------------------------------------------------------------------
  // Language Selector
  // ---------------------------------------------------------------------------
  function initLanguageSelector() {
    // Support <select> dropdowns and button groups
    var selects = document.querySelectorAll(
      'select.lang-select, select[data-lang-select], #lang-select, #language-select'
    );

    selects.forEach(function (select) {
      // Set the current value to match saved language
      if (window.i18n) {
        select.value = window.i18n.getLanguage();
      }

      select.addEventListener('change', function () {
        if (window.i18n) {
          window.i18n.setLanguage(select.value);
          // Re-init theme buttons so their labels are re-rendered in new language
          if (window.theme) window.theme.init();
        }
      });
    });

    // Support button-group style language switchers (e.g. <button data-lang="kn">)
    document.querySelectorAll('[data-lang]').forEach(function (btn) {
      btn.addEventListener('click', function () {
        var lang = btn.getAttribute('data-lang');
        if (window.i18n && lang) {
          window.i18n.setLanguage(lang);
          if (window.theme) window.theme.init();
          // Update active state on sibling buttons
          var parent = btn.closest('.lang-switcher, [data-lang-group]');
          if (parent) {
            parent.querySelectorAll('[data-lang]').forEach(function (b) {
              b.classList.toggle('is-active', b === btn);
              b.setAttribute('aria-pressed', b === btn ? 'true' : 'false');
            });
          }
        }
      });

      // Set initial active state
      if (window.i18n && btn.getAttribute('data-lang') === window.i18n.getLanguage()) {
        btn.classList.add('is-active');
        btn.setAttribute('aria-pressed', 'true');
      }
    });
  }

  // ---------------------------------------------------------------------------
  // Active Nav Link Highlighting
  // ---------------------------------------------------------------------------
  function initActiveNavLinks() {
    var currentPath = window.location.pathname;

    document.querySelectorAll('.nav-link, nav a').forEach(function (link) {
      var href = link.getAttribute('href');
      if (!href) return;

      // Exact match or the current path ends with the href file name
      if (
        currentPath === href ||
        (href !== '/' && currentPath.endsWith(href))
      ) {
        link.classList.add('active');
        link.setAttribute('aria-current', 'page');
      }
    });
  }

  // ---------------------------------------------------------------------------
  // Logout Button Wiring
  // ---------------------------------------------------------------------------
  function initLogoutButtons() {
    document.querySelectorAll('.logout-btn, [data-logout]').forEach(function (btn) {
      btn.addEventListener('click', function (e) {
        e.preventDefault();
        if (window.auth) window.auth.logout();
      });
    });
  }

  // ---------------------------------------------------------------------------
  // Entry Point
  // ---------------------------------------------------------------------------
  document.addEventListener('DOMContentLoaded', function () {
    initBaitWatermark();
    // 1. Update navbar auth visibility first
    if (window.auth) {
      window.auth.updateNavbar();
    }

    // 2. Apply i18n translations
    if (window.i18n) {
      window.i18n.init();
    }

    // 3. Initialize theme toggle buttons (icons + event listeners)
    if (window.theme) {
      window.theme.init();
    }

    // 4. Wire up mobile hamburger menu
    initMobileMenu();
    initDashboardSidebarMenu();

    // 5. Smooth scroll
    initSmoothScroll();

    // 6. Language selectors
    initLanguageSelector();

    // 7. Active nav link highlighting
    initActiveNavLinks();

    // 8. Logout buttons
    initLogoutButtons();
  });
})();
