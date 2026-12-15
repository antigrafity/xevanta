(() => {
  const $ = (s, r = document) => r.querySelector(s);
  const $$ = (s, r = document) => [...r.querySelectorAll(s)];
  const reduceMotion = window.matchMedia('(prefers-reduced-motion: reduce)').matches;

  // Header state on scroll + back-to-top (rAF-throttled)
  const header = $('.site-header');
  const toTop = $('.to-top');
  let ticking = false;
  const onScroll = () => {
    const y = window.scrollY;
    header && header.classList.toggle('scrolled', y > 30);
    toTop && toTop.classList.toggle('show', y > 600);
    ticking = false;
  };
  window.addEventListener('scroll', () => {
    if (!ticking) { ticking = true; requestAnimationFrame(onScroll); }
  }, { passive: true });
  onScroll();
  toTop && toTop.addEventListener('click', () => {
    window.scrollTo({ top: 0, behavior: reduceMotion ? 'auto' : 'smooth' });
    const skip = $('#main');
    skip && skip.focus({ preventScroll: true });
  });

  // Mobile nav drawer
  const toggle = $('.nav-toggle');
  const nav = $('.nav');
  const backdrop = $('.nav-backdrop');
  if (toggle && nav) {
    const setOpen = (open, returnFocus) => {
      nav.classList.toggle('open', open);
      document.body.classList.toggle('nav-open', open);
      toggle.setAttribute('aria-expanded', String(open));
      toggle.setAttribute('aria-label', open ? 'Close menu' : 'Open menu');
      if (open) { const first = $('a', nav); first && setTimeout(() => first.focus(), 50); }
      else if (returnFocus) toggle.focus();
    };
    toggle.addEventListener('click', () => setOpen(!nav.classList.contains('open')));
    backdrop && backdrop.addEventListener('click', () => setOpen(false, true));
    $$('a', nav).forEach((a) => a.addEventListener('click', () => setOpen(false)));
    document.addEventListener('keydown', (e) => {
      if (e.key === 'Escape' && nav.classList.contains('open')) setOpen(false, true);
    });
    window.matchMedia('(min-width: 901px)').addEventListener('change', (m) => m.matches && setOpen(false));
  }

  // Reveal on scroll (staggered via CSS delay classes)
  const items = $$('.reveal');
  if (!reduceMotion && 'IntersectionObserver' in window) {
    const io = new IntersectionObserver((entries) => {
      entries.forEach((en) => {
        if (en.isIntersecting) { en.target.classList.add('in'); io.unobserve(en.target); }
      });
    }, { threshold: 0.12, rootMargin: '0px 0px -40px 0px' });
    items.forEach((el) => io.observe(el));
  } else {
    items.forEach((el) => el.classList.add('in'));
  }

  // About page: highlight the section currently in view
  const sub = $$('.subnav a');
  if (sub.length && 'IntersectionObserver' in window) {
    const map = new Map(sub.map((a) => [a.getAttribute('href').slice(1), a]));
    const so = new IntersectionObserver((entries) => {
      entries.forEach((en) => {
        if (!en.isIntersecting) return;
        sub.forEach((a) => { a.classList.remove('on'); a.removeAttribute('aria-current'); });
        const a = map.get(en.target.id);
        if (a) {
          a.classList.add('on');
          a.setAttribute('aria-current', 'true');
          const bar = a.parentElement;
          bar.scrollTo({ left: a.offsetLeft - bar.clientWidth / 2 + a.clientWidth / 2, behavior: reduceMotion ? 'auto' : 'smooth' });
        }
      });
    }, { rootMargin: '-45% 0px -50% 0px' });
    map.forEach((_, id) => { const s = document.getElementById(id); s && so.observe(s); });
  }

  // Justify every description that runs to 3+ lines; short ones (1-2 lines) keep their normal alignment.
  // Safety net: if justifying would open up very wide gaps between words, that paragraph is left as is.
  const MIN_LINES = 3;
  const MAX_GAP_EM = 1.8;
  const TARGETS = 'main p, main address, main .value span';
  const SKIP = '.brief, .crumbs, .pill, .err, .helper, .drop, .alert, .form-note, .err-summary';
  const maxGap = (el) => {
    const r = document.createRange();
    const tw = document.createTreeWalker(el, NodeFilter.SHOW_TEXT);
    let n, mx = 0;
    while ((n = tw.nextNode())) {
      const t = n.textContent;
      for (let i = t.indexOf(' '); i !== -1; i = t.indexOf(' ', i + 1)) {
        r.setStart(n, i); r.setEnd(n, i + 1);
        const rects = r.getClientRects();
        if (rects.length === 1) mx = Math.max(mx, rects[0].width);
      }
    }
    return mx;
  };
  const fitJustify = () => {
    $$(TARGETS).forEach((el) => {
      if (el.closest(SKIP)) return;
      el.classList.remove('jfy', 'jfy-c');
      const cs = getComputedStyle(el);
      const lh = parseFloat(cs.lineHeight) || parseFloat(cs.fontSize) * 1.7;
      const lines = Math.round(el.getBoundingClientRect().height / lh);
      if (lines < MIN_LINES) return;
      const centered = cs.textAlign === 'center';
      el.classList.add('jfy');
      if (centered) el.classList.add('jfy-c');
      if (maxGap(el) > parseFloat(cs.fontSize) * MAX_GAP_EM) el.classList.remove('jfy', 'jfy-c');
    });
  };
  let fitTimer;
  const scheduleFit = () => { clearTimeout(fitTimer); fitTimer = setTimeout(fitJustify, 150); };
  (document.fonts ? document.fonts.ready : Promise.resolve()).then(fitJustify);
  window.addEventListener('resize', scheduleFit);

  const yr = $('#yr');
  if (yr) yr.textContent = new Date().getFullYear();

  // ---------------- Enquiry form ----------------
  const form = $('#enquiry-form');
  if (!form) return;

  // URL of the private server endpoint / CRM webhook that receives enquiries.
  // Keep the receiving email address on the server, never in this file.
  const ENDPOINT = '';
  const IS_LOCAL = ['localhost', '127.0.0.1', ''].includes(location.hostname);
  const MAX_FILE = 10 * 1024 * 1024; // 10 MB
  const ALLOWED = ['pdf', 'png', 'jpg', 'jpeg', 'doc', 'docx', 'xls', 'xlsx', 'txt', 'zip'];
  const EMAIL_RE = /^[^\s@]+@[^\s@]+\.[^\s@]{2,}$/;

  const LABELS = { name: 'Name', email: 'Email address', subject: 'Subject / enquiry type', message: 'Message', attachment: 'Attachment' };

  // Each validator returns an error message (cause + how to fix) or ''.
  const rules = {
    name: (v) => (v ? '' : 'Enter your name.'),
    email: (v) => (!v ? 'Enter your email address so we can reply.'
      : EMAIL_RE.test(v) ? '' : 'Enter an email address in the format name@company.com.'),
    subject: (v) => (v ? '' : 'Choose the type of enquiry.'),
    message: (v) => (v ? '' : 'Describe the product or component you need.'),
    attachment: () => {
      const f = form.elements.attachment.files[0];
      if (!f) return '';
      const ext = f.name.split('.').pop().toLowerCase();
      if (!ALLOWED.includes(ext)) return `“.${ext}” files are not accepted. Upload a PDF, image, Office document, TXT or ZIP file.`;
      if (f.size > MAX_FILE) return `This file is ${(f.size / 1024 / 1024).toFixed(1)} MB. Upload a file of 10 MB or less.`;
      return '';
    },
  };

  const setErr = (name, msg) => {
    const el = $(`[data-err="${name}"]`, form);
    const ctl = form.elements[name];
    if (el) el.textContent = msg || '';
    const field = el && el.closest('.field');
    field && field.classList.toggle('invalid', !!msg);
    if (ctl) msg ? ctl.setAttribute('aria-invalid', 'true') : ctl.removeAttribute('aria-invalid');
  };
  const check = (name) => {
    const ctl = form.elements[name];
    const msg = rules[name](ctl.type === 'file' ? '' : ctl.value.trim());
    setErr(name, msg);
    return msg;
  };

  // Validate after the user leaves a field they have typed in; re-check on input once flagged.
  Object.keys(rules).forEach((name) => {
    const ctl = form.elements[name];
    if (!ctl) return;
    ctl.addEventListener('blur', () => { if (ctl.type !== 'file' && ctl.value.trim()) check(name); });
    ctl.addEventListener(ctl.tagName === 'SELECT' || ctl.type === 'file' ? 'change' : 'input', () => {
      if (ctl.getAttribute('aria-invalid') === 'true' || ctl.type === 'file') check(name);
    });
  });

  // File picker label + drag state
  const drop = $('.drop', form);
  const fileInput = form.elements.attachment;
  const fname = $('.fname', form);
  const defaultLabel = fname ? fname.textContent : '';
  const showFile = () => {
    const f = fileInput.files[0];
    if (fname) fname.textContent = f ? `${f.name} (${(f.size / 1024 / 1024).toFixed(2)} MB)` : defaultLabel;
  };
  fileInput.addEventListener('change', showFile);
  ['dragenter', 'dragover'].forEach((ev) => drop.addEventListener(ev, () => drop.classList.add('drag')));
  ['dragleave', 'drop'].forEach((ev) => drop.addEventListener(ev, () => drop.classList.remove('drag')));

  const ok = $('.alert.ok', form);
  const bad = $('.alert.bad', form);
  const summary = $('.err-summary', form);
  const list = $('ul', summary);

  form.addEventListener('submit', async (e) => {
    e.preventDefault();
    ok.classList.remove('show');
    bad.classList.remove('show');

    const errors = Object.keys(rules).map((n) => [n, check(n)]).filter(([, m]) => m);
    list.innerHTML = '';
    if (errors.length) {
      errors.forEach(([n, m]) => {
        const li = document.createElement('li');
        const a = document.createElement('a');
        a.href = `#${n}`;
        a.textContent = `${LABELS[n]}: ${m}`;
        a.addEventListener('click', (ev) => { ev.preventDefault(); form.elements[n].focus(); });
        li.appendChild(a); list.appendChild(li);
      });
      summary.classList.add('show');
      summary.focus();
      return;
    }
    summary.classList.remove('show');
    if (form.elements.website.value) return; // honeypot: silently drop bots

    const btn = $('button[type=submit]', form);
    const label = btn.innerHTML;
    btn.disabled = true;
    btn.setAttribute('aria-busy', 'true');
    btn.innerHTML = '<span class="spinner" aria-hidden="true"></span> SENDING';
    try {
      if (ENDPOINT) {
        const ctrl = new AbortController();
        const t = setTimeout(() => ctrl.abort(), 20000);
        const res = await fetch(ENDPOINT, { method: 'POST', body: new FormData(form), signal: ctrl.signal });
        clearTimeout(t);
        if (!res.ok) throw new Error('Request failed');
      } else if (IS_LOCAL) {
        // Local preview only: simulate a successful send.
        await new Promise((r) => setTimeout(r, 700));
        console.warn('Enquiry form is in demo mode: set ENDPOINT in js/main.js.');
      } else {
        throw new Error('Form endpoint not configured');
      }
      form.reset();
      showFile();
      ok.classList.add('show');
      ok.focus();
    } catch (err) {
      // Keep everything the user entered so they can retry.
      bad.classList.add('show');
      bad.focus();
    } finally {
      btn.disabled = false;
      btn.removeAttribute('aria-busy');
      btn.innerHTML = label;
    }
  });
})();
