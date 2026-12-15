/**
 * BAIT Cyber Safety Platform
 * Theme Management Module
 * Must be loaded in <head> to prevent flash of wrong theme.
 */

(function () {
  const STORAGE_KEY = 'bait_theme';

  const MOON_SVG = `<svg xmlns="http://www.w3.org/2000/svg" width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">
    <path d="M21 12.79A9 9 0 1 1 11.21 3 7 7 0 0 0 21 12.79z"/>
  </svg>`;

  const SUN_SVG = `<svg xmlns="http://www.w3.org/2000/svg" width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">
    <circle cx="12" cy="12" r="5"/>
    <line x1="12" y1="1" x2="12" y2="3"/>
    <line x1="12" y1="21" x2="12" y2="23"/>
    <line x1="4.22" y1="4.22" x2="5.64" y2="5.64"/>
    <line x1="18.36" y1="18.36" x2="19.78" y2="19.78"/>
    <line x1="1" y1="12" x2="3" y2="12"/>
    <line x1="21" y1="12" x2="23" y2="12"/>
    <line x1="4.22" y1="19.78" x2="5.64" y2="18.36"/>
    <line x1="18.36" y1="5.64" x2="19.78" y2="4.22"/>
  </svg>`;

  function _getSavedTheme() {
    return localStorage.getItem(STORAGE_KEY);
  }

  function _getSystemTheme() {
    return window.matchMedia && window.matchMedia('(prefers-color-scheme: dark)').matches
      ? 'dark'
      : 'light';
  }

  function _applyTheme(mode) {
    if (mode === 'dark') {
      document.documentElement.setAttribute('data-theme', 'dark');
    } else {
      document.documentElement.removeAttribute('data-theme');
    }
  }

  function _updateButtons(mode) {
    const buttons = document.querySelectorAll('.theme-toggle-btn');
    buttons.forEach(function (btn) {
      if (mode === 'dark') {
        // Currently dark → clicking will switch to light → show sun icon
        btn.innerHTML = SUN_SVG + '<span class="theme-btn-label">Light Mode</span>';
        btn.setAttribute('aria-label', 'Switch to light mode');
      } else {
        // Currently light → clicking will switch to dark → show moon icon
        btn.innerHTML = MOON_SVG + '<span class="theme-btn-label">Dark Mode</span>';
        btn.setAttribute('aria-label', 'Switch to dark mode');
      }
    });
  }

  // Apply theme immediately (before DOM is fully loaded) to prevent flash
  (function earlyApply() {
    const saved = _getSavedTheme();
    const mode = saved || _getSystemTheme();
    _applyTheme(mode);
  })();

  window.theme = {
    /**
     * Initialize theme: re-apply saved/system theme and wire up all toggle buttons.
     * Safe to call on DOMContentLoaded or earlier.
     */
    init: function () {
      const saved = _getSavedTheme();
      const mode = saved || _getSystemTheme();
      _applyTheme(mode);
      _updateButtons(mode);

      // Wire up toggle buttons (handles buttons added later via MutationObserver not needed;
      // call init() again if dynamic buttons are added)
      const buttons = document.querySelectorAll('.theme-toggle-btn');
      buttons.forEach(function (btn) {
        // Remove previous listener if re-initializing
        btn.removeEventListener('click', window.theme.toggle);
        btn.addEventListener('click', window.theme.toggle);
      });
    },

    /**
     * Toggle between light and dark themes.
     */
    toggle: function () {
      const current = window.theme.get();
      const next = current === 'dark' ? 'light' : 'dark';
      window.theme.set(next);
    },

    /**
     * Get the currently active theme string ('light' or 'dark').
     * @returns {string}
     */
    get: function () {
      return document.documentElement.getAttribute('data-theme') === 'dark' ? 'dark' : 'light';
    },

    /**
     * Set and persist a specific theme.
     * @param {'light'|'dark'} mode
     */
    set: function (mode) {
      if (mode !== 'light' && mode !== 'dark') {
        console.warn('[theme] Invalid mode:', mode, '— must be "light" or "dark"');
        return;
      }
      _applyTheme(mode);
      localStorage.setItem(STORAGE_KEY, mode);
      _updateButtons(mode);
    },
  };
})();
