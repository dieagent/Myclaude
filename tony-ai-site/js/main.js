/* Ton'y Ai website: menu, rolling hero line, tabs, FAQ, scroll reveal, mascot eyes. No libraries. */
(function () {
  var root = document.documentElement, header = document.querySelector('.site-header');
  var calm = matchMedia('(prefers-reduced-motion: reduce)').matches;
  var wide = matchMedia('(min-width: 1200px)');
  root.classList.add('js');
  var all = function (s, p) { return Array.prototype.slice.call((p || document).querySelectorAll(s)); };

  // Header: glass after scroll; on small screens it hides on the way down and returns on the way up.
  var last = 0;
  function onScroll() {
    var y = window.scrollY;
    header.classList.toggle('is-scrolled', y > 40);
    if (Math.abs(y - last) > 6) { header.classList.toggle('is-away', y > last && y > 200); last = y; }
  }
  addEventListener('scroll', onScroll, { passive: true });
  onScroll();

  // Menus
  var burger = document.querySelector('.burger');
  function menu(open) { header.classList.toggle('is-menu', open); burger.setAttribute('aria-expanded', open); }
  function panel(li, open) { li.classList.toggle('is-open', open); li.querySelector('button').setAttribute('aria-expanded', open); }
  burger.addEventListener('click', function () { menu(!header.classList.contains('is-menu')); });
  all('.has-panel').forEach(function (li) {
    li.querySelector('button').addEventListener('click', function (e) {
      // With a mouse the panel is already open from hovering.
      if (wide.matches && e.detail && matchMedia('(hover: hover)').matches) return;
      panel(li, !li.classList.contains('is-open'));
    });
    li.addEventListener('pointerenter', function (e) { if (wide.matches && e.pointerType === 'mouse') panel(li, true); });
    li.addEventListener('pointerleave', function (e) { if (wide.matches && e.pointerType === 'mouse') panel(li, false); });
    li.addEventListener('focusout', function (e) { if (wide.matches && !li.contains(e.relatedTarget)) panel(li, false); });
  });
  function closeAll() { menu(false); all('.has-panel.is-open').forEach(function (li) { panel(li, false); }); }
  document.addEventListener('keydown', function (e) { if (e.key === 'Escape') closeAll(); });
  document.addEventListener('click', function (e) { if (!e.target.closest('.site-header')) closeAll(); });

  // Rolling line in the hero
  var roll = document.querySelector('.hero__roll'), items = roll ? all('li', roll) : [], at = 0;
  function fit() { if (roll) roll.style.width = Math.ceil(items[at].offsetWidth + 8) + 'px'; }
  if (document.fonts) document.fonts.ready.then(fit);
  fit();
  addEventListener('resize', fit);
  if (roll && !calm) setInterval(function () {
    if (document.hidden) return;
    at++;
    var step = items[0].offsetHeight;
    items.forEach(function (li) {
      li.animate([{ transform: 'translateY(' + -(at - 1) * step + 'px) skewX(-9deg)' }, { transform: 'translateY(' + -at * step + 'px) skewX(-9deg)' }],
        { duration: 550, easing: 'cubic-bezier(.65,0,.35,1)', fill: 'forwards' });
    });
    fit();
    if (at === items.length - 1) at = 0; // the last line repeats the first, so the loop is seamless
  }, 2200);

  // Use-case tabs
  var tabs = all('.tab[role=tab]');
  function pick(i, focus) {
    tabs.forEach(function (t, n) {
      t.setAttribute('aria-selected', n === i);
      t.tabIndex = n === i ? 0 : -1;
      document.getElementById('pane-' + n).hidden = n !== i;
    });
    var box = tabs[i].parentNode;
    box.scrollTo({ left: tabs[i].offsetLeft - (box.clientWidth - tabs[i].offsetWidth) / 2, behavior: calm ? 'auto' : 'smooth' });
    if (focus) tabs[i].focus({ preventScroll: true });
  }
  tabs.forEach(function (t, i) {
    t.addEventListener('click', function () { pick(i); });
    t.addEventListener('keydown', function (e) {
      var to = { ArrowRight: i + 1, ArrowLeft: i - 1, Home: 0, End: tabs.length - 1 }[e.key];
      if (to === undefined) return;
      e.preventDefault();
      pick((to + tabs.length) % tabs.length, true);
    });
  });
  all('a[href^="#"]').forEach(function (a) {
    a.addEventListener('click', closeAll);
  });

  // FAQ
  all('.faq button').forEach(function (b) {
    var box = document.getElementById(b.getAttribute('aria-controls'));
    b.addEventListener('click', function () {
      var open = b.getAttribute('aria-expanded') !== 'true';
      b.setAttribute('aria-expanded', open);
      box.style.height = box.scrollHeight + 'px';
      box.classList.toggle('is-open', open);
      if (!open) { box.offsetHeight; box.style.height = '0px'; }
    });
    box.addEventListener('transitionend', function (e) { if (e.propertyName === 'height' && box.classList.contains('is-open')) box.style.height = 'auto'; });
  });

  // Footer: the rest of the comparison links
  all('.foot-btn').forEach(function (b) {
    var list = document.getElementById('foot-more');
    b.addEventListener('click', function () {
      var open = list.classList.toggle('is-open');
      b.setAttribute('aria-expanded', open);
      b.firstElementChild.textContent = open ? b.dataset.less : b.dataset.more;
    });
  });

  // Sections rise in; chat pictures play message by message
  all('.scene, .scene2, .talk, .chat__in').forEach(function (s) { all('.pop', s).forEach(function (p, n) { p.style.setProperty('--n', n); }); });
  if (calm || !('IntersectionObserver' in window)) { all('.art').forEach(function (a) { a.classList.add('play'); }); }
  else {
    var rise = new IntersectionObserver(function (list) {
      list.forEach(function (e) { if (e.isIntersecting || e.boundingClientRect.top < 0) { e.target.classList.remove('is-waiting'); rise.unobserve(e.target); } });
    }, { rootMargin: '0px 0px -10% 0px' });
    all('.rise').forEach(function (el) { if (el.getBoundingClientRect().top > innerHeight) el.classList.add('is-waiting'); rise.observe(el); });
    var play = new IntersectionObserver(function (list) {
      list.forEach(function (e) { if (e.isIntersecting) { e.target.classList.add('play'); play.unobserve(e.target); } });
    }, { threshold: .3 });
    all('.art').forEach(function (a) { play.observe(a); });
  }

  // Category buttons and search (solutions, features, guides)
  all('[data-filterable]').forEach(function (box) {
    var cards = all('[data-cat]', box), cat = '', field = box.querySelector('input[type=search]'), none = box.querySelector('.catalog__none');
    function show() {
      var q = field ? field.value.trim().toLowerCase() : '', n = 0;
      cards.forEach(function (c) { var hit = (!cat || c.dataset.cat === cat) && (!q || c.textContent.toLowerCase().indexOf(q) > -1); c.hidden = !hit; if (hit) n++; });
      if (none) none.hidden = n > 0;
    }
    all('[data-filter]', box).forEach(function (b, i, list) {
      b.addEventListener('click', function () { cat = b.dataset.filter; list.forEach(function (o) { o.setAttribute('aria-pressed', o === b); }); show(); });
    });
    if (field) field.addEventListener('input', show);
  });

  // Example chats with previous and next
  all('.story').forEach(function (box) {
    var slides = all('.story__slide', box), bars = all('.story__bars i', box), count = box.querySelector('.story__count'), b = all('button', box), now = 0;
    function go(n) {
      now = (n + slides.length) % slides.length;
      slides.forEach(function (s, i) { s.hidden = i !== now; });
      bars.forEach(function (s, i) { s.classList.toggle('is-on', i <= now); });
      count.textContent = now + 1 + '/' + slides.length;
    }
    b[0].addEventListener('click', function () { go(now - 1); });
    b[1].addEventListener('click', function () { go(now + 1); });
    go(0);
  });

  // Prompt cards: arrows move the row by one card
  all('.arrows').forEach(function (box) {
    var row = box.parentNode.querySelector('.prompts'), b = all('button', box);
    function move(d) { row.scrollBy({ left: d * (row.firstElementChild.offsetWidth + 16), behavior: calm ? 'auto' : 'smooth' }); }
    function state() { b[0].disabled = row.scrollLeft < 4; b[1].disabled = row.scrollLeft + row.clientWidth > row.scrollWidth - 4; box.hidden = b[0].disabled && b[1].disabled; }
    b[0].addEventListener('click', function () { move(-1); });
    b[1].addEventListener('click', function () { move(1); });
    row.addEventListener('scroll', state, { passive: true });
    addEventListener('resize', state);
    state();
  });

  // Steps fill in while you scroll; the contents list follows the article
  var marks = all('.steps__list li'), heads = all('.prose h2[id], .prose h3[id]'), toc = all('.toc a');
  if (marks.length || toc.length) {
    var follow = function () {
      marks.forEach(function (li) { li.classList.toggle('is-on', calm || li.getBoundingClientRect().top < innerHeight * .62); });
      var on = heads.length ? heads[0].id : '';
      heads.forEach(function (h) { if (h.getBoundingClientRect().top < 160) on = h.id; });
      toc.forEach(function (a) { a.classList.toggle('is-on', a.hash === '#' + on); });
    };
    addEventListener('scroll', follow, { passive: true });
    follow();
  }

  // The logo star looks at the cursor and blinks
  var mark = document.querySelector('.mark_live'), eyes = mark && mark.querySelector('.mark__eyes');
  if (eyes && !calm) {
    addEventListener('pointermove', function (e) {
      var r = mark.getBoundingClientRect(), x = e.clientX - r.left - r.width / 2, y = e.clientY - r.top - r.height / 2, d = Math.hypot(x, y) || 1, k = Math.min(1, d / 200) * 26;
      eyes.setAttribute('transform', 'translate(' + (x / d * k).toFixed(1) + ' ' + (y / d * k).toFixed(1) + ')');
    }, { passive: true });
    var open = all('ellipse', eyes).map(function (el) { return el.getAttribute('ry'); });
    setInterval(function () {
      all('ellipse', eyes).forEach(function (el, i) { el.setAttribute('ry', 4); setTimeout(function () { el.setAttribute('ry', open[i]); }, 130); });
    }, 4200);
  }
})();
