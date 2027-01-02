/* WebFolio centralized motion: ambient layer, varied reveals, parallax,
   cursor glow, pause offscreen/hidden. Native IO + rAF, no libraries.
   Content is visible without this file; reduced-motion = static. */
(function () {
  'use strict';
  var reduce = window.matchMedia('(prefers-reduced-motion: reduce)').matches;
  var fine = window.matchMedia('(hover: hover) and (pointer: fine)').matches;
  var path = location.pathname;
  var page = /\/security\//.test(path) ? 'security'
    : /contact/.test(path) ? 'contact'
    : /work|showcase/.test(path) ? 'portfolio'
    : /about|careers|process/.test(path) ? 'company'
    : /(^|\/)(index\.html)?$/.test(path) ? 'home' : 'services';
  document.body.setAttribute('data-motion-page', page);
  if (reduce) return;

  /* Ambient continuous background (decorative, aria-hidden) */
  var ambient = document.createElement('div');
  ambient.className = 'motion-ambient';
  ambient.setAttribute('aria-hidden', 'true');
  document.body.appendChild(ambient);
  document.addEventListener('visibilitychange', function () {
    document.body.classList.toggle('mo-hidden', document.hidden);
  });

  /* Pause continuous loops when their section leaves the viewport */
  if ('IntersectionObserver' in window) {
    var loopIO = new IntersectionObserver(function (entries) {
      entries.forEach(function (e) { e.target.classList.toggle('mo-paused', !e.isIntersecting); });
    }, { rootMargin: '60px' });
    document.querySelectorAll('.hero,.page-hero,.sec-hero,.sec-diagram,.marquee,.partner-orbit')
      .forEach(function (el) { loopIO.observe(el); });
  }

  /* Varied scroll reveals for elements the existing reveal system skips */
  if ('IntersectionObserver' in window) {
    var targets = document.querySelectorAll(
      '.industry-card,.sec-step,.step,.panel,.cta-band,.sec-cta,.ticks li,.sec-list li');
    var revealIO = new IntersectionObserver(function (entries) {
      entries.forEach(function (e) {
        if (e.isIntersecting) { e.target.classList.add('mo-in'); revealIO.unobserve(e.target); }
      });
    }, { threshold: 0.12, rootMargin: '0px 0px -6% 0px' });
    targets.forEach(function (el, i) {
      if (el.classList.contains('reveal') || el.classList.contains('sec-reveal')) return;
      el.classList.add('mo-reveal');
      if (el.matches('.panel,.cta-band')) el.classList.add('mo-scale');
      if (el.matches('.ticks li,.sec-list li')) el.classList.add('mo-left');
      el.style.setProperty('--mo-i', i % 5);
      revealIO.observe(el);
    });
    /* Safety: never leave content hidden if IO stalls */
    setTimeout(function () {
      document.querySelectorAll('.mo-reveal:not(.mo-in)').forEach(function (el) {
        var r = el.getBoundingClientRect();
        if (r.top < window.innerHeight) el.classList.add('mo-in');
      });
    }, 2500);
  }

  if (!fine) return; /* cursor/parallax/tilt are desktop-only */

  /* Soft cursor-following glow, lerped in rAF */
  var glow = document.createElement('div');
  glow.className = 'motion-cursor';
  glow.setAttribute('aria-hidden', 'true');
  document.body.appendChild(glow);
  var gx = innerWidth / 2, gy = innerHeight / 2, tx = gx, ty = gy, glowRaf = 0;
  function glowLoop() {
    gx += (tx - gx) * 0.08; gy += (ty - gy) * 0.08;
    glow.style.transform = 'translate3d(' + gx + 'px,' + gy + 'px,0)';
    if (Math.abs(tx - gx) > 0.5 || Math.abs(ty - gy) > 0.5) glowRaf = requestAnimationFrame(glowLoop);
    else glowRaf = 0;
  }
  document.addEventListener('pointermove', function (ev) {
    tx = ev.clientX; ty = ev.clientY; glow.classList.add('on');
    if (!glowRaf) glowRaf = requestAnimationFrame(glowLoop);
  }, { passive: true });
  document.addEventListener('pointerleave', function () { glow.classList.remove('on'); });

  /* Subtle scroll parallax on hero visuals (rAF, transform only) */
  var layers = document.querySelectorAll('.hero .stage,.sec-diagram,.page-hero .wrap');
  if (layers.length) {
    var ticking = false;
    function parallax() {
      ticking = false;
      var y = window.scrollY;
      if (y > innerHeight * 1.2) return;
      layers.forEach(function (el, i) {
        el.style.translate = '0 ' + (y * (0.03 + i * 0.015)).toFixed(1) + 'px';
      });
    }
    addEventListener('scroll', function () {
      if (!ticking) { ticking = true; requestAnimationFrame(parallax); }
    }, { passive: true });
  }

  /* Gentle tilt on security steps / industry cards (polish.js covers app cards) */
  document.querySelectorAll('.industry-card,.sec-step').forEach(function (el) {
    el.addEventListener('pointermove', function (ev) {
      var r = el.getBoundingClientRect();
      var dx = (ev.clientX - r.left) / r.width - .5;
      var dy = (ev.clientY - r.top) / r.height - .5;
      el.style.transform = 'perspective(900px) rotateY(' + (dx * 4) + 'deg) rotateX(' + (-dy * 4) + 'deg) translateY(-5px)';
    });
    el.addEventListener('pointerleave', function () { el.style.transform = ''; });
  });
})();
