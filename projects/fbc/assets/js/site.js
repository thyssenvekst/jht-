/* Finanz & Bau Concept – Navigation, Objektfilter, Kontaktformular. Ohne Fremddienste. */
(function () {
  "use strict";
  var head = document.querySelector(".site-head");
  var onScroll = function () { if (head) head.classList.toggle("scrolled", window.scrollY > 8); };
  onScroll();
  window.addEventListener("scroll", onScroll, { passive: true });

  /* Untermenüs */
  var btns = [].slice.call(document.querySelectorAll(".nav-btn"));
  function closeAll(except) {
    btns.forEach(function (b) { if (b !== except) b.setAttribute("aria-expanded", "false"); });
  }
  btns.forEach(function (b) {
    var li = b.parentElement, t, hoverAt = 0;
    b.addEventListener("click", function () {
      var open = b.getAttribute("aria-expanded") === "true" && Date.now() - hoverAt > 600;
      closeAll(b);
      b.setAttribute("aria-expanded", open ? "false" : "true");
    });
    if (window.matchMedia("(hover: hover)").matches) {
      li.addEventListener("mouseenter", function () { clearTimeout(t); closeAll(b); if (b.getAttribute("aria-expanded") !== "true") hoverAt = Date.now(); b.setAttribute("aria-expanded", "true"); });
      li.addEventListener("mouseleave", function () { t = setTimeout(function () { b.setAttribute("aria-expanded", "false"); }, 160); });
    }
    li.addEventListener("focusout", function (e) { if (!li.contains(e.relatedTarget)) b.setAttribute("aria-expanded", "false"); });
  });
  document.addEventListener("click", function (e) { if (!e.target.closest(".nav li")) closeAll(); });

  /* Mobiles Menü */
  var mb = document.querySelector(".menu-btn"), mm = document.getElementById("mobile-menu");
  function setMenu(open) {
    if (!mb || !mm) return;
    mb.setAttribute("aria-expanded", open ? "true" : "false");
    mb.setAttribute("aria-label", open ? "Menü schließen" : "Menü öffnen");
    mm.classList.toggle("open", open);
    mm.toggleAttribute("inert", !open);
    document.body.classList.toggle("menu-open", open);
  }
  if (mb) {
    setMenu(false);
    mb.addEventListener("click", function () { setMenu(mb.getAttribute("aria-expanded") !== "true"); });
  }
  document.addEventListener("keydown", function (e) {
    if (e.key !== "Escape") return;
    if (mb && mb.getAttribute("aria-expanded") === "true") { setMenu(false); mb.focus(); }
    var open = btns.filter(function (b) { return b.getAttribute("aria-expanded") === "true"; })[0];
    if (open) { closeAll(); open.focus(); }
  });
  window.matchMedia("(min-width: 1121px)").addEventListener("change", function (m) { if (m.matches) setMenu(false); });

  /* Objektfilter */
  var chips = [].slice.call(document.querySelectorAll("[data-filter]"));
  var rows = [].slice.call(document.querySelectorAll(".register .row"));
  var live = document.getElementById("filter-status");
  function applyFilter(f) {
    var n = 0;
    rows.forEach(function (r) { var show = f === "alle" || r.dataset.art === f; r.hidden = !show; if (show) n++; });
    chips.forEach(function (c) { c.setAttribute("aria-pressed", c.dataset.filter === f ? "true" : "false"); });
    if (live) live.textContent = n + (n === 1 ? " Angebot" : " Angebote") + " angezeigt";
  }
  chips.forEach(function (c) {
    c.addEventListener("click", function () {
      applyFilter(c.dataset.filter);
      try { history.replaceState(null, "", c.dataset.filter === "alle" ? location.pathname : "#" + c.dataset.filter); } catch (e) {}
    });
  });
  if (chips.length) {
    var h = location.hash.replace("#", "");
    applyFilter(chips.some(function (c) { return c.dataset.filter === h; }) ? h : "alle");
  }

  /* Kontaktformular: erstellt eine E-Mail im eigenen Mailprogramm, sendet nichts über Dritte */
  var form = document.getElementById("kontaktformular");
  if (form) {
    var q = new URLSearchParams(location.search).get("anliegen");
    var sel = form.querySelector("#f-anliegen");
    if (q && sel) [].slice.call(sel.options).forEach(function (o) { if (o.value === q) sel.value = q; });
    form.addEventListener("submit", function (e) {
      e.preventDefault();
      var ok = true;
      [].slice.call(form.querySelectorAll("[required]")).forEach(function (el) {
        var wrap = el.closest(".field-f") || el.closest(".check");
        var valid = el.type === "checkbox" ? el.checked : el.checkValidity();
        if (wrap) wrap.classList.toggle("invalid", !valid);
        if (!valid && ok) { el.focus(); ok = false; }
      });
      if (!ok) return;
      var v = function (id) { var el = form.querySelector(id); return el ? el.value.trim() : ""; };
      var subject = "Anfrage über die Website: " + v("#f-anliegen");
      var body = "Name: " + v("#f-name") + "\nE-Mail: " + v("#f-mail") + "\nTelefon: " + (v("#f-tel") || "–") +
        "\nAnliegen: " + v("#f-anliegen") + "\n\n" + v("#f-text");
      window.location.href = "mailto:info@fbcimmobilien.de?subject=" + encodeURIComponent(subject) + "&body=" + encodeURIComponent(body);
      var okBox = document.getElementById("form-ok");
      if (okBox) { okBox.classList.add("show"); }
    });
    form.addEventListener("input", function (e) {
      var wrap = e.target.closest(".field-f");
      if (wrap && wrap.classList.contains("invalid") && e.target.checkValidity()) wrap.classList.remove("invalid");
    });
  }
})();
