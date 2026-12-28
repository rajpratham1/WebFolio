/* WebFolio animation layer (preview) — motion only, no content change. */
(function () {
  'use strict';
  var reduce = window.matchMedia('(prefers-reduced-motion: reduce)').matches;

  /* ── Typing effect: types/deletes the hero's existing highlighted word ── */
  var heroWord = null; /* v2 rotating typing below replaces this */
  if (heroWord && !reduce) {
    var word = heroWord.textContent.trim();
    if (word) {
      heroWord.classList.add('typing-word');
      heroWord.setAttribute('aria-label', word);
      var i = word.length, deleting = true;
      (function tick() {
        heroWord.textContent = word.slice(0, i) || '\u00a0';
        var wait;
        if (deleting) {
          i--;
          wait = 55;
          if (i <= 0) { deleting = false; wait = 350; }
        } else {
          i++;
          wait = 95;
          if (i >= word.length) { deleting = true; wait = 2600; }
        }
        setTimeout(tick, wait);
      })();
    }
  }

  /* ── Staggered scroll fade-up reveal ── */
  var targets = document.querySelectorAll(
    'section .card, section .industry-card, section .tech-chip, .hero-stats > *, ' +
    'section h2, .price-card, .faq-item, .partner-card, .trust-group'
  );
  if (!reduce && 'IntersectionObserver' in window) {
    var io = new IntersectionObserver(function (entries) {
      entries.forEach(function (e) {
        if (e.isIntersecting) {
          e.target.classList.add('wf-in');
          io.unobserve(e.target);
        }
      });
    }, { threshold: 0.12, rootMargin: '0px 0px -40px 0px' });
    targets.forEach(function (el, idx) {
      if (el.classList.contains('reveal')) return; /* existing reveal untouched */
      el.classList.add('wf-reveal');
      el.style.setProperty('--wf-delay', ((idx % 6) * 90) + 'ms');
      io.observe(el);
    });
  }

  /* ── Animated progress bars (hero stats + section headings) ── */
  var bars = document.querySelectorAll('.hero-stats > *, section h2');
  if (!reduce && 'IntersectionObserver' in window) {
    var bio = new IntersectionObserver(function (entries) {
      entries.forEach(function (e) {
        if (e.isIntersecting) { e.target.classList.add('wf-in'); bio.unobserve(e.target); }
      });
    }, { threshold: 0.4 });
    bars.forEach(function (el) { el.classList.add('wf-bar'); bio.observe(el); });
  } else {
    bars.forEach(function (el) { el.classList.add('wf-bar', 'wf-in'); });
  }

  /* ── Hover sweep on cards ── */
  document.querySelectorAll('.card, .price-card, .industry-card, .partner-card')
    .forEach(function (el) { el.classList.add('wf-sweep'); });

  /* ── Back to top (smooth scroll) ── */
  var top = document.createElement('button');
  top.className = 'wf-top';
  top.type = 'button';
  top.setAttribute('aria-label', 'Back to top');
  top.textContent = '\u2191';
  document.body.appendChild(top);
  var ticking = false;
  addEventListener('scroll', function () {
    if (ticking) return;
    ticking = true;
    requestAnimationFrame(function () {
      top.classList.toggle('show', scrollY > 600);
      ticking = false;
    });
  }, { passive: true });
  top.addEventListener('click', function () {
    scrollTo({ top: 0, behavior: reduce ? 'auto' : 'smooth' });
  });
})();

/* v2 additions */
(function(){
  'use strict';
  if (window.matchMedia('(prefers-reduced-motion: reduce)').matches) return;
  /* Scroll progress bar */
  var bar=document.createElement('div');bar.className='wf-progress';document.body.appendChild(bar);
  var tick=false;
  function upd(){var h=document.documentElement;var max=h.scrollHeight-innerHeight;bar.style.transform='scaleX('+(max>0?Math.min(1,scrollY/max):0)+')';tick=false;}
  addEventListener('scroll',function(){if(!tick){tick=true;requestAnimationFrame(upd);}},{passive:true});upd();
  /* Rotating typing words in hero (template style) */
  var el=document.querySelector('.hero h1 .grad, h1 .grad');
  if(el){el.classList.add('typing-word');
    var words=['premium','modern','fast','trusted'];var wi=0;
    setInterval(function(){
      wi=(wi+1)%words.length;var w=words[wi];var i=el.textContent.trim().length;
      var del=setInterval(function(){i--;el.textContent=el.textContent.slice(0,i)||'\u00a0';
        if(i<=0){clearInterval(del);var j=0;var type=setInterval(function(){j++;el.textContent=w.slice(0,j);if(j>=w.length)clearInterval(type);},80);}},40);
    },3400);
  }
})();
