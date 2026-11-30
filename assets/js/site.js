/* John-Henry Thyssen – Verhalten
   Ohne JavaScript ist alles sichtbar und bedienbar. Bewegung nur bei
   prefers-reduced-motion: no-preference; Cursor nur bei Maus/Trackpad. */
(function () {
  "use strict";
  window.JHT = true;
  var doc = document.documentElement;
  var hasGsap = typeof window.gsap !== "undefined" && typeof window.ScrollTrigger !== "undefined";
  var motionOK = window.matchMedia("(prefers-reduced-motion: no-preference)").matches;
  var finePointer = window.matchMedia("(hover: hover) and (pointer: fine)").matches;
  var store = {
    get: function (k) { try { return sessionStorage.getItem(k); } catch (e) { return null; } },
    set: function (k, v) { try { sessionStorage.setItem(k, v); } catch (e) {} },
    del: function (k) { try { sessionStorage.removeItem(k); } catch (e) {} }
  };
  var $ = function (s, c) { return (c || document).querySelector(s); };
  var $$ = function (s, c) { return Array.prototype.slice.call((c || document).querySelectorAll(s)); };

  if (!hasGsap || !motionOK) {
    doc.classList.remove("motion", "intro-on", "pt-in");
    doc.classList.add("no-motion-words");
  }
  if (hasGsap) gsap.registerPlugin(ScrollTrigger);

  /* ---------------- Kopfzeile ---------------- */
  var hd = $(".hd");
  function onScroll() { if (hd) hd.classList.toggle("is-compact", window.scrollY > 24); }
  window.addEventListener("scroll", onScroll, { passive: true });
  onScroll();

  // Kopfzeile über dunklen Flächen hell schalten
  var darkZones = $$("[data-header='dark']");
  function headerTheme() {
    if (!hd) return;
    var y = hd.offsetHeight / 2, dark = false;
    for (var i = 0; i < darkZones.length; i++) {
      var r = darkZones[i].getBoundingClientRect();
      if (r.top <= y && r.bottom >= y) { dark = true; break; }
    }
    hd.classList.toggle("is-dark", dark);
  }
  if (darkZones.length) {
    window.addEventListener("scroll", headerTheme, { passive: true });
    window.addEventListener("resize", headerTheme);
    headerTheme();
  }

  // Mobiles Menü
  var mbtn = $(".menu-btn"), mnav = $("#mnav");
  if (mbtn && mnav) {
    var lastFocus = null;
    var setMenu = function (open) {
      mbtn.setAttribute("aria-expanded", String(open));
      mbtn.querySelector(".menu-btn__t").textContent = open ? "Schließen" : "Menü";
      mnav.classList.toggle("is-open", open);
      hd.classList.toggle("menu-open", open);
      document.body.style.overflow = open ? "hidden" : "";
      if (open) {
        lastFocus = document.activeElement;
        mnav.removeAttribute("inert");
        setTimeout(function () { var a = mnav.querySelector("a"); if (a) a.focus(); }, 60);
        if (hasGsap && motionOK) gsap.fromTo($$("li", mnav), { yPercent: 60, opacity: 0 }, { yPercent: 0, opacity: 1, duration: .9, ease: "expo.out", stagger: .05, delay: .22 });
      } else {
        mnav.setAttribute("inert", "");
        if (lastFocus) lastFocus.focus();
      }
    };
    mnav.setAttribute("inert", "");
    mbtn.addEventListener("click", function () { setMenu(mbtn.getAttribute("aria-expanded") !== "true"); });
    document.addEventListener("keydown", function (e) { if (e.key === "Escape" && mbtn.getAttribute("aria-expanded") === "true") setMenu(false); });
    window.addEventListener("resize", function () { if (window.innerWidth > 860 && mbtn.getAttribute("aria-expanded") === "true") setMenu(false); });
  }

  /* ---------------- Name: Breite ins Raster einpassen ---------------- */
  // Jede Zeile bekommt die Schriftbreite (font-stretch 62–125 %), mit der sie die Zeilenbreite füllt.
  var nameEl = $(".name");
  function fitLine(el, target) {
    var lo = 62, hi = 125, chars = el.querySelectorAll(".ch");
    if (!chars.length) return;
    el.style.justifyContent = "flex-start";
    var width = function () { return chars[chars.length - 1].getBoundingClientRect().right - chars[0].getBoundingClientRect().left; };
    for (var i = 0; i < 9; i++) {
      var mid = (lo + hi) / 2;
      el.style.fontStretch = mid + "%";
      if (width() > target) hi = mid; else lo = mid;
    }
    el.style.fontStretch = lo + "%";
    el.style.justifyContent = "";
  }
  function fitName() {
    if (!nameEl) return;
    var mobile = window.matchMedia("(max-width: 760px), (orientation: portrait) and (max-width: 1100px)").matches;
    var lines = mobile ? $$(".ng, .nl-2", nameEl) : $$(".nl", nameEl);
    $$(".ng, .nl", nameEl).forEach(function (l) { l.style.fontStretch = ""; });
    var full = nameEl.getBoundingClientRect().width;
    lines.forEach(function (l) { fitLine(l, full * (mobile ? .97 : .955)); });
  }
  if (nameEl) {
    var fitT;
    var fontReady = document.fonts && document.fonts.load ? document.fonts.load('760 100px "Archivo"', "JHT") : Promise.resolve();
    fontReady.then(fitName, fitName);
    window.addEventListener("load", fitName);
    if (document.fonts && document.fonts.addEventListener) document.fonts.addEventListener("loadingdone", fitName);
    if (window.ResizeObserver) new ResizeObserver(function () { clearTimeout(fitT); fitT = setTimeout(fitName, 60); }).observe(nameEl);
    window.addEventListener("resize", function () { clearTimeout(fitT); fitT = setTimeout(fitName, 120); });
  }

  /* ---------------- Cursor ---------------- */
  var cursor = null;
  if (finePointer) {
    cursor = document.createElement("div");
    cursor.className = "cursor";
    cursor.setAttribute("aria-hidden", "true");
    cursor.innerHTML = '<span class="cursor__dot"><span class="cursor__label"></span></span>';
    document.body.appendChild(cursor);
    doc.classList.add("has-cursor");
    var label = cursor.querySelector(".cursor__label");
    var cx = -100, cy = -100, tx = -100, ty = -100, raf = null;
    var lerp = motionOK ? .22 : 1;
    var tick = function () {
      cx += (tx - cx) * lerp; cy += (ty - cy) * lerp;
      cursor.style.transform = "translate3d(" + cx + "px," + cy + "px,0)";
      raf = (Math.abs(tx - cx) > .1 || Math.abs(ty - cy) > .1) ? requestAnimationFrame(tick) : null;
    };
    var setState = function (s, txt) {
      if (cursor.dataset.state !== s) cursor.dataset.state = s;
      if (txt !== undefined && label.textContent !== txt) label.textContent = txt;
    };
    document.addEventListener("pointermove", function (e) {
      if (e.pointerType && e.pointerType !== "mouse" && e.pointerType !== "pen") return;
      tx = e.clientX; ty = e.clientY;
      if (!cursor.classList.contains("is-on")) { cx = tx; cy = ty; cursor.classList.add("is-on"); }
      if (!raf) raf = requestAnimationFrame(tick);
      var t = e.target.closest ? e.target : null;
      if (!t) return;
      var c = t.closest("[data-cursor]");
      if (c) { cursor.classList.toggle("is-light", !!c.closest(".dark, .next, .ft")); setState(c.dataset.cursor, c.dataset.cursorLabel || (c.dataset.cursor === "open" ? "Open" : "View")); return; }
      if (t.closest("input, textarea, select, [contenteditable]")) { setState("text"); return; }
      if (t.closest("a, button, label, summary, [role='button']")) { setState("link"); return; }
      if (t.closest("p, li, dd, dt, blockquote")) { setState("text"); return; }
      setState("default");
    }, { passive: true });
    document.addEventListener("pointerdown", function () { cursor.classList.add("is-down"); });
    document.addEventListener("pointerup", function () { cursor.classList.remove("is-down"); });
    document.documentElement.addEventListener("mouseleave", function () { cursor.classList.remove("is-on"); });
    document.addEventListener("visibilitychange", function () { if (document.hidden) cursor.classList.remove("is-on"); });
  }

  /* ---------------- Formular (Platzhalter, kein Versand) ---------------- */
  var form = $("#anfrage");
  if (form) {
    form.addEventListener("submit", function (e) {
      e.preventDefault();
      var firstBad = null;
      $$("[data-required]", form).forEach(function (field) {
        var input = field.querySelector("input, textarea");
        var err = field.querySelector(".err");
        var v = (input.value || "").trim();
        var msg = "";
        if (!v) msg = field.dataset.required;
        else if (input.type === "email" && !/^[^\s@]+@[^\s@]+\.[^\s@]{2,}$/.test(v)) msg = "Bitte eine gültige E-Mail-Adresse angeben.";
        field.classList.toggle("is-invalid", !!msg);
        input.setAttribute("aria-invalid", msg ? "true" : "false");
        err.textContent = msg;
        if (msg && !firstBad) firstBad = input;
      });
      var status = $("#form-status");
      if (firstBad) { status.hidden = true; firstBad.focus(); return; }
      // Kein Server: E-Mail-Programm mit vorausgefüllter Nachricht öffnen
      var val = function (id) { return ($(id).value || "").trim(); };
      var body = "Name: " + val("#f-name") + "\nE-Mail: " + val("#f-mail") + "\n\n" + val("#f-msg");
      window.location.href = "mailto:info@jht-webdesign.com?subject=" + encodeURIComponent("Website-Anfrage über jht-webdesign.com") + "&body=" + encodeURIComponent(body);
      status.hidden = false;
      status.textContent = "Ihr E-Mail-Programm wird geöffnet. Bitte senden Sie die vorbereitete Nachricht dort ab. Falls sich nichts öffnet, schreiben Sie direkt an info@jht-webdesign.com.";
    });
  }

  /* ---------------- Ab hier: nur mit GSAP und erlaubter Bewegung ---------------- */
  if (!hasGsap || !motionOK) {
    $$(".pt").forEach(function (p) { p.style.display = "none"; });
    return;
  }

  /* Seitenübergang */
  var pt = $(".pt"), ptLabel = $(".pt__label");
  var names = { "": "Home", work: "Work", about: "About", services: "Services", contact: "Contact", impressum: "Impressum", datenschutz: "Datenschutz" };
  function labelFor(url) {
    var root = (document.querySelector("link[rel='home']") || {}).href || location.origin + "/";
    var rest = url.href.replace(root, "").split(/[/?#]/)[0];
    return names[rest] !== undefined ? names[rest] : "";
  }
  if (pt) {
    gsap.set(pt, { y: 0, yPercent: doc.classList.contains("pt-in") ? 0 : 100 });
    if (doc.classList.contains("pt-in")) {
      store.del("jht-pt");
      gsap.set(pt, { yPercent: 0 });
      doc.classList.remove("pt-in");
      gsap.to(pt, { yPercent: -100, duration: .9, ease: "expo.inOut", delay: .05, onComplete: function () { gsap.set(pt, { yPercent: 100 }); } });
    }
    document.addEventListener("click", function (e) {
      var a = e.target.closest && e.target.closest("a[href]");
      if (!a || e.defaultPrevented || e.button !== 0 || e.metaKey || e.ctrlKey || e.shiftKey || e.altKey) return;
      if (a.target && a.target !== "_self") return;
      if (a.hasAttribute("download") || a.dataset.noPt !== undefined) return;
      var url = new URL(a.href, location.href);
      if (url.origin !== location.origin || /^(mailto|tel):/.test(a.href)) return;
      if (url.pathname === location.pathname && url.hash) return;
      if (/\/projects\//.test(url.pathname)) return;
      e.preventDefault();
      store.set("jht-pt", "1");
      if (ptLabel) ptLabel.textContent = labelFor(url);
      gsap.timeline({ onComplete: function () { location.href = url.href; } })
        .fromTo(pt, { yPercent: 100 }, { yPercent: 0, duration: .6, ease: "expo.inOut" })
        .fromTo(ptLabel, { opacity: 0, y: 30 }, { opacity: 1, y: 0, duration: .4, ease: "expo.out" }, "-=.25");
    });
    window.addEventListener("pageshow", function (ev) {
      if (ev.persisted) { store.del("jht-pt"); gsap.set(pt, { yPercent: 100 }); if (ptLabel) gsap.set(ptLabel, { opacity: 0 }); }
    });
  }

  /* Wörter für Überschriften trennen (Text bleibt für Screenreader lesbar) */
  function splitWords(el, wrapInner) {
    var walker = document.createTreeWalker(el, NodeFilter.SHOW_TEXT, null), nodes = [], n;
    while ((n = walker.nextNode())) nodes.push(n);
    nodes.forEach(function (node) {
      var parts = node.textContent.split(/(\s+)/), frag = document.createDocumentFragment();
      parts.forEach(function (p) {
        if (!p) return;
        if (/^\s+$/.test(p)) { frag.appendChild(document.createTextNode(p)); return; }
        var s = document.createElement("span");
        if (wrapInner) { s.className = "w"; var i = document.createElement("span"); i.className = "wi"; i.textContent = p; s.appendChild(i); }
        else { s.className = "sw"; s.textContent = p; }
        frag.appendChild(s);
      });
      node.parentNode.replaceChild(frag, node);
    });
  }

  $$("[data-split]").forEach(function (el) {
    splitWords(el, true);
    var inner = $$(".wi", el);
    gsap.set(inner, { yPercent: 115 });
    el.style.visibility = "visible";
    if (el.closest(".hero")) return; // Hero übernimmt das Intro
    ScrollTrigger.create({ trigger: el, start: "top 88%", once: true, onEnter: function () {
      gsap.to(inner, { yPercent: 0, duration: 1.1, ease: "expo.out", stagger: .045 });
    } });
  });

  ScrollTrigger.batch("[data-reveal]", {
    start: "top 90%", once: true,
    onEnter: function (els) { gsap.fromTo(els, { y: 32, opacity: 0 }, { y: 0, opacity: 1, duration: 1.1, ease: "expo.out", stagger: .08 }); }
  });

  /* Haltung: Wörter beim Scrollen füllen */
  $$("[data-scrub-words]").forEach(function (el) {
    splitWords(el, false);
    gsap.to($$(".sw", el), { opacity: 1, ease: "none", stagger: .1, scrollTrigger: { trigger: el, start: "top 78%", end: "bottom 42%", scrub: true } });
  });

  /* ---------------- Hero & Intro ---------------- */
  var hero = $(".hero");
  if (hero) {
    var chars = $$(".name .ch");
    var lines = $$(".name .nl");
    var heroBits = $$(".hero__meta, .hero__claim, .hero__index");
    var portrait = $(".hero__portrait .portrait__in");
    var claimWords = $$(".hero__claim .wi");
    var playHero = function (delay) {
      lines.forEach(function (l) { l.style.clipPath = "inset(0 -1em 0 -1em)"; });
      var tl = gsap.timeline({ delay: delay || 0, onComplete: function () { lines.forEach(function (l) { l.style.clipPath = ""; }); } });
      tl.fromTo(chars, { yPercent: 105 }, { yPercent: 0, duration: 1.25, ease: "expo.out", stagger: { each: .035, from: "start" } }, 0)
        .fromTo(portrait, { clipPath: "inset(100% 0 0 0)", scale: 1.08 }, { clipPath: "inset(0% 0 0 0)", scale: 1, duration: 1.3, ease: "expo.inOut" }, .1)
        .to(claimWords, { yPercent: 0, duration: 1.1, ease: "expo.out", stagger: .04 }, .45)
        .fromTo(heroBits, { opacity: 0, y: 16 }, { opacity: 1, y: 0, duration: 1, ease: "expo.out", stagger: .08 }, .6);
      return tl;
    };
    var intro = $(".intro");
    if (doc.classList.contains("intro-on") && intro) {
      gsap.set(chars, { yPercent: 105 });
      gsap.set(heroBits, { opacity: 0 });
      gsap.set(portrait, { clipPath: "inset(100% 0 0 0)" });
      var monoChars = $$(".intro__mono b", intro);
      var done = false;
      var finish = function () {
        if (done) return; done = true;
        itl.kill();
        gsap.to(intro, { yPercent: -100, duration: .8, ease: "expo.inOut", onComplete: function () { doc.classList.remove("intro-on"); gsap.set(intro, { clearProps: "all" }); } });
        playHero(.3);
        window.removeEventListener("keydown", skip); intro.removeEventListener("click", skip); window.removeEventListener("wheel", skip); window.removeEventListener("touchstart", skip);
      };
      var skip = function () { finish(); };
      var itl = gsap.timeline({ onComplete: finish })
        .fromTo(monoChars, { yPercent: 110 }, { yPercent: 0, duration: .55, ease: "expo.out", stagger: .11 })
        .to(".intro__sub", { opacity: 1, duration: .35 }, "-=.25")
        .to(".intro__mono", { fontStretch: "118%", duration: .6, ease: "expo.inOut" }, "+=.05")
        .to({}, { duration: .15 });
      window.addEventListener("keydown", skip); intro.addEventListener("click", skip); window.addEventListener("wheel", skip, { passive: true }); window.addEventListener("touchstart", skip, { passive: true });
      setTimeout(finish, 4500); // Sicherheitsnetz, falls das Intro hängt
    } else {
      gsap.set(chars, { yPercent: 105 });
      gsap.set(heroBits, { opacity: 0 });
      playHero(doc.classList.contains("pt-in") ? .5 : .1);
    }

    // Buchstaben reagieren auf die Nähe des Cursors (Stärke 560–900)
    if (finePointer && chars.length) {
      var base = 760, cur = chars.map(function () { return base; }), tgt = cur.slice(), mx = -9999, my = -9999, active = false, loop = null;
      var step = function () {
        var moving = false;
        for (var i = 0; i < chars.length; i++) {
          cur[i] += (tgt[i] - cur[i]) * .14;
          if (Math.abs(tgt[i] - cur[i]) > .5) moving = true;
          chars[i].style.fontWeight = Math.round(cur[i]);
        }
        loop = moving ? requestAnimationFrame(step) : null;
      };
      var compute = function () {
        var fs = parseFloat(getComputedStyle(nameEl).fontSize), R = fs * 1.15;
        for (var i = 0; i < chars.length; i++) {
          if (!active) { tgt[i] = base; continue; }
          var r = chars[i].getBoundingClientRect();
          var d = Math.hypot(mx - (r.left + r.width / 2), my - (r.top + r.height / 2));
          var f = Math.max(0, 1 - d / R); f = f * f * (3 - 2 * f);
          tgt[i] = 560 + 340 * f;
        }
        if (!loop) loop = requestAnimationFrame(step);
      };
      hero.addEventListener("pointermove", function (e) { mx = e.clientX; my = e.clientY; active = true; compute(); });
      hero.addEventListener("pointerleave", function () { active = false; compute(); });
      var pIn = $(".hero__portrait");
      hero.addEventListener("pointermove", function (e) {
        if (!pIn) return;
        var r = pIn.getBoundingClientRect();
        var x = (e.clientX - (r.left + r.width / 2)) / window.innerWidth, y = (e.clientY - (r.top + r.height / 2)) / window.innerHeight;
        gsap.to(portrait, { rotateY: x * 9, rotateX: -y * 9, duration: 1, ease: "power3.out", overwrite: "auto" });
      });
      hero.addEventListener("pointerleave", function () { gsap.to(portrait, { rotateY: 0, rotateX: 0, duration: 1.2, ease: "power3.out" }); });
    }

    // Name weicht beim Scrollen leicht auseinander
    gsap.to(".nl-1", { yPercent: -18, ease: "none", scrollTrigger: { trigger: hero, start: "top top", end: "bottom top", scrub: true } });
    gsap.to(".nl-2", { yPercent: 10, ease: "none", scrollTrigger: { trigger: hero, start: "top top", end: "bottom top", scrub: true } });
  }

  /* ---------------- Projektbilder ---------------- */
  $$("[data-stage]").forEach(function (stage) {
    var img = stage.querySelector("img");
    gsap.fromTo(stage, { clipPath: "inset(7% 11% 7% 11%)" }, { clipPath: "inset(0% 0% 0% 0%)", ease: "none", scrollTrigger: { trigger: stage, start: "top 92%", end: "center 52%", scrub: true } });
    gsap.fromTo(img, { yPercent: -6, scale: 1.12 }, { yPercent: 6, scale: 1, ease: "none", scrollTrigger: { trigger: stage, start: "top bottom", end: "bottom top", scrub: true } });
  });

  $$("[data-speed]").forEach(function (el) {
    var s = parseFloat(el.dataset.speed) || 0;
    gsap.fromTo(el, { yPercent: s }, { yPercent: -s, ease: "none", scrollTrigger: { trigger: el, start: "top bottom", end: "bottom top", scrub: true } });
  });

  $$("[data-scrollpage]").forEach(function (img) {
    var view = img.parentElement;
    gsap.to(img, {
      y: function () { return -(img.offsetHeight - view.clientHeight); }, ease: "none",
      scrollTrigger: { trigger: view, start: "top 82%", end: "bottom 18%", scrub: .8, invalidateOnRefresh: true }
    });
  });

  $$("[data-clip]").forEach(function (el) {
    gsap.fromTo(el, { clipPath: "inset(0 0 100% 0)" }, { clipPath: "inset(0 0 0% 0)", duration: 1.4, ease: "expo.inOut", scrollTrigger: { trigger: el, start: "top 85%", once: true } });
  });

  /* Dunkles Kapitel: Fläche wächst auf volle Breite */
  $$("[data-chapter]").forEach(function (el) {
    gsap.fromTo(el, { clipPath: "inset(0% 3.5% 0% 3.5%)" }, { clipPath: "inset(0% 0% 0% 0%)", ease: "none", scrollTrigger: { trigger: el, start: "top bottom", end: "top 25%", scrub: true } });
  });

  /* Arbeitsweise: Fortschrittslinie */
  $$(".steps").forEach(function (s) {
    var bar = s.querySelector(".steps__bar");
    if (bar) gsap.fromTo(bar, { scaleX: 0 }, { scaleX: 1, ease: "none", scrollTrigger: { trigger: s, start: "top 80%", end: "bottom 60%", scrub: true } });
  });

  /* Work-Index: Vorschau folgt dem Cursor */
  var index = $(".index"), float = $(".float");
  if (index && float && finePointer) {
    var fx = gsap.quickTo(float, "x", { duration: .6, ease: "power3" }), fy = gsap.quickTo(float, "y", { duration: .6, ease: "power3" });
    var fImgs = $$("img", float);
    $$(".index__row", index).forEach(function (row, i) {
      row.addEventListener("pointerenter", function () {
        float.classList.add("is-on");
        fImgs.forEach(function (im, j) { im.classList.toggle("is-on", i === j); });
      });
    });
    index.addEventListener("pointerleave", function () { float.classList.remove("is-on"); });
    index.addEventListener("pointermove", function (e) {
      var w = float.offsetWidth, h = float.offsetHeight;
      fx(e.clientX + 28); fy(e.clientY - h / 2);
      if (e.clientX + 28 + w > window.innerWidth) fx(e.clientX - w - 28);
    });
  }

  /* Magnetische Knöpfe */
  if (finePointer) {
    $$(".btn, .close__title a").forEach(function (b) {
      var bx = gsap.quickTo(b, "x", { duration: .6, ease: "power3" }), by = gsap.quickTo(b, "y", { duration: .6, ease: "power3" });
      var k = b.classList.contains("btn") ? .25 : .06;
      b.addEventListener("pointermove", function (e) {
        var r = b.getBoundingClientRect();
        bx((e.clientX - r.left - r.width / 2) * k); by((e.clientY - r.top - r.height / 2) * k);
      });
      b.addEventListener("pointerleave", function () { bx(0); by(0); });
    });
  }

  window.addEventListener("load", function () { ScrollTrigger.refresh(); });
})();
