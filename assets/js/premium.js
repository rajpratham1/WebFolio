/* WebFolio Premium UI layer (preview) — cursor glow, hero parallax, magnetic buttons.
   Enhancement only; existing main.js behaviour (reveal, counters, tilt) untouched. */
(function () {
  'use strict';
  var reduce = window.matchMedia('(prefers-reduced-motion: reduce)').matches;
  var fine = window.matchMedia('(hover: hover) and (pointer: fine)').matches;
  if (reduce || !fine) return;

  /* ── Cursor glow orb with smooth lerp follow ── */
  var glow = document.createElement('div');
  glow.className = 'cursor-glow';
  glow.setAttribute('aria-hidden', 'true');
  document.body.appendChild(glow);

  var tx = innerWidth / 2, ty = innerHeight / 3, gx = tx, gy = ty, raf = null;
  function loop() {
    gx += (tx - gx) * 0.08;
    gy += (ty - gy) * 0.08;
    glow.style.transform = 'translate(' + (gx - 260) + 'px,' + (gy - 260) + 'px)';
    if (Math.abs(tx - gx) > 0.4 || Math.abs(ty - gy) > 0.4) {
      raf = requestAnimationFrame(loop);
    } else { raf = null; }
  }
  addEventListener('pointermove', function (e) {
    tx = e.clientX; ty = e.clientY;
    glow.classList.add('on');
    if (!raf) raf = requestAnimationFrame(loop);
  }, { passive: true });
  document.documentElement.addEventListener('pointerleave', function () {
    glow.classList.remove('on');
  });

  /* ── Hero stage parallax: browser / phone / chips drift at different depths ── */
  var hero = document.querySelector('.hero');
  var layers = [];
  if (hero) {
    var defs = [
      ['.browser', 7, 5], ['.phone', -13, -9],
      ['.chip-float.c1', -20, -14], ['.chip-float.c2', 16, 11]
    ];
    defs.forEach(function (d) {
      var el = hero.querySelector(d[0]);
      if (el) layers.push({ el: el, dx: d[1], dy: d[2] });
    });
  }
  if (hero && layers.length) {
    var px = 0, py = 0, cx = 0, cy = 0, pRaf = null, hovering = false;
    function pLoop() {
      cx += (px - cx) * 0.06;
      cy += (py - cy) * 0.06;
      layers.forEach(function (l) {
        l.el.style.translate = (cx * l.dx).toFixed(1) + 'px ' + (cy * l.dy).toFixed(1) + 'px';
      });
      if (hovering || Math.abs(px - cx) > 0.002 || Math.abs(py - cy) > 0.002) {
        pRaf = requestAnimationFrame(pLoop);
      } else { pRaf = null; }
    }
    hero.addEventListener('pointermove', function (e) {
      var r = hero.getBoundingClientRect();
      px = ((e.clientX - r.left) / r.width - 0.5) * 2;
      py = ((e.clientY - r.top) / r.height - 0.5) * 2;
      hovering = true;
      if (!pRaf) pRaf = requestAnimationFrame(pLoop);
    }, { passive: true });
    hero.addEventListener('pointerleave', function () {
      px = 0; py = 0; hovering = false;
      if (!pRaf) pRaf = requestAnimationFrame(pLoop);
    });
  }

  /* ── Magnetic primary buttons (subtle) ── */
  document.querySelectorAll('.btn:not(.ghost)').forEach(function (btn) {
    btn.addEventListener('pointermove', function (e) {
      var r = btn.getBoundingClientRect();
      var x = (e.clientX - r.left - r.width / 2) * 0.14;
      var y = (e.clientY - r.top - r.height / 2) * 0.22;
      btn.style.translate = x.toFixed(1) + 'px ' + y.toFixed(1) + 'px';
    }, { passive: true });
    btn.addEventListener('pointerleave', function () { btn.style.translate = ''; });
  });
})();

/* ── Floating WhatsApp button: open predefined chat options ── */
(function () {
  'use strict';
  var root = document.querySelector('[data-wa-float]');
  if (!root) return;
  var btn = root.querySelector('[data-wa-toggle]');
  var panel = root.querySelector('.wa-panel');
  var closeBtn = root.querySelector('[data-wa-close]');
  if (!btn || !panel) return;
  function setOpen(open) {
    panel.hidden = !open;
    btn.setAttribute('aria-expanded', open ? 'true' : 'false');
    if (open && closeBtn) closeBtn.focus();
  }
  btn.addEventListener('click', function (e) {
    e.preventDefault();
    setOpen(panel.hidden);
  });
  if (closeBtn) closeBtn.addEventListener('click', function () { setOpen(false); btn.focus(); });
  document.addEventListener('click', function (e) {
    if (!panel.hidden && !root.contains(e.target)) setOpen(false);
  });
  document.addEventListener('keydown', function (e) {
    if (e.key === 'Escape' && !panel.hidden) { setOpen(false); btn.focus(); }
  });
})();
