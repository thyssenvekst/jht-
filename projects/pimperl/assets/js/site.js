/* W. Pimperl Bad & Design – Verhalten. Ohne Bibliotheken, ohne Tracking. */
(function () {
  'use strict';
  var d = document, reduce = window.matchMedia('(prefers-reduced-motion: reduce)').matches;
  var $ = function (s, c) { return (c || d).querySelector(s); };
  var $$ = function (s, c) { return Array.prototype.slice.call((c || d).querySelectorAll(s)); };

  /* Kopf: Schatten beim Scrollen */
  var head = $('.site-header');
  if (head) {
    var onScroll = function () { head.classList.toggle('is-stuck', head.getBoundingClientRect().top <= 0 && window.scrollY > 10); };
    window.addEventListener('scroll', onScroll, { passive: true }); onScroll();
  }

  /* Aufklappmenüs */
  var drops = $$('[data-drop]');
  function closeDrops(except) {
    drops.forEach(function (b) { if (b !== except) { b.setAttribute('aria-expanded', 'false'); var p = d.getElementById(b.getAttribute('aria-controls')); if (p) p.classList.remove('is-open'); } });
  }
  drops.forEach(function (btn) {
    var panel = d.getElementById(btn.getAttribute('aria-controls')), item = btn.parentNode, t, hoverAt = 0;
    function open() { closeDrops(btn); btn.setAttribute('aria-expanded', 'true'); panel.classList.add('is-open'); }
    function close() { btn.setAttribute('aria-expanded', 'false'); panel.classList.remove('is-open'); }
    btn.addEventListener('click', function () {
      if (btn.getAttribute('aria-expanded') === 'true' && Date.now() - hoverAt < 600) return; /* gerade per Maus geöffnet */
      btn.getAttribute('aria-expanded') === 'true' ? close() : open();
    });
    if (window.matchMedia('(hover: hover)').matches) {
      item.addEventListener('mouseenter', function () { clearTimeout(t); if (btn.getAttribute('aria-expanded') !== 'true') hoverAt = Date.now(); open(); });
      item.addEventListener('mouseleave', function () { t = setTimeout(close, 180); });
    }
    item.addEventListener('focusout', function (e) { if (!item.contains(e.relatedTarget)) close(); });
    item.addEventListener('keydown', function (e) { if (e.key === 'Escape') { close(); btn.focus(); } });
  });
  d.addEventListener('click', function (e) { if (!e.target.closest('.nav__item')) closeDrops(); });

  /* Vollbildmenü */
  var menu = $('#menu'), burger = $('.burger');
  if (menu && burger) {
    var lastFocus;
    var openMenu = function () {
      lastFocus = d.activeElement; menu.classList.add('is-open'); menu.removeAttribute('inert'); menu.setAttribute('aria-hidden', 'false');
      burger.setAttribute('aria-expanded', 'true'); d.body.style.overflow = 'hidden'; setTimeout(function () { $('.menu__close', menu).focus(); }, 50);
    };
    var closeMenu = function () {
      menu.classList.remove('is-open'); menu.setAttribute('inert', ''); menu.setAttribute('aria-hidden', 'true');
      burger.setAttribute('aria-expanded', 'false'); d.body.style.overflow = ''; if (lastFocus) lastFocus.focus();
    };
    burger.addEventListener('click', openMenu);
    $('.menu__close', menu).addEventListener('click', closeMenu);
    menu.addEventListener('keydown', function (e) {
      if (e.key === 'Escape') closeMenu();
      if (e.key === 'Tab') {
        var f = $$('a,button', menu), first = f[0], last = f[f.length - 1];
        if (e.shiftKey && d.activeElement === first) { e.preventDefault(); last.focus(); }
        else if (!e.shiftKey && d.activeElement === last) { e.preventDefault(); first.focus(); }
      }
    });
  }

  /* Bühne: Überblendung mit Punkten und Pause */
  var stage = $('.stage');
  if (stage) {
    var slides = $$('.stage__slide', stage), dots = $$('.dots button', stage), label = $('.stage__label', stage), pp = $('.playpause', stage);
    var i = 0, timer = null, playing = !reduce && slides.length > 1;
    var show = function (n) {
      i = (n + slides.length) % slides.length;
      slides.forEach(function (s, k) { s.classList.toggle('is-active', k === i); s.setAttribute('aria-hidden', k === i ? 'false' : 'true'); });
      dots.forEach(function (b, k) { b.setAttribute('aria-current', k === i ? 'true' : 'false'); });
      if (label) label.textContent = slides[i].getAttribute('data-label') || '';
      var img = $('img', slides[i]); if (img && img.loading === 'lazy') img.loading = 'eager';
    };
    var tick = function () { show(i + 1); };
    var start = function () { stop(); if (playing) timer = setInterval(tick, 7000); };
    var stop = function () { clearInterval(timer); timer = null; };
    var setPP = function () {
      if (!pp) return;
      pp.setAttribute('aria-label', playing ? 'Bildwechsel anhalten' : 'Bildwechsel fortsetzen');
      pp.innerHTML = playing ? '<svg viewBox="0 0 12 12" aria-hidden="true"><rect x="2" y="1" width="2.5" height="10" fill="currentColor"/><rect x="7.5" y="1" width="2.5" height="10" fill="currentColor"/></svg>' : '<svg viewBox="0 0 12 12" aria-hidden="true"><path d="M3 1l8 5-8 5z" fill="currentColor"/></svg>';
    };
    dots.forEach(function (b, k) { b.addEventListener('click', function () { show(k); start(); }); });
    if (pp) pp.addEventListener('click', function () { playing = !playing; setPP(); playing ? start() : stop(); });
    stage.addEventListener('focusin', stop);
    stage.addEventListener('focusout', function () { start(); });
    setPP(); show(0); start();
    d.addEventListener('visibilitychange', function () { d.hidden ? stop() : start(); });
  }

  /* Bildband mit Pfeilen */
  $$('[data-track]').forEach(function (wrap) {
    var track = $('.track', wrap), prev = $('[data-prev]', wrap), next = $('[data-next]', wrap);
    if (!track) return;
    var step = function () { var it = track.children[0]; return it ? it.getBoundingClientRect().width + 18 : 300; };
    var upd = function () {
      if (prev) prev.disabled = track.scrollLeft < 8;
      if (next) next.disabled = track.scrollLeft + track.clientWidth > track.scrollWidth - 8;
    };
    if (prev) prev.addEventListener('click', function () { track.scrollBy({ left: -step(), behavior: reduce ? 'auto' : 'smooth' }); });
    if (next) next.addEventListener('click', function () { track.scrollBy({ left: step(), behavior: reduce ? 'auto' : 'smooth' }); });
    track.addEventListener('scroll', upd, { passive: true }); window.addEventListener('resize', upd); upd();
  });

  /* Kundenstimmen */
  $$('[data-voices]').forEach(function (box) {
    var items = $$('.voice', box), dots = $$('.dots button', box), n = 0;
    var show = function (k) {
      n = (k + items.length) % items.length;
      items.forEach(function (v, j) { v.classList.toggle('is-active', j === n); v.setAttribute('aria-hidden', j === n ? 'false' : 'true'); });
      dots.forEach(function (b, j) { b.setAttribute('aria-current', j === n ? 'true' : 'false'); });
    };
    dots.forEach(function (b, j) { b.addEventListener('click', function () { show(j); }); });
    var p = $('[data-prev]', box), x = $('[data-next]', box);
    if (p) p.addEventListener('click', function () { show(n - 1); });
    if (x) x.addEventListener('click', function () { show(n + 1); });
    show(0);
  });

  /* Galerie-Filter */
  var filters = $$('.filters button');
  if (filters.length) {
    var status = $('#filter-status');
    filters.forEach(function (b) {
      b.addEventListener('click', function () {
        var cat = b.getAttribute('data-filter'), shown = 0;
        filters.forEach(function (o) { o.setAttribute('aria-pressed', o === b ? 'true' : 'false'); });
        $$('.masonry .tile').forEach(function (t) {
          var ok = cat === 'alle' || (t.getAttribute('data-cat') || '').split(' ').indexOf(cat) > -1;
          t.hidden = !ok; if (ok) shown++;
        });
        if (status) status.textContent = shown + ' Bilder angezeigt';
        if (history.replaceState) history.replaceState(null, '', cat === 'alle' ? location.pathname : '#' + cat);
      });
    });
    var h = location.hash.slice(1), f = h && $('.filters button[data-filter="' + h + '"]');
    if (f) f.click();
  }

  /* Bildansicht */
  var lb = $('#lightbox');
  if (lb && typeof lb.showModal === 'function') {
    var lbImg = $('img', lb), lbCap = $('[data-cap]', lb), lbCount = $('[data-count]', lb), list = [], at = 0, opener = null;
    var render = function () {
      var it = list[at]; lbImg.src = it.getAttribute('data-full'); lbImg.alt = it.getAttribute('data-alt') || '';
      lbCap.textContent = it.getAttribute('data-caption') || ''; lbCount.textContent = (at + 1) + ' / ' + list.length;
    };
    d.addEventListener('click', function (e) {
      var t = e.target.closest('[data-full]'); if (!t) return;
      e.preventDefault(); opener = t;
      var g = t.getAttribute('data-group');
      list = $$('[data-full][data-group="' + g + '"]').filter(function (x) { return !x.hidden && !(x.closest('[hidden]')); });
      at = Math.max(0, list.indexOf(t)); render(); lb.showModal();
    });
    $('[data-close]', lb).addEventListener('click', function () { lb.close(); });
    $('[data-lprev]', lb).addEventListener('click', function () { at = (at - 1 + list.length) % list.length; render(); });
    $('[data-lnext]', lb).addEventListener('click', function () { at = (at + 1) % list.length; render(); });
    lb.addEventListener('keydown', function (e) {
      if (e.key === 'ArrowLeft') { at = (at - 1 + list.length) % list.length; render(); }
      if (e.key === 'ArrowRight') { at = (at + 1) % list.length; render(); }
    });
    lb.addEventListener('click', function (e) { if (e.target === lb || e.target.classList.contains('lightbox__in')) lb.close(); });
    lb.addEventListener('close', function () { if (opener) opener.focus(); });
  }

  /* Kontaktformular: Prüfung, Versand über kontakt.php, sonst E-Mail-Programm */
  var form = $('#anfrage');
  if (form) {
    var st = $('#form-status'), btn = $('button[type=submit]', form);
    var q = new URLSearchParams(location.search).get('anliegen');
    if (q && form.nachricht && !form.nachricht.value) form.nachricht.value = 'Anliegen: ' + q.slice(0, 80) + '\n\n';
    var setErr = function (name, msg) {
      var el = form.elements[name], e = $('#err-' + name);
      var nodes = el && el.length && !el.tagName ? Array.prototype.slice.call(el) : [el];
      nodes.forEach(function (n) { if (n && n.setAttribute) n.setAttribute('aria-invalid', msg ? 'true' : 'false'); });
      if (e) { e.textContent = msg || ''; e.classList.toggle('is-on', !!msg); }
    };
    var checkedVal = function (name) { var c = form.querySelector('input[name="' + name + '"]:checked'); return c ? c.value : ''; };
    var validate = function () {
      var errs = [];
      var need = [['name', 'Bitte geben Sie Ihren Namen an.'], ['anschrift', 'Bitte geben Sie die Angebots- bzw. Rechnungsanschrift an.'], ['bauvorhaben', 'Bitte geben Sie die Adresse des Bauvorhabens an (oder „wie oben“).'], ['telefon', 'Bitte geben Sie eine Telefonnummer für Rückfragen an.'], ['nachricht', 'Bitte beschreiben Sie kurz Ihr Anliegen.']];
      need.forEach(function (n) { var v = (form.elements[n[0]].value || '').trim(); setErr(n[0], v ? '' : n[1]); if (!v) errs.push(n[0]); });
      var em = form.email.value.trim(), okm = /^[^\s@]+@[^\s@]+\.[^\s@]{2,}$/.test(em);
      setErr('email', okm ? '' : (em ? 'Diese E-Mail-Adresse scheint unvollständig zu sein.' : 'Bitte geben Sie Ihre E-Mail-Adresse an.')); if (!okm) errs.push('email');
      var rolle = checkedVal('rolle'); setErr('rolle', rolle ? '' : 'Bitte wählen Sie aus, ob Sie Eigentümer/in, Mieter/in oder Verwalter/in sind.'); if (!rolle) errs.push('rolle');
      var ds = form.datenschutz.checked; setErr('datenschutz', ds ? '' : 'Bitte bestätigen Sie den Hinweis zum Datenschutz.'); if (!ds) errs.push('datenschutz');
      return errs;
    };
    var say = function (cls, html, focus) { st.className = 'status is-on ' + cls; st.innerHTML = html; if (focus !== false) st.focus(); };
    var mailto = function () {
      var lines = ['Anrede: ' + checkedVal('anrede'), 'Name: ' + form.name.value, 'Angebots-/Rechnungsanschrift: ' + form.anschrift.value, 'Adresse Bauvorhaben: ' + form.bauvorhaben.value, 'Telefon: ' + form.telefon.value, 'E-Mail: ' + form.email.value, 'Ich bin: ' + checkedVal('rolle'), '', form.nachricht.value];
      return 'mailto:info@pimperl.de?subject=' + encodeURIComponent('Anfrage über pimperl.de – ' + form.name.value) + '&body=' + encodeURIComponent(lines.join('\n'));
    };
    var t0 = Date.now();
    form.addEventListener('submit', function (e) {
      e.preventDefault();
      if (form.ts) form.ts.value = String(Date.now() - t0);
      var errs = validate();
      if (errs.length) { var first = form.elements[errs[0]]; say('is-bad', 'Bitte prüfen Sie die markierten Felder.', false); (first.length && !first.tagName ? first[0] : first).focus(); return; }
      btn.setAttribute('aria-busy', 'true');
      var done = function () { btn.removeAttribute('aria-busy'); };
      var fallback = function () {
        done();
        say('', 'Der direkte Versand ist auf diesem Server nicht verfügbar. <a class="link" href="' + mailto().replace(/"/g, '&quot;') + '">Anfrage im E-Mail-Programm öffnen</a> – Ihre Angaben sind dort bereits eingetragen. Oder rufen Sie uns an: <a class="link" href="tel:+498935654833">089 35 65 48 33</a>.');
      };
      if (location.protocol === 'file:') { fallback(); return; }
      fetch(form.getAttribute('action'), { method: 'POST', body: new FormData(form), headers: { 'Accept': 'application/json' } })
        .then(function (r) { var ct = r.headers.get('content-type') || ''; if (!r.ok || ct.indexOf('json') < 0) throw new Error('kein Versand'); return r.json(); })
        .then(function (j) {
          done();
          if (j && j.ok) { form.reset(); say('is-ok', 'Vielen Dank, Ihre Anfrage ist bei uns angekommen. Wir melden uns – telefonisch erreichen Sie uns vormittags am besten.'); }
          else if (j && j.fields) { Object.keys(j.fields).forEach(function (k) { setErr(k, j.fields[k]); }); say('is-bad', 'Bitte prüfen Sie die markierten Felder.'); }
          else throw new Error('Fehler');
        })
        .catch(fallback);
    });
  }
})();
