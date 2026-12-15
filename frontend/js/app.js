(function () {
  'use strict';

  const $ = (sel, root) => (root || document).querySelector(sel);
  const esc = (value) => String(value == null ? '' : value).replace(/[&<>"']/g, (c) => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;', "'": '&#39;' }[c]));
  const frontendRoot = window.baitFrontendRoot || new URL('../', document.currentScript.src).pathname;
  const pageUrl = (path) => frontendRoot + path.replace(/^\//, '');
  const validEmailAddress = (value) => /^[^\s@]+@(?:[a-zA-Z0-9](?:[a-zA-Z0-9-]{0,61}[a-zA-Z0-9])?\.)+[a-zA-Z]{2,}$/.test(value);
  const titleCase = (value) => String(value || '').replace(/_/g, ' ').replace(/\b\w/g, (c) => c.toUpperCase());
  const getPage = () => document.body.dataset.page || (location.pathname.split('/').pop().replace('.html', '') || 'home');
  const page = getPage();
  const headingTranslationKeys = {
    'Your journey so far': 'progress.eyebrow',
    'Progress & activity': 'progress.heading',
    'Review your recent practice and completed learning.': 'progress.description',
    'Make BAIT work for you': 'settings.eyebrow',
    Settings: 'settings.title',
    'Update your profile and learning preferences.': 'settings.description',
    'About BAIT': 'about.eyebrow',
    'Before you Act, Investigate & Think.': 'about.heading',
    'BAIT is a learning platform that helps people build practical awareness of digital fraud and safer online habits.': 'about.description',
  };
  const links = [
    ['home', 'Home', 'nav.home', pageUrl('index.html')], ['analyzer', 'Scam Analyzer', 'nav.analyzer', pageUrl('pages/analyzer.html')],
    ['simulator', 'Scam Simulator', 'nav.simulator', pageUrl('pages/simulator.html')], ['learn', 'Learn Cyber Safety', 'nav.learn', pageUrl('pages/learn.html')],
    ['about', 'About', 'nav.about', pageUrl('pages/about.html')]
  ];
  const user = () => window.auth && window.auth.getUser();
  const signedIn = () => window.auth && window.auth.isLoggedIn();
  const requireLogin = () => { if (!signedIn()) { location.href = pageUrl('pages/login.html') + '?next=' + encodeURIComponent(location.pathname); return false; } return true; };

  function header() {
    const current = page;
    const hasSidebar = signedIn() && ['progress', 'settings'].includes(current);
    return `<header class="site-header${hasSidebar ? ' has-sidebar' : ''}"><div class="nav-wrap">
      <a class="brand" href="${pageUrl('index.html')}" aria-label="BAIT home"><span class="brand-mark">B</span> BAIT</a>
      <nav class="nav-links" id="site-nav" aria-label="Main navigation">${hasSidebar ? '' : links.map(([id, label, key, href]) => `<a class="${current === id ? 'active' : ''}" data-i18n="${key}" href="${href}">${label}</a>`).join('')}
        ${signedIn() ? `<a data-i18n="nav.dashboard" href="${pageUrl('pages/dashboard.html')}">Dashboard</a><a data-i18n="skills.title" href="${pageUrl('pages/skills.html')}">My Skills</a><a data-i18n="progress.title" href="${pageUrl('pages/progress.html')}">My progress</a><a data-i18n="settings.title" href="${pageUrl('pages/settings.html')}">Settings</a>` : ''}
        ${signedIn() ? `<button class="mobile-signout" data-i18n="nav.logout" data-logout type="button">Sign out</button>` : `<a class="mobile-auth-link" data-i18n="auth.login" href="${pageUrl('pages/login.html')}">Sign in</a><a class="mobile-auth-link" data-i18n="nav.getStarted" href="${pageUrl('pages/register.html')}">Get started</a>`}
      </nav>
      <div class="nav-tools"><select class="lang-select" id="site-language-select" aria-label="Language"><option value="en">EN</option><option value="kn">ಕನ್ನಡ</option><option value="hi">हिंदी</option></select><button class="icon-btn theme-toggle-btn" type="button" aria-label="Toggle color theme"></button>
      ${signedIn() ? `<a class="btn btn-small" href="${pageUrl('pages/dashboard.html')}">${esc(user()?.display_name || 'My account')}</a>${hasSidebar ? '' : `<button class="btn btn-small btn-soft" data-i18n="nav.logout" data-logout type="button">Sign out</button>`}` : `<a class="nav-action" data-i18n="auth.login" href="${pageUrl('pages/login.html')}">Sign in</a><a class="btn btn-primary btn-small" data-i18n="nav.getStarted" href="${pageUrl('pages/register.html')}">Get started</a>`}
      <button class="icon-btn menu-toggle" id="menu-toggle" aria-label="Open menu" aria-expanded="false">☰</button></div>
    </div></header>`;
  }

  function appSidebar() {
    const items = [
      ['dashboard', 'nav.dashboard', 'Dashboard', 'dashboard.html'],
      ['analyzer', 'nav.analyzer', 'Scam Analyzer', 'analyzer.html'],
      ['simulator', 'nav.simulator', 'Scam Simulator', 'simulator.html'],
      ['skills', 'skills.title', 'My Skills', 'skills.html'],
      ['learn', 'nav.learn', 'Learn Cyber Safety', 'learn.html'],
      ['progress', 'progress.title', 'My Progress', 'progress.html'],
      ['settings', 'settings.title', 'Settings', 'settings.html'],
    ];
    return `<aside class="sidebar app-sidebar" aria-label="Account navigation"><nav>${items.map(([id, key, label, path]) => `<a class="sidebar-item${page === id ? ' active' : ''}" ${page === id ? 'aria-current="page"' : ''} data-i18n="${key}" href="${pageUrl('pages/' + path)}">${label}</a>`).join('')}</nav><button class="sidebar-item app-sidebar-logout" data-logout data-i18n="nav.logout" type="button">Logout</button></aside>`;
  }

  function footer() {
    return `<footer class="footer"><div class="footer-inner"><span>© ${new Date().getFullYear()} BAIT · Before you Act, Investigate & Think.</span><span>Educational guidance to help you pause, check, and choose safely.</span></div></footer>`;
  }

  function shell(content) {
    const hasSidebar = signedIn() && ['progress', 'settings'].includes(page);
    const renderedContent = hasSidebar ? content.replace('<main class="main"', '<main class="app-content"') : content;
    $('#app').innerHTML = `${header()}${hasSidebar ? `<div class="dashboard-layout">${appSidebar()}${renderedContent}</div>` : renderedContent}${footer()}`;
    if (window.i18n) {
      window.i18n.setLanguage(window.i18n.getLanguage());
      const language = $('#site-language-select');
      if (language) {
        language.value = window.i18n.getLanguage();
        language.addEventListener('change', () => window.i18n.setLanguage(language.value));
      }
    }
    if (window.theme) window.theme.init();
    const menu = $('#menu-toggle');
    if (menu) menu.addEventListener('click', () => {
      const sidebar = $('.app-sidebar');
      if (sidebar) {
        const opened = sidebar.classList.toggle('mobile-open');
        document.body.classList.toggle('sidebar-open', opened);
        menu.setAttribute('aria-expanded', String(opened)); menu.textContent = opened ? '×' : '☰';
      } else {
        const nav = $('#site-nav'); const opened = nav.classList.toggle('open');
        menu.setAttribute('aria-expanded', String(opened)); menu.textContent = opened ? '×' : '☰';
      }
    });
    if ($('.app-sidebar')) {
      document.addEventListener('click', (event) => {
        const sidebar = $('.app-sidebar');
        if (sidebar?.classList.contains('mobile-open') && !sidebar.contains(event.target) && !menu?.contains(event.target)) {
          sidebar.classList.remove('mobile-open'); document.body.classList.remove('sidebar-open'); menu?.setAttribute('aria-expanded', 'false');
        }
      });
      document.addEventListener('keydown', (event) => {
        if (event.key === 'Escape') { $('.app-sidebar')?.classList.remove('mobile-open'); document.body.classList.remove('sidebar-open'); menu?.setAttribute('aria-expanded', 'false'); }
      });
    }
    document.querySelectorAll('[data-logout]').forEach((button) => button.addEventListener('click', () => window.auth.logout()));
  }

  const watermarkWalkthrough = () => `<section class="walkthrough-banner" aria-label="15-second BAIT safety walkthrough"><div class="walkthrough-heading"><strong>See how BAIT helps you stay safer</strong><span><i></i> 15-second walkthrough</span></div><div class="watermark-walkthrough" aria-hidden="true">
    <div class="watermark-ui watermark-step watermark-step-1"><div class="watermark-ui-top"><span class="watermark-logo">B</span><span>BAIT SAFETY CHECK</span><i>LIVE</i></div><div class="watermark-ui-title">Pause before you click.</div><div class="watermark-ui-line"></div><div class="watermark-ui-line short"></div><div class="watermark-ui-caption">A safer choice starts with a second look.</div></div>
    <div class="watermark-ui watermark-step watermark-step-2"><div class="watermark-ui-top"><span>MESSAGE CHECK</span><i class="watermark-alert">REVIEW</i></div><div class="watermark-message">Your account will close today. Verify now →</div><div class="watermark-ui-caption">Urgent language can be a warning sign.</div></div>
    <div class="watermark-ui watermark-step watermark-step-3"><div class="watermark-ui-top"><span>LINK INSPECTION</span><i>SCANNING</i></div><div class="watermark-link">secure-bait.example / verify</div><div class="watermark-scan"><span></span></div><div class="watermark-ui-caption">Check the address before you open it.</div></div>
    <div class="watermark-ui watermark-step watermark-step-4"><div class="watermark-ui-top"><span>SAFETY RESULT</span><i class="watermark-alert">SUSPICIOUS</i></div><div class="watermark-result">⚠ <span>Unexpected link detected</span></div><div class="watermark-ui-caption">Never share passwords or payment codes.</div></div>
    <div class="watermark-ui watermark-step watermark-step-5"><div class="watermark-ui-top"><span>YOUR NEXT STEP</span><i class="watermark-safe">SAFER</i></div><div class="watermark-result">✓ <span>Verify through an official channel</span></div><div class="watermark-ui-caption">Pause · Investigate · Think</div></div>
  </div></section>`;

  const home = () => `<main class="main home-page">
    ${watermarkWalkthrough()}
    <section class="hero"><div><span class="eyebrow"><i class="eyebrow-dot"></i> Cyber safety, made practical</span>
      <h1>Think before you click.<br><em>Stay a step ahead.</em></h1>
      <p class="hero-copy">Learn to spot suspicious messages, practice real-world decisions, and build safer habits online. Clear guidance, at your pace.</p>
      <div class="hero-actions"><a class="btn btn-primary" href="${pageUrl('pages/analyzer.html')}">Check a suspicious message <span>↗</span></a><a class="btn btn-soft" href="${pageUrl('pages/simulator.html')}">Try a scenario</a></div>
      <div class="trust-row"><div class="avatar-stack"><span>✓</span><span>✓</span><span>✓</span></div><span>Practical lessons for everyday digital life</span></div>
    </div><div class="hero-visual" aria-label="Illustration of a protected digital identity"><div class="orb"></div><div class="shield-card"><div class="shield-top"><span>BAIT SAFETY CHECK</span><span>● LIVE</span></div><div class="shield-symbol">✓</div><h3>Pause. Check. Protect.</h3><p>Your next click deserves a second look.</p><div class="scan-line"><span></span></div></div><div class="float-note">✦ Safer choices, one step at a time<small>Build your digital confidence</small></div></div></section>
    <section class="section"><div class="section-head"><div><span class="eyebrow">Your safety toolkit</span><h2>Small checks make a big difference.</h2></div><p>Get a second look at suspicious content, learn the warning signs, and practice what to do next.</p></div>
      <div class="card-grid"><article class="feature-card"><div class="feature-icon">⌕</div><h3>Analyze suspicious content</h3><p>Review message patterns and URL clues with a private, rule-based check.</p><div class="card-footer"><a href="${pageUrl('pages/analyzer.html')}">Open analyzer →</a></div></article>
      <article class="feature-card"><div class="feature-icon">◈</div><h3>Practice your response</h3><p>Work through realistic fictional situations and learn why each choice matters.</p><div class="card-footer"><a href="${pageUrl('pages/simulator.html')}">Try a simulation →</a></div></article>
      <article class="feature-card"><div class="feature-icon">✳</div><h3>Learn at your pace</h3><p>Explore short lessons on phishing, payment safety, links, and privacy.</p><div class="card-footer"><a href="${pageUrl('pages/learn.html')}">Browse lessons →</a></div></article></div>
    </section><section class="cta-band"><div><h2>Confidence online starts with one good habit.</h2><p>Create a free account to save lesson progress and track your practice.</p></div><a class="btn btn-primary" href="${pageUrl(signedIn() ? 'pages/dashboard.html' : 'pages/register.html')}">${signedIn() ? 'Go to dashboard' : 'Get started'}</a></section>
  </main>`;

  const loading = '<main class="main"><div class="loading">Loading…</div></main>';
  const heading = (eyebrow, h1, sub) => {
    const renderText = (text) => {
      const key = headingTranslationKeys[text];
      return key && window.i18n ? window.i18n.t(key) : text;
    };
    return `<div class="page-heading"><span class="eyebrow"${headingTranslationKeys[eyebrow] ? ` data-i18n="${headingTranslationKeys[eyebrow]}"` : ''}>${renderText(eyebrow)}</span><h1${headingTranslationKeys[h1] ? ` data-i18n="${headingTranslationKeys[h1]}"` : ''}>${renderText(h1)}</h1><p${headingTranslationKeys[sub] ? ` data-i18n="${headingTranslationKeys[sub]}"` : ''}>${renderText(sub)}</p></div>`;
  };
  const errorBox = (err) => `<div class="notice" role="alert">${esc(err.message || 'Something went wrong. Please try again.')}</div>`;
  const emptyTranslationKeys = {
    'Your scenario attempts will appear here.': 'progress.simEmpty',
    'Your lesson activity will appear here.': 'progress.lessonEmpty',
  };
  const empty = (text) => `<div class="empty"${emptyTranslationKeys[text] ? ` data-i18n="${emptyTranslationKeys[text]}"` : ''}>${esc(text)}</div>`;

  function authPage(kind) {
    const registering = kind === 'register';
    shell(`<main class="auth-layout">${watermarkWalkthrough()}<section class="auth-intro"><div class="auth-intro-copy"><span class="eyebrow">${registering ? 'Build your confidence' : 'Welcome back'}</span><h1>${registering ? 'Learn the signs. Trust your checks.' : 'Good to see you again.'}</h1><p>${registering ? 'Create an account to save your learning progress and see your skills grow.' : 'Sign in to continue your safety practice and pick up where you left off.'}</p></div></section>
      <section class="auth-form-wrap"><form class="auth-form" id="auth-form"><h2>${registering ? 'Create your account' : 'Sign in'}</h2><p>${registering ? 'It only takes a moment to get started.' : 'Use the email and password for your BAIT account.'}</p><div id="form-error"></div>
        ${registering ? '<div class="field"><label for="display-name">Your name</label><input id="display-name" name="display_name" autocomplete="name" required maxlength="100" placeholder="e.g. Asha Rao"></div>' : ''}
        <div class="field"><label for="email">Email address</label><input id="email" name="email" type="email" autocomplete="email" required placeholder="name@gmail.com" aria-describedby="email-help"><small class="field-help" id="email-help">Use a valid address such as name@gmail.com.</small></div>
        <div class="field"><label for="password">Password</label><input id="password" name="password" type="password" autocomplete="${registering ? 'new-password' : 'current-password'}" required minlength="${registering ? 8 : 1}" placeholder="${registering ? 'At least 8 characters' : 'Your password'}"></div>
        ${registering ? '<div class="field"><label for="literacy">Learning level</label><select id="literacy" name="literacy_level"><option value="beginner">Beginner</option><option value="intermediate">Intermediate</option><option value="advanced">Advanced</option></select></div>' : ''}
        <button class="btn btn-primary" type="submit" style="width:100%;margin-top:8px">${registering ? 'Create account' : 'Sign in'}</button>
        <p style="margin-top:20px">${registering ? 'Already have an account?' : "Don't have an account?"} <a href="${pageUrl('pages/' + (registering ? 'login' : 'register') + '.html')}">${registering ? 'Sign in' : 'Create an account'}</a></p>
      </form></section></main>`);
    const authForm = $('#auth-form');
    const emailInput = $('#email', authForm);
    emailInput.addEventListener('input', () => emailInput.setCustomValidity(''));
    authForm.addEventListener('submit', async (event) => {
      event.preventDefault();
      if (!validEmailAddress(emailInput.value.trim())) { emailInput.setCustomValidity('Enter a complete email address, such as name@gmail.com.'); emailInput.reportValidity(); return; }
      emailInput.setCustomValidity('');
      const form = new FormData(event.currentTarget); const button = $('button[type="submit"]', event.currentTarget); button.disabled = true; button.textContent = 'Please wait…'; $('#form-error').innerHTML = '';
      try {
        const response = registering
          ? await window.api.post('/api/v1/auth/register', { display_name: form.get('display_name').trim(), email: form.get('email').trim(), password: form.get('password'), literacy_level: form.get('literacy_level'), language: window.i18n?.getLanguage() || 'en' })
          : await window.api.loginWithForm(form.get('email').trim(), form.get('password'));
        window.auth.setSession(response.access_token, response.user);
        const next = new URLSearchParams(location.search).get('next');
        location.href = next && next.startsWith(frontendRoot) ? next : pageUrl('pages/dashboard.html');
      } catch (error) { $('#form-error').innerHTML = errorBox(error); button.disabled = false; button.textContent = registering ? 'Create account' : 'Sign in'; }
    });
  }

  async function analyzerPage() {
    shell(`<main class="main">${heading('A helpful second look', 'Scam analyzer', 'Check a suspicious message, a web address, or a screenshot. This tool uses pattern matching and never opens submitted links.')}
      <div class="panel"><div class="tabs" role="tablist"><button class="tab active" data-tab="message">Message</button><button class="tab" data-tab="url">Web address</button><button class="tab" data-tab="screenshot">Screenshot</button></div><div id="analyzer-form"></div><div id="analysis-result" aria-live="polite"></div></div>
      <p class="muted" style="margin-top:14px">This educational check can miss warning signs or flag harmless content. When in doubt, verify with the organization through its official app or website.</p></main>`);
    const formNode = $('#analyzer-form');
    const renderForm = (type) => {
      document.querySelectorAll('[data-tab]').forEach((b) => b.classList.toggle('active', b.dataset.tab === type));
      const common = '<button class="btn btn-primary" type="submit">Analyze safely</button>';
      formNode.innerHTML = type === 'message'
        ? `<form id="analyze-message"><div class="field"><label for="message-text">Message text</label><textarea id="message-text" name="text" maxlength="10000" required placeholder="Paste the SMS, email, or message here. You can remove names and private details first."></textarea><span class="field-help">Up to 10,000 characters. Submitted content is not stored in full.</span></div>${common}</form>`
        : type === 'url'
          ? `<form id="analyze-url"><div class="field"><label for="url-text">Web address</label><input id="url-text" name="url" type="text" maxlength="2000" required placeholder="https://example.com"></div>${common}</form>`
          : `<form id="analyze-file"><div class="field"><label for="screenshot-file">Screenshot image</label><input id="screenshot-file" name="file" type="file" accept="image/png,image/jpeg,.png,.jpg,.jpeg" required><span class="field-help">PNG or JPEG, up to 5 MB. OCR may not be installed on this computer.</span></div>${common}</form>`;
      const form = $('form', formNode);
      form.addEventListener('submit', async (event) => {
        event.preventDefault(); const submit = $('button[type="submit"]', form); submit.disabled = true; submit.textContent = 'Checking…'; $('#analysis-result').innerHTML = '';
        try {
          let result;
          if (type === 'message') result = await window.api.post('/api/v1/analyze/message', { text: new FormData(form).get('text') });
          else if (type === 'url') result = await window.api.post('/api/v1/analyze/url', { url: new FormData(form).get('url') });
          else { const fd = new FormData(); fd.append('file', new FormData(form).get('file')); result = await window.api.postForm('/api/v1/analyze/screenshot', fd); }
          showAnalysis(result);
        } catch (error) { $('#analysis-result').innerHTML = errorBox(error); }
        finally { submit.disabled = false; submit.textContent = 'Analyze safely'; }
      });
    };
    const showAnalysis = (result) => {
      const risk = String(result.risk_level || 'unknown').toLowerCase();
      $('#analysis-result').innerHTML = `<section class="result" data-risk="${esc(risk)}"><div class="result-title"><div><span class="eyebrow">Pattern check result</span><h2 style="margin-top:9px">${esc(titleCase(risk))} risk</h2></div><span class="risk-pill">Score ${esc(result.score)} / 100</span></div>
        ${result.reasons?.length ? `<h3 style="margin-top:18px">Why it was flagged</h3><ul class="list">${result.reasons.map((x) => `<li>${esc(x)}</li>`).join('')}</ul>` : ''}
        ${result.indicators?.length ? `<h3 style="margin-top:18px">Indicators</h3><div class="flex gap-2" style="flex-wrap:wrap;margin-top:9px">${result.indicators.map((x) => `<span class="tag">${esc(x.label)} · ${esc(x.weight)}</span>`).join('')}</div>` : ''}
        ${result.recommended_actions?.length ? `<h3 style="margin-top:18px">What you can do</h3><ul class="list">${result.recommended_actions.map((x) => `<li>${esc(x)}</li>`).join('')}</ul>` : ''}
        ${result.extracted_text ? `<details><summary>View extracted text</summary><p>${esc(result.extracted_text)}</p></details>` : ''}<p class="muted">${esc(result.disclaimer || 'This is an educational pattern check, not a definitive security assessment.')}</p></section>`;
    };
    document.querySelectorAll('[data-tab]').forEach((b) => b.addEventListener('click', () => renderForm(b.dataset.tab)));
    renderForm('message');
  }

  async function dashboardPage() {
    if (!requireLogin()) return;
    shell(`<main class="main"><div id="dashboard-content" class="loading">Loading your overview…</div></main>`);
    try {
      const data = await window.api.get('/api/v1/users/me/dashboard');
      $('#dashboard-content').innerHTML = `${heading('Your learning space', `Welcome back, ${esc(data.user.name)}.`, 'A quick look at your safety practice and what to explore next.')}
        <div class="grid grid-3x"><div class="stat-card"><span>Lessons completed</span><strong>${data.stats.lessons_completed}</strong></div><div class="stat-card"><span>Simulation decisions</span><strong>${data.stats.simulations_done}</strong></div><div class="stat-card"><span>Overall skill score</span><strong>${data.stats.overall_score}<small style="font-size:.9rem;color:var(--text-muted)"> / 100</small></strong></div></div>
        <section class="section"><div class="grid grid-2x"><div class="panel"><h2>Skill snapshot</h2>${skillBars(data.skills)}</div><div class="panel"><h2>Quick actions</h2><p>Build confidence with a short practice session.</p><div class="stack" style="margin-top:17px"><a class="btn btn-primary" href="${pageUrl('pages/simulator.html')}">Practice a scenario</a><a class="btn btn-soft" href="${pageUrl('pages/analyzer.html')}">Check a suspicious message</a><a class="btn btn-soft" href="${pageUrl('pages/learn.html')}">Browse safety lessons</a></div></div></div></section>
        <section class="section"><div class="section-head"><div><span class="eyebrow">Picked for you</span><h2>Recommended lessons</h2></div><a href="${pageUrl('pages/learn.html')}">All lessons →</a></div><div class="grid grid-3x">${data.recommended_lessons.length ? data.recommended_lessons.map((l) => `<article class="lesson-card"><span class="tag">${esc(titleCase(l.category))}</span><h3>${esc(l.title)}</h3><p>${esc(titleCase(l.difficulty))} · ${l.estimated_minutes} min</p><div class="card-footer"><a class="btn btn-small btn-soft" href="${pageUrl('pages/learn.html?lesson=' + l.id)}">Start lesson</a></div></article>`).join('') : empty('Your lesson suggestions will appear here.')}</div></section>`;
    } catch (error) { $('#dashboard-content').innerHTML = `${heading('Your learning space', 'Dashboard', 'Your progress will appear here.')}${errorBox(error)}`; }
  }

  function skillBars(skills) {
    const labels = [['phishing', 'Phishing recognition'], ['url_awareness', 'URL awareness'], ['payment_safety', 'Payment safety'], ['social_engineering', 'Social engineering'], ['data_protection', 'Data protection']];
    return labels.map(([key, label]) => `<div class="bar-row"><span>${label}</span><div class="bar-track"><i style="width:${Math.max(0, Math.min(100, Number(skills[key]) || 0))}%"></i></div><strong>${Number(skills[key]) || 0}</strong></div>`).join('');
  }

  async function simulatorPage() {
    shell(`<main class="main">${heading('Practice makes prepared', 'Scam simulator', 'Read each fictional scenario, choose your next step, and see what warning signs to look for. Sign in to save your results.')}
      <div id="simulator-content" class="loading">Loading scenarios…</div></main>`);
    let scenarios = [];
    try {
      scenarios = await window.api.get('/api/v1/simulator/scenarios');
      const root = $('#simulator-content');
      root.innerHTML = `<div class="grid grid-3x">${scenarios.map((s) => `<article class="scenario-card"><span class="tag">${esc(titleCase(s.category))} · ${esc(titleCase(s.difficulty))}</span><h3>${esc(s.title)}</h3><p>${esc(s.description)}</p><div class="card-footer"><button class="btn btn-small btn-soft" data-scenario="${s.id}">Start scenario →</button></div></article>`).join('') || empty('No scenarios are available right now.')}</div><div id="scenario-detail" style="margin-top:24px"></div>`;
      root.querySelectorAll('[data-scenario]').forEach((button) => button.addEventListener('click', () => openScenario(Number(button.dataset.scenario))));
      const selected = Number(new URLSearchParams(location.search).get('scenario'));
      if (selected) openScenario(selected);
    } catch (error) { $('#simulator-content').innerHTML = errorBox(error); }

    async function openScenario(id) {
      const target = $('#scenario-detail'); if (!target) return;
      target.innerHTML = '<div class="loading">Opening scenario…</div>';
      try {
        const s = await window.api.get('/api/v1/simulator/scenarios/' + id); const started = Date.now();
        target.innerHTML = `<section class="panel"><span class="eyebrow">${esc(titleCase(s.category))}</span><h2 style="margin:12px 0 8px">${esc(s.title)}</h2><p>${esc(s.description)}</p><blockquote class="notice" style="margin:20px 0;white-space:pre-wrap">${esc(s.message_content)}</blockquote><form id="scenario-answer"><fieldset style="border:0"><legend style="font-weight:700;margin-bottom:11px">What would you do next?</legend><div class="stack">${s.options.map((o) => `<label class="option"><input type="radio" name="option" value="${esc(o.id)}" required><span>${esc(o.text)}</span></label>`).join('')}</div></fieldset><button class="btn btn-primary" style="margin-top:16px" type="submit">Submit my choice</button></form><div id="scenario-result" aria-live="polite"></div></section>`;
        const scenarioForm = $('#scenario-answer', target);
        scenarioForm.querySelectorAll('input[type="radio"]').forEach((radio) => radio.addEventListener('change', () => {
          scenarioForm.querySelectorAll('.option').forEach((label) => label.classList.toggle('selected', $('input', label).checked));
        }));
        scenarioForm.addEventListener('submit', async (event) => {
          event.preventDefault();
          const selectedInput = $('input[name="option"]:checked', scenarioForm);
          if (!selectedInput) {
            $('#scenario-result', target).innerHTML = '<p class="quiz-validation" role="alert">Choose an answer before submitting.</p>';
            $('input[name="option"]', scenarioForm)?.focus(); return;
          }
          if (!requireLogin()) return;
          const selected = new FormData(scenarioForm).get('option');
          const button = $('button[type="submit"]', event.currentTarget); button.disabled = true;
          try {
            const result = await window.api.post('/api/v1/simulator/attempt', { scenario_id: id, selected_option_id: selected, time_taken_seconds: Math.round((Date.now() - started) / 1000) });
            $('#scenario-result').innerHTML = `<div class="result" data-risk="${result.is_correct ? 'low' : 'suspicious'}"><h3>${result.is_correct ? 'Good call — that was the safer choice.' : 'There’s a safer next step.'}</h3><p style="margin-top:7px">${esc(result.explanation)}</p><p style="margin-top:9px"><strong>Safer action:</strong> ${esc(result.recommended_action)}</p>${result.warning_signs?.length ? `<h4 style="margin-top:15px">Warning signs</h4><ul class="list">${result.warning_signs.map((x) => `<li>${esc(x)}</li>`).join('')}</ul>` : ''}<p><strong>Points earned:</strong> ${result.score_earned}</p><a class="btn btn-small btn-soft" href="${pageUrl('pages/progress.html')}">See my progress</a></div>`;
          } catch (error) { $('#scenario-result').innerHTML = errorBox(error); button.disabled = false; }
        });
        target.scrollIntoView({ behavior: 'smooth', block: 'start' });
      } catch (error) { target.innerHTML = errorBox(error); }
    }
  }

  async function learnPage() {
    shell(`<main class="main">${heading('Clear, bite-sized guidance', 'Learn cyber safety', 'Explore practical lessons to help you recognize pressure tactics, check links, and protect your accounts.')}
      <div id="learn-content" class="loading">Loading lessons…</div></main>`);
    try {
      const lessons = await window.api.get('/api/v1/learn/lessons'); const root = $('#learn-content');
      root.innerHTML = `<div class="grid grid-3x">${lessons.map((l) => `<article class="lesson-card"><span class="tag">${esc(titleCase(l.category))}</span><h3>${esc(l.title)}</h3><p>${esc(titleCase(l.difficulty))} · ${l.estimated_minutes} min${l.completed ? ' · ✓ Complete' : ''}</p><div class="card-footer"><button class="btn btn-small btn-soft" data-lesson="${l.id}">${l.completed ? 'Review lesson' : 'Open lesson'} →</button></div></article>`).join('') || empty('No lessons are available yet.')}</div><div id="lesson-detail" style="margin-top:24px"></div>`;
      root.querySelectorAll('[data-lesson]').forEach((button) => button.addEventListener('click', () => openLesson(Number(button.dataset.lesson))));
      const selected = Number(new URLSearchParams(location.search).get('lesson')); if (selected) openLesson(selected);
    } catch (error) { $('#learn-content').innerHTML = errorBox(error); }

    async function openLesson(id) {
      const target = $('#lesson-detail'); target.innerHTML = '<div class="loading">Opening lesson…</div>';
      try {
        const lesson = await window.api.get('/api/v1/learn/lessons/' + id);
        target.innerHTML = `<article class="panel"><span class="eyebrow">${esc(titleCase(lesson.category))} · ${lesson.estimated_minutes} min</span><h2 style="margin:12px 0 16px">${esc(lesson.title)}</h2><div class="lesson-copy" style="white-space:pre-wrap;line-height:1.8;color:var(--text-secondary)">${esc(lesson.content)}</div>${lesson.warning_signs?.length ? `<h3 style="margin-top:22px">Warning signs</h3><ul class="list">${lesson.warning_signs.map((x) => `<li>${esc(x)}</li>`).join('')}</ul>` : ''}${lesson.practical_example ? `<div class="notice" style="margin-top:20px"><strong>Example to consider</strong><br>${esc(lesson.practical_example)}</div>` : ''}${lesson.recommended_actions?.length ? `<h3 style="margin-top:22px">Safer actions</h3><ul class="list">${lesson.recommended_actions.map((x) => `<li>${esc(x)}</li>`).join('')}</ul>` : ''}
          ${lesson.quiz_questions?.length ? `<form id="lesson-quiz" style="margin-top:24px"><h3>Quick check</h3>${lesson.quiz_questions.map((q, qi) => `<fieldset style="border:0;margin-top:18px"><legend style="font-weight:700;margin-bottom:9px">${qi + 1}. ${esc(q.question)}</legend><div class="stack">${q.options.map((o, oi) => `<label class="option"><input type="radio" name="q${qi}" value="${oi}" required><span>${esc(o.text)}</span></label>`).join('')}</div></fieldset>`).join('')}<button class="btn btn-primary" style="margin-top:18px" type="submit">Check answers and save</button></form>` : `<button id="lesson-complete" class="btn btn-primary" style="margin-top:22px">Mark lesson complete</button>`}<div id="lesson-result" aria-live="polite"></div></article>`;
        const saveProgress = async (score) => {
          if (!requireLogin()) return;
          await window.api.post('/api/v1/learn/progress', { lesson_id: id, completed: true, quiz_score: score });
          $('#lesson-result').innerHTML = '<div class="result" data-risk="low"><strong>Progress saved.</strong> This lesson is now marked complete.</div>';
        };
        const quiz = $('#lesson-quiz');
        if (quiz) {
          let submitted = false;
          quiz.querySelectorAll('input[type="radio"]').forEach((radio) => radio.addEventListener('change', () => {
            quiz.querySelectorAll(`input[name="${radio.name}"]`).forEach((input) => input.closest('.option').classList.toggle('selected', input.checked));
            const message = $('#lesson-quiz-validation', quiz); if (message) message.textContent = '';
          }));
          quiz.addEventListener('submit', async (event) => {
          event.preventDefault(); if (submitted) return;
          const unanswered = lesson.quiz_questions.findIndex((_, qi) => !$(`input[name="q${qi}"]:checked`, quiz));
          if (unanswered !== -1) {
            let message = $('#lesson-quiz-validation', quiz);
            if (!message) { message = document.createElement('p'); message.id = 'lesson-quiz-validation'; message.className = 'quiz-validation'; message.setAttribute('role', 'alert'); quiz.prepend(message); }
            message.textContent = 'Please answer every question before submitting.';
            $(`input[name="q${unanswered}"]`, quiz)?.focus(); return;
          }
          if (!requireLogin()) return;
          submitted = true;
          const answers = new FormData(quiz); let correct = 0;
          lesson.quiz_questions.forEach((q, qi) => { const selectedIndex = Number(answers.get('q' + qi)); if (q.options[selectedIndex]?.is_correct) correct++; });
          const score = Math.round((correct / lesson.quiz_questions.length) * 100);
          lesson.quiz_questions.forEach((q, qi) => q.options.forEach((o, oi) => {
            const input = $(`input[name="q${qi}"][value="${oi}"]`, quiz); const label = input.closest('.option');
            if (o.is_correct) { label.classList.add('is-correct'); label.insertAdjacentHTML('beforeend', '<span class="answer-state">Correct answer</span>'); }
            else if (input.checked) { label.classList.add('is-wrong'); label.insertAdjacentHTML('beforeend', '<span class="answer-state">Your choice</span>'); }
            input.disabled = true;
          }));
          $('button[type="submit"]', quiz).disabled = true;
          try { await saveProgress(score); $('#lesson-result').insertAdjacentHTML('afterbegin', `<p>You got ${correct} of ${lesson.quiz_questions.length} correct (${score}%).</p>`); }
          catch (error) { submitted = false; quiz.querySelectorAll('input[type="radio"]').forEach((input) => { input.disabled = false; }); $('button[type="submit"]', quiz).disabled = false; $('#lesson-result').innerHTML = errorBox(error); }
          });
        }
        const complete = $('#lesson-complete');
        if (complete) complete.addEventListener('click', async () => { try { await saveProgress(null); } catch (error) { $('#lesson-result').innerHTML = errorBox(error); } });
        target.scrollIntoView({ behavior: 'smooth', block: 'start' });
      } catch (error) { target.innerHTML = errorBox(error); }
    }
  }

  async function skillsPage() {
    if (!requireLogin()) return;
    shell(`<main class="main"><div id="skills-content" class="loading">Loading your skill profile…</div></main>`);
    try {
      const data = await window.api.get('/api/v1/users/me/dashboard');
      $('#skills-content').innerHTML = `${heading('Practice over time', 'Your safety skills', 'Scores are calculated from your simulation choices. Complete more scenarios to build a more useful picture.')}
        <div class="grid grid-2x"><section class="panel"><h2>Skill profile</h2>${skillBars(data.skills)}</section><section class="panel"><h2>Keep building</h2><p>Each scenario gives you a chance to notice a signal and choose a safe response.</p><a class="btn btn-primary" style="margin-top:18px" href="${pageUrl('pages/simulator.html')}">Practice scenarios</a><div class="notice" style="margin-top:18px">A score is a learning indicator, not a guarantee of protection.</div></section></div>`;
    } catch (error) { $('#skills-content').innerHTML = errorBox(error); }
  }

  async function progressPage() {
    if (!requireLogin()) return;
    shell(`<main class="main"><div id="progress-content" class="loading">Loading your recent activity…</div></main>`);
    try {
      const data = await window.api.get('/api/v1/users/me/progress'); const sim = data.simulation_history || []; const lesson = data.lesson_history || [];
      const row = (name, detail, date, badge) => `<div class="flex-between" style="gap:12px;padding:14px 0;border-bottom:1px solid var(--border)"><div><strong>${esc(name || 'Activity')}</strong><div class="muted">${esc(detail)} · ${date ? new Date(date).toLocaleDateString() : 'In progress'}</div></div><span class="tag">${esc(badge)}</span></div>`;
      $('#progress-content').innerHTML = `${heading('Your journey so far', 'Progress & activity', 'Review your recent practice and completed learning.')}
        <div class="grid grid-2x"><section class="panel"><h2 data-i18n="progress.simPractice">Simulation practice</h2>${sim.length ? sim.map((x) => row(x.scenario_title, x.is_correct ? 'Safer choice' : 'Try another approach', x.attempted_at, `${x.score} pts`)).join('') : empty('Your scenario attempts will appear here.')}</section>
        <section class="panel"><h2 data-i18n="progress.lessons">Lessons</h2>${lesson.length ? lesson.map((x) => row(x.lesson_title, x.completed ? 'Completed' : 'Started', x.completed_at, x.quiz_score == null ? 'Learning' : `${x.quiz_score}% quiz`)).join('') : empty('Your lesson activity will appear here.')}</section></div>`;
      if (window.i18n) window.i18n.setLanguage(window.i18n.getLanguage());
    } catch (error) { $('#progress-content').innerHTML = errorBox(error); }
  }

  async function settingsPage() {
    if (!requireLogin()) return;
    shell(`<main class="main">${heading('Make BAIT work for you', 'Settings', 'Update your profile and learning preferences.')}
      <div class="grid grid-2x"><form class="panel" id="profile-form"><h2 data-i18n="settings.profile">Profile</h2><div id="profile-message"></div><div class="field"><label for="setting-name" data-i18n="settings.displayName">Display name</label><input id="setting-name" name="display_name" required maxlength="100" value="${esc(user()?.display_name || '')}"></div><div class="field"><label data-i18n="settings.email">Email</label><input value="${esc(user()?.email || '')}" disabled></div><button class="btn btn-primary" data-i18n="settings.saveProfile">Save profile</button></form>
      <form class="panel" id="prefs-form"><h2 data-i18n="settings.preferences">Preferences</h2><div id="prefs-message"></div><div class="field"><label for="setting-language" data-i18n="settings.language">Language</label><select id="setting-language" name="language"><option value="en" data-i18n="settings.languageEnglish">English</option><option value="kn" data-i18n="settings.languageKannada">ಕನ್ನಡ</option><option value="hi" data-i18n="settings.languageHindi">हिंदी</option></select></div><div class="field"><label for="setting-level" data-i18n="settings.learningLevel">Learning level</label><select id="setting-level" name="literacy_level"><option value="beginner" data-i18n="settings.levelBeginner">Beginner</option><option value="intermediate" data-i18n="settings.levelIntermediate">Intermediate</option><option value="advanced" data-i18n="settings.levelAdvanced">Advanced</option></select></div><div class="field"><label data-i18n="settings.appearance">Appearance</label><button type="button" class="btn btn-soft theme-toggle-btn">Toggle theme</button></div><button class="btn btn-primary" data-i18n="settings.savePreferences">Save preferences</button></form></div></main>`);
    try {
      const prefs = await window.api.get('/api/v1/users/me/preferences'); $('#setting-language').value = prefs.language; $('#setting-level').value = prefs.literacy_level;
      $('#profile-form').addEventListener('submit', async (event) => {
        event.preventDefault(); const name = new FormData(event.currentTarget).get('display_name').trim();
        try { const result = await window.api.put('/api/v1/users/me', { display_name: name }); window.auth.setSession(window.auth.getToken(), result); $('#profile-message').innerHTML = `<div class="notice" data-i18n="settings.profileSaved">${window.i18n.t('settings.profileSaved')}</div>`; }
        catch (error) { $('#profile-message').innerHTML = errorBox(error); }
      });
      $('#prefs-form').addEventListener('submit', async (event) => {
        event.preventDefault(); const form = new FormData(event.currentTarget);
        try { const result = await window.api.put('/api/v1/users/me/preferences', { language: form.get('language'), literacy_level: form.get('literacy_level'), theme: window.theme.get() }); window.i18n.setLanguage(result.language); $('#prefs-message').innerHTML = `<div class="notice" data-i18n="settings.preferencesSaved">${window.i18n.t('settings.preferencesSaved')}</div>`; }
        catch (error) { $('#prefs-message').innerHTML = errorBox(error); }
      });
      if (window.theme) window.theme.init();
    } catch (error) { $('#prefs-message').innerHTML = errorBox(error); }
  }

  function aboutPage() {
    shell(`<main class="main">${heading('About BAIT', 'Before you Act, Investigate & Think.', 'BAIT is a learning platform that helps people build practical awareness of digital fraud and safer online habits.')}
      <div class="grid grid-2x"><section class="panel"><h2>How BAIT helps</h2><p>Use the analyzer for a rule-based second look, practice decision-making in fictional simulations, and work through short lessons about common online risks.</p><h3 style="margin-top:20px">A thoughtful pause</h3><p>Check the sender, look closely at the address, and use an official channel you already trust before sharing information or sending money.</p></section><section class="panel"><h2>Keep in mind</h2><p>BAIT is an educational tool. Its pattern checks are not a definitive security assessment and cannot guarantee protection. Never rely on a result alone to decide whether content is safe.</p><h3 style="margin-top:20px">Need to report cybercrime in India?</h3><p>Visit <a href="https://cybercrime.gov.in" target="_blank" rel="noopener noreferrer">cybercrime.gov.in</a> or call the national helpline at <strong>1930</strong>.</p></section></div></main>`);
  }

  async function init() {
    if (window.i18n) window.i18n.init();
    if (page === 'login' || page === 'register') authPage(page);
    else if (page === 'analyzer') await analyzerPage();
    else if (page === 'dashboard') await dashboardPage();
    else if (page === 'simulator') await simulatorPage();
    else if (page === 'learn') await learnPage();
    else if (page === 'skills') await skillsPage();
    else if (page === 'progress') await progressPage();
    else if (page === 'settings') await settingsPage();
    else if (page === 'about') aboutPage();
    else shell(home());
  }

  if (document.readyState === 'loading') document.addEventListener('DOMContentLoaded', init);
  else init();
})();
