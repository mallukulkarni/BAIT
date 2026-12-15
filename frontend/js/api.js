/**
 * BAIT Cyber Safety Platform
 * API Client Module
 *
 * Provides a thin wrapper around fetch for all backend API calls.
 * Handles authentication headers, 401 redirects, and JSON parsing.
 * Backend base URL: http://127.0.0.1:8000 (fallback: port 8001)
 */

window.baitFrontendRoot = window.baitFrontendRoot || new URL('../', document.currentScript.src).pathname;

window.api = {
  // Prefer IPv4 loopback first, then fall back to localhost if needed.
  BASE_URL: 'http://127.0.0.1:8000',
  FALLBACK_URLS: [
    'http://127.0.0.1:8000',
    'http://localhost:8000',
    'http://127.0.0.1:8001',
    'http://localhost:8001',
  ],

  _fetchWithFallback: async function (path, fetchOptions) {
    const candidates = [this.BASE_URL].concat(
      this.FALLBACK_URLS.filter(u => u !== this.BASE_URL)
    );
    let lastTypeError = null;
    for (let i = 0; i < candidates.length; i++) {
      const base = candidates[i];
      try {
        const resp = await fetch(base + path, fetchOptions);
        this.BASE_URL = base;
        return resp;
      } catch (err) {
        if (err && err.name === 'TypeError') {
          lastTypeError = err;
          continue;
        }
        throw err;
      }
    }
    throw lastTypeError || new TypeError('Failed to fetch');
  },

  checkHealth: async function () {
    try {
      const resp = await this._fetchWithFallback('/api/v1/health', { method: 'GET' });
      return resp.ok;
    } catch (e) {
      return false;
    }
  },

  /**
   * Internal generic request helper.
   * @param {string} path    - API path (e.g. '/api/v1/auth/me')
   * @param {object} options - fetch options (method, body, headers, etc.)
   * @returns {Promise<any>}
   */
  _request: async function (path, options) {
    options = options || {};
    const token = localStorage.getItem('bait_token');
    const headers = Object.assign({ 'Content-Type': 'application/json' }, options.headers || {});
    if (token) headers['Authorization'] = 'Bearer ' + token;

    try {
      const resp = await this._fetchWithFallback(path, Object.assign({}, options, { headers: headers }));

      if (resp.status === 401) {
        // Token expired or invalid — clear session and redirect to login
        localStorage.removeItem('bait_token');
        localStorage.removeItem('bait_user');
        if (!window.location.pathname.includes('login')) {
          window.location.href = window.baitFrontendRoot + 'pages/login.html';
        }
        throw new Error('Unauthorized');
      }

      if (!resp.ok) {
        const err = await resp.json().catch(function () { return { detail: 'Server error' }; });
        const detail = Array.isArray(err.detail)
          ? err.detail.map(d => d.msg || d.detail || JSON.stringify(d)).join('; ')
          : (err.detail || 'HTTP ' + resp.status);
        throw new Error(detail);
      }

      // 204 No Content — nothing to parse
      if (resp.status === 204) return null;

      return await resp.json();
    } catch (err) {
      if (err.name === 'TypeError') {
        throw new Error(
          'Cannot reach the BAIT backend server on ports 8000 or 8001. Run run.bat and keep the backend window open.'
        );
      }
      throw err;
    }
  },

  /**
   * GET request.
   * @param {string} path
   * @returns {Promise<any>}
   */
  get: async function (path) {
    return this._request(path, { method: 'GET' });
  },

  /**
   * POST request with JSON body.
   * @param {string} path
   * @param {object} data
   * @returns {Promise<any>}
   */
  post: async function (path, data) {
    return this._request(path, { method: 'POST', body: JSON.stringify(data) });
  },

  /**
   * PUT request with JSON body.
   * @param {string} path
   * @param {object} data
   * @returns {Promise<any>}
   */
  put: async function (path, data) {
    return this._request(path, { method: 'PUT', body: JSON.stringify(data) });
  },

  /**
   * DELETE request.
   * @param {string} path
   * @returns {Promise<any>}
   */
  del: async function (path) {
    return this._request(path, { method: 'DELETE' });
  },

  /**
   * POST request with multipart/form-data body (for file uploads).
   * Does NOT set Content-Type so the browser can add the boundary automatically.
   * @param {string}   path     - API path
   * @param {FormData} formData - FormData instance
   * @returns {Promise<any>}
   */
  postForm: async function (path, formData) {
    const token = localStorage.getItem('bait_token');
    const headers = {};
    if (token) headers['Authorization'] = 'Bearer ' + token;

    try {
      const resp = await this._fetchWithFallback(path, {
        method: 'POST',
        headers: headers,
        body: formData,
      });

      if (!resp.ok) {
        const err = await resp.json().catch(function () { return { detail: 'Server error' }; });
        throw new Error(err.detail || 'HTTP ' + resp.status);
      }

      return await resp.json();
    } catch (err) {
      if (err.name === 'TypeError') {
        throw new Error('Cannot reach the BAIT backend server on ports 8000 or 8001. Run run.bat and keep the backend window open.');
      }
      throw err;
    }
  },

  /**
   * Authenticate with email + password using OAuth2 password flow.
   * Sends application/x-www-form-urlencoded as required by the /token endpoint.
   * @param {string} email
   * @param {string} password
   * @returns {Promise<{access_token: string, token_type: string}>}
   */
  loginWithForm: async function (email, password) {
    const formData = new URLSearchParams();
    formData.append('username', email);
    formData.append('password', password);

    const headers = { 'Content-Type': 'application/x-www-form-urlencoded' };

    let resp;
    try {
      resp = await this._fetchWithFallback('/api/v1/auth/login', {
        method: 'POST',
        headers: headers,
        body: formData,
      });
    } catch (err) {
      if (err.name === 'TypeError') {
        throw new Error('Cannot reach the BAIT API on ports 8000 or 8001. Run run.bat and keep the backend window open.');
      }
      throw err;
    }

    if (!resp.ok) {
      const err = await resp.json().catch(function () { return { detail: 'Login failed' }; });
      throw new Error(err.detail || 'Login failed');
    }

    return resp.json();
  },
};

// ---------------------------------------------------------------------------
// Global toast notification helper
// ---------------------------------------------------------------------------

/**
 * Display a transient toast notification.
 *
 * @param {string} message            - Text to display
 * @param {'success'|'error'} [type]  - Visual style; defaults to 'success'
 */
window.showToast = function (message, type) {
  type = type || 'success';

  // Ensure a container exists
  var container = document.querySelector('.toast-container');
  if (!container) {
    container = document.createElement('div');
    container.className = 'toast-container';
    // Basic positioning — override via CSS as needed
    container.style.cssText = [
      'position: fixed',
      'bottom: 1.5rem',
      'right: 1.5rem',
      'display: flex',
      'flex-direction: column',
      'gap: 0.5rem',
      'z-index: 9999',
      'pointer-events: none',
    ].join('; ');
    document.body.appendChild(container);
  }

  // Create the toast element
  var toast = document.createElement('div');
  toast.className = 'toast toast-' + type;
  toast.textContent = message;
  const styleMap = {
    error: 'background: #C82333; border: 1px solid #A71D2A;',
    info: 'background: #111111; border: 1px solid #FF6B00;',
    success: 'background: #218838; border: 1px solid #1B6E2D;',
  };
  toast.style.cssText = [
    'padding: 0.75rem 1.25rem',
    'border-radius: 0.5rem',
    'font-size: 0.875rem',
    'font-weight: 600',
    'color: #FFFFFF',
    'opacity: 0',
    'transform: translateY(0.5rem)',
    'transition: opacity 0.25s ease, transform 0.25s ease',
    'pointer-events: auto',
    'max-width: 22rem',
    'word-break: break-word',
    'box-shadow: 0 4px 12px rgba(17,17,17,0.22)',
    styleMap[type] || styleMap.success,
  ].join('; ');

  container.appendChild(toast);

  // Animate in on next paint
  requestAnimationFrame(function () {
    requestAnimationFrame(function () {
      toast.style.opacity = '1';
      toast.style.transform = 'translateY(0)';
    });
  });

  // Remove after 3.5 seconds
  var DURATION = 3500;
  setTimeout(function () {
    toast.style.opacity = '0';
    toast.style.transform = 'translateY(0.5rem)';
    setTimeout(function () {
      if (toast.parentNode) toast.parentNode.removeChild(toast);
      // Clean up empty container
      if (container && container.children.length === 0 && container.parentNode) {
        container.parentNode.removeChild(container);
      }
    }, 350); // wait for fade-out transition
  }, DURATION);
};

if (window.api) {
  window.api.showToast = window.showToast;
}
