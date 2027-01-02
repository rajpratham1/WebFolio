/* Final polish motion: pause offscreen loops, desktop spotlight/tilt/magnetic.
   Transform/opacity only; disabled for touch and reduced-motion. */
(function () {
  'use strict';
  var reduce = window.matchMedia('(prefers-reduced-motion: reduce)').matches;
  var fine = window.matchMedia('(hover: hover) and (pointer: fine)').matches;

  /* Pause continuous animations when their section is offscreen */
  if (!reduce && 'IntersectionObserver' in window) {
    var loops = document.querySelectorAll('.marquee,.partner-orbit,.hero,.sec-hero,.sec-diagram,.float-a,.float-b');
    var io = new IntersectionObserver(function (entries) {
      entries.forEach(function (e) { e.target.classList.toggle('anim-paused', !e.isIntersecting); });
    }, { rootMargin: '80px' });
    loops.forEach(function (el) { io.observe(el); });
  }

  if (reduce || !fine) return;

  /* Cursor spotlight position on cards (rAF-throttled) */
  var raf = 0, pending = null;
  document.addEventListener('pointermove', function (ev) {
    var card = ev.target.closest && ev.target.closest('.card');
    if (!card) return;
    pending = { card: card, x: ev.clientX, y: ev.clientY };
    if (!raf) raf = requestAnimationFrame(function () {
      raf = 0;
      if (!pending) return;
      var r = pending.card.getBoundingClientRect();
      pending.card.style.setProperty('--mx', ((pending.x - r.left) / r.width * 100) + '%');
      pending.card.style.setProperty('--my', ((pending.y - r.top) / r.height * 100) + '%');
      pending = null;
    });
  }, { passive: true });

  /* Subtle 3D tilt on selected desktop cards only */
  document.querySelectorAll('.app-card,.partner-side').forEach(function (el) {
    el.addEventListener('pointermove', function (ev) {
      var r = el.getBoundingClientRect();
      var dx = (ev.clientX - r.left) / r.width - .5;
      var dy = (ev.clientY - r.top) / r.height - .5;
      el.style.transform = 'perspective(900px) rotateY(' + (dx * 5) + 'deg) rotateX(' + (-dy * 5) + 'deg) translateY(-4px)';
    });
    el.addEventListener('pointerleave', function () { el.style.transform = ''; });
  });

  /* Magnetic pull on hero primary CTA (max 6px, click unaffected) */
  document.querySelectorAll('.hero .btn-row .btn:first-child,.sec-hero .btn-row .btn:first-child').forEach(function (btn) {
    btn.addEventListener('pointermove', function (ev) {
      var r = btn.getBoundingClientRect();
      var dx = (ev.clientX - (r.left + r.width / 2)) / r.width;
      var dy = (ev.clientY - (r.top + r.height / 2)) / r.height;
      btn.style.transform = 'translate(' + (dx * 6) + 'px,' + (dy * 4) + 'px)';
    });
    btn.addEventListener('pointerleave', function () { btn.style.transform = ''; });
  });
})();
