/* WebFolio dropdown navigation: hover intent on fine pointers,
   click/tap + keyboard everywhere. One dropdown open at a time. */
(function () {
  'use strict';
  var items = Array.prototype.slice.call(document.querySelectorAll('.nav-item.has-dropdown'));
  if (!items.length) return;
  var fine = matchMedia('(hover:hover) and (pointer:fine)');
  var desktop = matchMedia('(min-width:981px)');
  var openTimer = null, closeTimer = null;

  function setOpen(item, open) {
    item.classList.toggle('open', open);
    var btn = item.querySelector('.nav-trigger');
    if (btn) btn.setAttribute('aria-expanded', open ? 'true' : 'false');
  }
  function closeAll(except) {
    items.forEach(function (it) { if (it !== except) setOpen(it, false); });
  }
  function clearTimers() { clearTimeout(openTimer); clearTimeout(closeTimer); }

  items.forEach(function (item) {
    var btn = item.querySelector('.nav-trigger');
    if (!btn) return;
    item.addEventListener('pointerenter', function () {
      if (!fine.matches || !desktop.matches) return;
      clearTimers();
      openTimer = setTimeout(function () { closeAll(item); setOpen(item, true); }, 110);
    });
    item.addEventListener('pointerleave', function () {
      if (!fine.matches || !desktop.matches) return;
      clearTimers();
      closeTimer = setTimeout(function () { setOpen(item, false); }, 260);
    });
    btn.addEventListener('click', function () {
      var willOpen = !item.classList.contains('open');
      closeAll(item);
      setOpen(item, willOpen);
    });
    item.addEventListener('focusout', function (e) {
      if (!item.contains(e.relatedTarget)) setOpen(item, false);
    });
    item.addEventListener('keydown', function (e) {
      if (e.key === 'Escape') { setOpen(item, false); btn.focus(); }
      if (e.key === 'ArrowDown' && document.activeElement === btn) {
        e.preventDefault(); closeAll(item); setOpen(item, true);
        var first = item.querySelector('.dropdown a');
        if (first) first.focus();
      }
    });
  });

  document.addEventListener('click', function (e) {
    if (!e.target.closest('.nav-item.has-dropdown')) closeAll(null);
  });
  document.addEventListener('keydown', function (e) {
    if (e.key === 'Escape') closeAll(null);
  });
  var onResize = function () { clearTimers(); closeAll(null); };
  if (desktop.addEventListener) desktop.addEventListener('change', onResize);
})();
