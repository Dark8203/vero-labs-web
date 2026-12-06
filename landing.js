/* The two landing pages, /ai-agents/ and /ai-automation/: the exhibit tabs, the 45-second call
   player, the contact bar on phones, and a section_view event for Tag Manager the first time a
   visitor reaches each marked part of the page. Without JavaScript the page still reads in full. */
(function () {
  "use strict";
  function push(o) { window.dataLayer = window.dataLayer || []; window.dataLayer.push(o); }
  function each(list, fn) { Array.prototype.forEach.call(list, fn); }
  function esc(s) { return String(s).replace(/[&<>"']/g, function (c) { return { "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;", "'": "&#39;" }[c]; }); }

  /* ---------- Tabs: phone call or WhatsApp chat ---------- */
  var tabs = document.querySelectorAll('.lp-tabs [role="tab"]');
  function select(tab, focus) {
    each(tabs, function (t) {
      var on = t === tab;
      t.setAttribute("aria-selected", on ? "true" : "false");
      t.tabIndex = on ? 0 : -1;
      document.getElementById(t.getAttribute("aria-controls")).hidden = !on;
    });
    if (focus) tab.focus();
  }
  each(tabs, function (t, i) {
    t.addEventListener("click", function () { select(t); });
    t.addEventListener("keydown", function (e) {
      var n = e.key === "ArrowRight" ? 1 : e.key === "ArrowLeft" ? -1 : 0;
      if (n) { e.preventDefault(); select(tabs[(i + n + tabs.length) % tabs.length], true); }
    });
  });

  /* ---------- The call: first 45 seconds of the recorded call ---------- */
  var aud = document.getElementById("call-aud");
  if (aud) {
    var END = 45, W = 1000, raf = 0, started = false, finished = false;
    var svg = document.getElementById("call-wave"), head = svg.querySelector(".head"), veil = svg.querySelector(".veil");
    var btn = document.getElementById("call-play"), label = document.getElementById("call-label");
    var timer = document.getElementById("call-timer"), say = document.getElementById("call-say"), more = document.getElementById("call-more");
    var turns = JSON.parse(document.getElementById("call-turns").textContent);
    var exName = (svg.closest(".exhibit").querySelector("header span") || {}).textContent || "";

    var mmss = function (s) { s = Math.max(0, Math.floor(s)); return Math.floor(s / 60) + ":" + ("0" + s % 60).slice(-2); };
    var row = function (tr, t) {
      var words = tr.t.split(" "), n = words.length;
      if (t != null) n = t < tr.a ? 0 : t >= tr.b ? words.length : Math.ceil(words.length * (t - tr.a) / Math.max(0.3, tr.b - tr.a));
      return "<b" + (tr.s === "c" ? " class='c'" : "") + ">" + (tr.s === "a" ? "Agent" : "Caller") + "</b>" +
        "<span><span class='said'>" + esc(words.slice(0, n).join(" ")) + "</span> <span class='tbs'>" + esc(words.slice(n).join(" ")) + "</span></span>";
    };
    var update = function () {
      var t = Math.min(END, aud.currentTime || 0), x = (t / END * W).toFixed(1);
      head.setAttribute("x1", x); head.setAttribute("x2", x);
      veil.setAttribute("x", x); veil.setAttribute("width", (W - x).toFixed(1));
      timer.textContent = mmss(t) + " / 0:45";
      var ti = 0;
      turns.forEach(function (tr, i) { if (tr.a <= t + 0.05) ti = i; });
      var a = Math.max(0, Math.min(ti - 1, turns.length - 2));
      if (ti === 0) a = 0;
      say.innerHTML = row(turns[a], t) + row(turns[a + 1], t);
      if (t >= END - 0.05 && !aud.paused) { aud.pause(); }
    };
    var loop = function () { update(); if (!aud.paused) raf = requestAnimationFrame(loop); };
    var play = function () {
      if ((aud.currentTime || 0) >= END - 0.1) aud.currentTime = 0;
      var p = aud.play();
      if (p && p.catch) p.catch(function () {});
    };

    btn.addEventListener("click", function () { if (aud.paused) play(); else aud.pause(); });
    aud.addEventListener("play", function () {
      if (!started) { started = true; head.removeAttribute("visibility"); veil.removeAttribute("visibility"); }
      btn.classList.add("is-playing"); label.textContent = "Pause"; loop();
    });
    aud.addEventListener("pause", function () {
      cancelAnimationFrame(raf); update(); btn.classList.remove("is-playing");
      var end = (aud.currentTime || 0) >= END - 0.1;
      label.textContent = end ? "Play again" : "Resume";
      if (end && !finished) {
        finished = true;
        more.classList.add("is-on");
        push({ event: "exhibit_interaction", exhibit: exName.trim(), control: "Listened to 0:45" });
      }
    });
    aud.addEventListener("error", function () {
      say.innerHTML = "<b></b><span>The audio could not load here. The case study below has the full call and its transcript.</span>";
    });
    svg.addEventListener("click", function (e) {
      var r = svg.getBoundingClientRect(), to = Math.max(0, Math.min(END - 0.5, (e.clientX - r.left) / r.width * END));
      var go = function () { aud.currentTime = to; update(); if (aud.paused) play(); };
      push({ event: "exhibit_interaction", exhibit: exName.trim(), control: "Waveform" });
      if (aud.readyState < 1) { aud.addEventListener("loadedmetadata", go, { once: true }); aud.preload = "metadata"; aud.load(); } else go();
    });
  }

  if (!("IntersectionObserver" in window)) return;

  /* ---------- Contact bar on phones: shown once the hero buttons scroll away, hidden at Contact ---------- */
  var bar = document.getElementById("lp-bar"), heroCta = document.getElementById("hero-cta"), contact = document.getElementById("contact");
  if (bar && heroCta) {
    var past = false, atContact = false;
    var sync = function () { bar.classList.toggle("is-visible", past && !atContact); };
    new IntersectionObserver(function (es) { var e = es[0]; past = !e.isIntersecting && e.boundingClientRect.top < 0; sync(); }).observe(heroCta);
    if (contact) new IntersectionObserver(function (es) { atContact = es[0].isIntersecting; sync(); }).observe(contact);
  }

  /* ---------- How far down visitors get ---------- */
  var io = new IntersectionObserver(function (es) {
    es.forEach(function (e) {
      if (!e.isIntersecting) return;
      push({ event: "section_view", section: e.target.getAttribute("data-track") });
      io.unobserve(e.target);
    });
  }, { rootMargin: "0px 0px -40% 0px" });
  each(document.querySelectorAll("[data-track]"), function (el) { io.observe(el); });
})();
