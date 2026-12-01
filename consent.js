/* Analytics helpers for vero.co.in. Google Analytics runs through Google Tag Manager. Each page's
   head sets Consent Mode defaults: off in the EEA, the UK and Switzerland, on elsewhere, and a
   stored choice wins. This file shows the choice to visitors in Europe and saves what they pick,
   and pushes two site events for Tag Manager: contact_click and exhibit_interaction. */
(function () {
  "use strict";
  var KEY = "vero_consent";

  function stored() { try { return localStorage.getItem(KEY); } catch (e) { return null; } }
  function update(v) {
    window.dataLayer = window.dataLayer || [];
    if (typeof window.gtag !== "function") window.gtag = function () { window.dataLayer.push(arguments); };
    window.gtag("consent", "update", { analytics_storage: v });
  }
  function choose(v) {
    try { localStorage.setItem(KEY, v); } catch (e) {}
    update(v);
    var box = document.getElementById("vero-consent");
    if (box) box.remove();
  }
  window.veroConsent = {
    allow: function () { choose("granted"); },
    refuse: function () { choose("denied"); },
    current: stored
  };

  /* Site events for Tag Manager: enquiry clicks (email, WhatsApp, phone) and clicks inside case-study exhibits. */
  function push(o) { window.dataLayer = window.dataLayer || []; window.dataLayer.push(o); }
  document.addEventListener("click", function (e) {
    var el = e.target && e.target.closest ? e.target.closest("a[href], button") : null;
    if (!el) return;
    var href = el.getAttribute("href") || "";
    var method = /^mailto:/i.test(href) ? "email" : /wa\.me\/|api\.whatsapp\.com/i.test(href) ? "whatsapp" : /^tel:/i.test(href) ? "phone" : "";
    if (method) { push({ event: "contact_click", contact_method: method }); return; }
    var ex = el.closest(".exhibit");
    if (ex) {
      var head = ex.querySelector("header span");
      push({ event: "exhibit_interaction", exhibit: head ? head.textContent.trim() : "", control: (el.textContent || "").replace(/\s+/g, " ").trim().slice(0, 60) });
    }
  }, true);

  function inEurope() {
    try {
      var tz = Intl.DateTimeFormat().resolvedOptions().timeZone || "";
      return /^Europe\//.test(tz) || /^Atlantic\/(Reykjavik|Canary|Madeira|Azores|Faroe)$/.test(tz);
    } catch (e) { return false; }
  }
  if (stored() || !inEurope()) return;

  function show() {
    var st = document.createElement("style");
    st.textContent =
      "#vero-consent{position:fixed;left:1rem;right:1rem;bottom:1rem;z-index:50;max-width:36rem;margin:0 auto;padding:.9rem 1rem;" +
      "background:#F8F8F5;color:#171715;border:1px solid #171715;font:400 .9rem/1.45 'Instrument Sans',Arial,sans-serif;display:grid;gap:.7rem}" +
      "#vero-consent p{margin:0}#vero-consent .row{display:flex;flex-wrap:wrap;gap:.5rem;align-items:center}" +
      "#vero-consent button{font-family:inherit;font-size:.85rem;font-weight:500;line-height:1;padding:.6rem .9rem;border:1px solid #171715;background:#F8F8F5;color:#171715;cursor:pointer}" +
      "#vero-consent button.yes{background:#171715;color:#F8F8F5}#vero-consent a{color:#171715;margin-left:auto}" +
      "#vero-consent button:focus-visible,#vero-consent a:focus-visible{outline:2px solid #C8371E;outline-offset:2px}";
    document.head.appendChild(st);
    var box = document.createElement("div");
    box.id = "vero-consent";
    box.setAttribute("role", "region");
    box.setAttribute("aria-label", "Analytics choice");
    box.innerHTML = "<p>We use Google Analytics to count visits and see which pages are read. It stays off unless you allow it.</p>" +
      "<div class='row'><button type='button' class='yes'>Allow analytics</button><button type='button' class='no'>No thanks</button><a href='/privacy/'>Privacy</a></div>";
    box.querySelector(".yes").addEventListener("click", function () { choose("granted"); });
    box.querySelector(".no").addEventListener("click", function () { choose("denied"); });
    document.body.appendChild(box);
  }
  if (document.readyState === "loading") document.addEventListener("DOMContentLoaded", show); else show();
})();
