/*
  main.js
  -------
  1. Intro loader (first visit per session only)
  2. Header: shadow on scroll, mobile menu, active link while scrolling
  3. Rotating role text in the hero
  4. Project cards + filters (data from projects.js)
  5. Scroll reveal
  6. Contact form (Formspree, with an email-app fallback)
  7. Copy email button, back-to-top, footer year

  No libraries. The 2022 version loaded jQuery 1.7 just to remove the loader.
*/

const $ = (sel, root = document) => root.querySelector(sel);
const $$ = (sel, root = document) => Array.from(root.querySelectorAll(sel));
const reduceMotion = window.matchMedia('(prefers-reduced-motion: reduce)').matches;


/* ============ 1. Intro loader ============
   The inline script in <head> adds .show-intro when the intro should play.
   The CSS runs the animation; this only removes it at the end or on skip. */
(function intro() {
  const root = document.documentElement;
  const el = $('#intro');
  if (!el || !root.classList.contains('show-intro')) return;

  const INTRO_MS = 2200;
  let done = false;

  const finish = () => {
    if (done) return;
    done = true;
    el.classList.add('intro--leaving');
    try { sessionStorage.setItem('intro-seen', '1'); } catch (e) {}
    setTimeout(() => root.classList.remove('show-intro'), 400);
    window.removeEventListener('keydown', finish);
  };

  setTimeout(finish, INTRO_MS);
  el.addEventListener('click', finish);
  window.addEventListener('keydown', finish);
})();


/* ============ 2. Header ============ */
const header = $('#header');
const navToggle = $('#nav-toggle');
const navLinks = $('#nav-links');

function setMenu(open) {
  navLinks.classList.toggle('is-open', open);
  navToggle.setAttribute('aria-expanded', String(open));
  navToggle.setAttribute('aria-label', open ? 'Close menu' : 'Open menu');
  navToggle.innerHTML = `<i class="fa-solid ${open ? 'fa-xmark' : 'fa-bars'}" aria-hidden="true"></i>`;
  document.body.classList.toggle('menu-open', open);
}

navToggle.addEventListener('click', () => setMenu(!navLinks.classList.contains('is-open')));
$$('a', navLinks).forEach((a) => a.addEventListener('click', () => setMenu(false)));
document.addEventListener('keydown', (e) => { if (e.key === 'Escape') setMenu(false); });

// Header shadow + back-to-top visibility. The old version measured offsetTop
// and switched the nav to position: fixed; CSS position: sticky does it now.
const toTop = $('#to-top');
window.addEventListener('scroll', () => {
  const y = window.scrollY;
  header.classList.toggle('is-scrolled', y > 10);
  toTop.classList.toggle('is-visible', y > 600);
}, { passive: true });

toTop.addEventListener('click', () => window.scrollTo({ top: 0, behavior: reduceMotion ? 'auto' : 'smooth' }));

// Highlight the nav link of the section currently on screen.
const sectionLinks = $$('.nav__links a[href^="#"]');
const sectionObserver = new IntersectionObserver((entries) => {
  entries.forEach((entry) => {
    if (!entry.isIntersecting) return;
    sectionLinks.forEach((link) => {
      link.classList.toggle('is-active', link.getAttribute('href') === `#${entry.target.id}`);
    });
  });
}, { rootMargin: '-45% 0px -50% 0px' });

['about', 'skills', 'projects', 'contact'].forEach((id) => {
  const section = document.getElementById(id);
  if (section) sectionObserver.observe(section);
});


/* ============ 3. Rotating role text ============
   Types each role, waits, deletes it, moves to the next. */
(function typeRoles() {
  const el = $('#typed');
  if (!el || reduceMotion) return;

  let roles;
  try { roles = JSON.parse(el.dataset.roles); } catch (e) { return; }

  let roleIndex = 0;
  let charIndex = roles[0].length;   // starts fully typed (matches the HTML)
  let deleting = true;

  const tick = () => {
    const word = roles[roleIndex];
    charIndex += deleting ? -1 : 1;
    el.textContent = word.slice(0, charIndex);

    let delay = deleting ? 45 : 85;

    if (!deleting && charIndex === word.length) {
      deleting = true;
      delay = 1800;                   // pause on the full word
    } else if (deleting && charIndex === 0) {
      deleting = false;
      roleIndex = (roleIndex + 1) % roles.length;
      delay = 350;
    }
    setTimeout(tick, delay);
  };

  setTimeout(tick, 2600);             // first change after the intro
})();


/* ============ 4. Projects ============ */
const grid = $('#project-grid');
const filters = $('#filters');

const linkInfo = {
  case:   { icon: 'fa-solid fa-book-open', label: 'Case study' },
  live:   { icon: 'fa-solid fa-arrow-up-right-from-square', label: 'Live' },
  code:   { icon: 'fa-brands fa-github', label: 'Code' },
  report: { icon: 'fa-regular fa-file-lines', label: 'Report' }
};

function projectCard(p) {
  const links = (p.links || [])
    .map((l) => `
      <a href="${l.url}"${l.type === 'case' ? '' : ' target="_blank" rel="noopener"'} class="card__link">
        <i class="${linkInfo[l.type].icon}" aria-hidden="true"></i> ${l.label || linkInfo[l.type].label}
      </a>`)
    .join('');

  // Highlight numbers (used by the MSc project).
  const metrics = p.metrics
    ? `<dl class="card__metrics">${p.metrics.map((m) => `<div><dt>${m.label}</dt><dd>${m.value}</dd></div>`).join('')}</dl>`
    : '';

  // The image links to the most useful destination: case study > live > report > code.
  const order = ['case', 'live', 'report', 'code'];
  const main = (p.links || []).slice().sort((a, b) => order.indexOf(a.type) - order.indexOf(b.type))[0];
  const img = `<img src="${p.image}" alt="" loading="lazy">`;
  const badge = p.badge ? `<span class="card__badge">${p.badge}</span>` : '';

  return `
    <article class="card${p.featured ? ' card--featured' : ''} reveal" data-category="${p.category}">
      ${main
        ? `<a href="${main.url}"${main.type === 'case' ? '' : ' target="_blank" rel="noopener"'} class="card__media" tabindex="-1" aria-hidden="true">${img}${badge}</a>`
        : `<div class="card__media">${img}${badge}</div>`}
      <div class="card__body">
        <p class="card__category">${CATEGORIES.find((c) => c.id === p.category).label}</p>
        <h3 class="card__title">${p.title}</h3>
        <p class="card__summary">${p.summary}</p>
        ${metrics}
        <ul class="card__tech">${p.tech.map((t) => `<li>${t}</li>`).join('')}</ul>
        ${links ? `<div class="card__links">${links}</div>` : ''}
      </div>
    </article>`;
}

function renderProjects(category = 'all') {
  // Featured projects first, otherwise keep the order from projects.js.
  const list = PROJECTS
    .filter((p) => category === 'all' || p.category === category)
    .sort((a, b) => Number(Boolean(b.featured)) - Number(Boolean(a.featured)));

  grid.innerHTML = list.map(projectCard).join('');
  observeReveals($$('.reveal', grid));
}

filters.innerHTML = CATEGORIES.map((c, i) => {
  const count = c.id === 'all' ? PROJECTS.length : PROJECTS.filter((p) => p.category === c.id).length;
  return `<button type="button" class="filter" data-category="${c.id}" aria-pressed="${i === 0}">
            ${c.label} <span class="filter__count">${count}</span>
          </button>`;
}).join('');

filters.addEventListener('click', (e) => {
  const btn = e.target.closest('.filter');
  if (!btn) return;
  $$('.filter', filters).forEach((b) => b.setAttribute('aria-pressed', String(b === btn)));
  renderProjects(btn.dataset.category);
});


/* ============ 5. Scroll reveal ============ */
const revealObserver = ('IntersectionObserver' in window && !reduceMotion)
  ? new IntersectionObserver((entries) => {
      entries.forEach((entry) => {
        if (entry.isIntersecting) {
          entry.target.classList.add('is-visible');
          revealObserver.unobserve(entry.target);
        }
      });
    }, { threshold: 0.1 })
  : null;

function observeReveals(elements) {
  elements.forEach((el) => {
    if (revealObserver) revealObserver.observe(el);
    else el.classList.add('is-visible');
  });
}

renderProjects();
observeReveals($$('.reveal'));


/* ============ 6. Contact form ============
   The 2022 form used SMTPJS with a token written in the page source, where
   anyone could read it. Formspree keeps the email side off the page. */
const form = $('#contact-form');
const statusEl = $('#form-status');
const submitBtn = $('#form-submit');

const validators = {
  name: (v) => v.trim().length >= 2 || 'Please enter your name.',
  email: (v) => /^[^\s@]+@[^\s@]+\.[^\s@]{2,}$/.test(v.trim()) || 'Please enter a valid email address.',
  message: (v) => v.trim().length >= 10 || 'Please write at least 10 characters.'
};

function checkField(input) {
  const result = validators[input.name](input.value);
  const error = result === true ? '' : result;
  input.closest('.field').classList.toggle('is-invalid', Boolean(error));
  input.setAttribute('aria-invalid', String(Boolean(error)));
  input.closest('.field').querySelector('.field__error').textContent = error;
  return !error;
}

Object.keys(validators).forEach((name) => {
  const input = form.elements[name];
  input.addEventListener('blur', () => checkField(input));
  input.addEventListener('input', () => {
    if (input.getAttribute('aria-invalid') === 'true') checkField(input);
  });
});

form.addEventListener('submit', async (e) => {
  e.preventDefault();

  const inputs = Object.keys(validators).map((n) => form.elements[n]);
  const firstInvalid = inputs.find((input) => !checkField(input));
  if (firstInvalid) {
    firstInvalid.focus();
    return;
  }
  if (form.elements._gotcha.value) return;   // bot

  // Formspree not set up yet: open the visitor's email app instead.
  if (form.action.includes('YOUR_FORM_ID')) {
    const body = `${form.elements.message.value}\n\n${form.elements.name.value}\n${form.elements.email.value}`;
    window.location.href = `mailto:renzomoises97@gmail.com?subject=${encodeURIComponent('Portfolio enquiry')}&body=${encodeURIComponent(body)}`;
    return;
  }

  submitBtn.disabled = true;
  statusEl.className = 'form__status';
  statusEl.textContent = 'Sending…';

  try {
    const res = await fetch(form.action, {
      method: 'POST',
      body: new FormData(form),
      headers: { Accept: 'application/json' }
    });
    if (!res.ok) throw new Error(res.status);
    form.reset();
    statusEl.classList.add('is-success');
    statusEl.textContent = 'Thanks! Your message has been sent. I’ll reply soon.';
  } catch (err) {
    statusEl.classList.add('is-error');
    statusEl.textContent = 'Sorry, something went wrong. Please email me directly instead.';
  } finally {
    submitBtn.disabled = false;
  }
});


/* ============ 7. Small extras ============ */
$$('.copy-btn').forEach((btn) => {
  btn.addEventListener('click', async () => {
    try {
      await navigator.clipboard.writeText(btn.dataset.copy);
      btn.classList.add('is-copied');
      btn.innerHTML = '<i class="fa-solid fa-check" aria-hidden="true"></i>';
      setTimeout(() => {
        btn.classList.remove('is-copied');
        btn.innerHTML = '<i class="fa-regular fa-copy" aria-hidden="true"></i>';
      }, 1500);
    } catch (e) {
      window.location.href = `mailto:${btn.dataset.copy}`;
    }
  });
});

$('#year').textContent = new Date().getFullYear();
