/* WebFolio Security: theme, nav, reveal, inquiry form (reuses WebFolio Web3Forms endpoint). */
(function () {
  'use strict';
  var root = document.documentElement;
  try {
    var saved = localStorage.getItem('webfolio-theme');
    if (saved) root.setAttribute('data-theme', saved);
  } catch (e) {}
  var toggle = document.querySelector('.theme-toggle');
  if (toggle) toggle.addEventListener('click', function () {
    var next = root.getAttribute('data-theme') === 'light' ? 'dark' : 'light';
    root.setAttribute('data-theme', next);
    try { localStorage.setItem('webfolio-theme', next); } catch (e) {}
  });
  var navBtn = document.querySelector('.nav-toggle');
  var nav = document.getElementById('navLinks');
  if (navBtn && nav) navBtn.addEventListener('click', function () {
    var open = nav.classList.toggle('open');
    navBtn.setAttribute('aria-expanded', open ? 'true' : 'false');
  });
  var year = document.querySelector('[data-year]');
  if (year) year.textContent = new Date().getFullYear();
  if ('IntersectionObserver' in window && !matchMedia('(prefers-reduced-motion: reduce)').matches) {
    var io = new IntersectionObserver(function (es) {
      es.forEach(function (e) { if (e.isIntersecting) { e.target.classList.add('in'); io.unobserve(e.target); } });
    }, { threshold: 0.08 });
    document.querySelectorAll('.sec-reveal').forEach(function (el) { io.observe(el); });
  } else {
    document.querySelectorAll('.sec-reveal').forEach(function (el) { el.classList.add('in'); });
  }

  var form = document.getElementById('securityForm');
  if (!form) return;
  var status = document.getElementById('secFormStatus');
  var btn = form.querySelector('button[type="submit"]');
  var lastSent = 0;
  function say(msg, cls) { status.textContent = msg; status.className = 'status ' + (cls || ''); }
  form.addEventListener('submit', function (e) {
    e.preventDefault();
    if (Date.now() - lastSent < 30000) { say('Please wait a few seconds before sending again.', 'err'); return; }
    var bad = Array.prototype.filter.call(form.elements, function (f) { return f.willValidate && !f.checkValidity(); });
    bad.forEach(function (f) { f.setAttribute('aria-invalid', 'true'); });
    if (bad.length) { bad[0].focus(); say('Please complete the highlighted fields.', 'err'); return; }
    var data = Object.fromEntries(new FormData(form));
    if (data._honey) { say('Thank you — your inquiry has been received.', 'ok'); return; }
    var clean = function (v, max) { return String(v || '').replace(/[\r\n]+/g, ' ').slice(0, max).trim(); };
    var service = clean(data.service, 80);
    btn.disabled = true; btn.textContent = 'Sending…';
    say('Sending your inquiry…', '');
    fetch('https://api.web3forms.com/submit', {
      method: 'POST',
      headers: { 'Content-Type': 'application/json', Accept: 'application/json' },
      body: JSON.stringify({
        access_key: form.getAttribute('data-access-key'),
        subject: '[WebFolio Security] New Business Inquiry — ' + service,
        from_name: 'WebFolio Security',
        replyto: clean(data.email, 254),
        source: 'WebFolio Security',
        inquiry_category: 'Security services',
        name: clean(data.name, 120),
        email: clean(data.email, 254),
        company: clean(data.company, 160),
        company_website: clean(data.company_website, 300),
        service: service,
        engagement_type: clean(data.engagement_type, 80),
        preferred_contact: clean(data.preferred_contact, 40),
        originating_page: location.href,
        submitted_at: new Date().toISOString(),
        message: String(data.message || '').slice(0, 5000)
      })
    }).then(function (r) { return r.json().catch(function () { return null; }); })
      .then(function (res) {
        if (res && res.success) {
          lastSent = Date.now();
          form.reset();
          say('Thank you — your inquiry was submitted. We will reply to your business email.', 'ok');
        } else {
          say('Sending failed. Please email webfolio.page1@gmail.com instead — your details were not submitted.', 'err');
        }
      }).catch(function () {
        say('Network error. Please email webfolio.page1@gmail.com instead — your details were not submitted.', 'err');
      }).finally(function () { btn.disabled = false; btn.textContent = 'Request a Security Consultation'; });
  });
})();
