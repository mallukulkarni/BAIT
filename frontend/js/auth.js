/**
 * BAIT Cyber Safety Platform
 * Auth State Module
 *
 * Manages authentication tokens, user session, and navbar visibility.
 * Relies on localStorage keys: 'bait_token', 'bait_user'
 */

window.baitFrontendRoot = window.baitFrontendRoot || new URL('../', document.currentScript.src).pathname;

window.auth = {
  isValidEmail: function (value) {
    return /^[^\s@]+@(?:[a-zA-Z0-9](?:[a-zA-Z0-9-]{0,61}[a-zA-Z0-9])?\.)+[a-zA-Z]{2,}$/.test(String(value || '').trim());
  },

  /**
   * Returns true if the user has a stored auth token.
   * @returns {boolean}
   */
  isLoggedIn: function () {
    return !!localStorage.getItem('bait_token');
  },

  /**
   * Returns the stored JWT token, or null.
   * @returns {string|null}
   */
  getToken: function () {
    return localStorage.getItem('bait_token');
  },

  /**
   * Returns the stored user object, or null.
   * @returns {object|null}
   */
  getUser: function () {
    try {
      return JSON.parse(localStorage.getItem('bait_user') || 'null');
    } catch {
      return null;
    }
  },

  /**
   * Persists the auth token and user object to localStorage.
   * @param {string} token  - JWT access token
   * @param {object} user   - User data object (must be JSON-serializable)
   */
  setSession: function (token, user) {
    localStorage.setItem('bait_token', token);
    localStorage.setItem('bait_user', JSON.stringify(user));
  },

  /**
   * Clears the session and redirects to the login page.
   */
  logout: function () {
    localStorage.removeItem('bait_token');
    localStorage.removeItem('bait_user');
    window.location.href = window.baitFrontendRoot + 'pages/login.html';
  },

  /**
   * Redirects to login if the user is not authenticated.
   * @returns {boolean} true if the user is authenticated, false if redirected.
   */
  requireAuth: function () {
    if (!this.isLoggedIn()) {
      window.location.href = window.baitFrontendRoot + 'pages/login.html';
      return false;
    }
    return true;
  },

  /**
   * Updates navbar element visibility based on authentication state.
   *
   * Elements with class .nav-show-auth  → visible when logged in
   * Elements with class .nav-hide-auth  → visible when logged out
   * Elements with class .nav-username   → filled with user's display_name
   */
  updateNavbar: function () {
    const loggedIn = this.isLoggedIn();
    const user = this.getUser();

    // Show elements intended for authenticated users
    document.querySelectorAll('.nav-show-auth').forEach(function (el) {
      el.classList.toggle('hidden', !loggedIn);
      el.style.removeProperty('display');
    });

    // Hide elements that should only appear when logged out
    document.querySelectorAll('.nav-hide-auth').forEach(function (el) {
      el.classList.toggle('hidden', loggedIn);
      el.style.removeProperty('display');
    });

    // Populate username placeholders
    document.querySelectorAll('.nav-username').forEach(function (el) {
      if (user && user.display_name) {
        el.textContent = user.display_name;
      }
    });
  },
};
