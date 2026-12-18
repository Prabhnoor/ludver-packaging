// Basic opt-in. Nothing from Google is requested before an affirmative choice.
(() => {
  "use strict";
  const panel = document.querySelector(".privacy-choice");
  const settings = document.querySelector("[data-privacy-settings]");
  if (!panel || !settings) return;
  const choiceKey = "ludver-analytics-v1";
  const id = "G-BBVMJZ4QFR";
  const lifetime = 180 * 86400;
  const restricted = () => navigator.globalPrivacyControl === true ||
    navigator.doNotTrack === "1" || window.doNotTrack === "1";
  const production = location.origin === "https://ludver.com";
  const allow = panel.querySelector('[data-decision="allow"]');
  const deny = panel.querySelector('[data-decision="deny"]');
  const copy = panel.querySelector("p");
  const home = panel.parentElement;
  const original = panel.nextElementSibling;
  let active = false;
  let expiryTimer;
  let temporary;
  function choice() {
    try {
      const saved = temporary || JSON.parse(localStorage.getItem(choiceKey));
      if (saved && saved.until > Date.now() && ["allow", "deny"].includes(saved.value)) return saved;
      if (saved) localStorage.removeItem(choiceKey);
    } catch { /* A blocked storage area defaults to off. */ }
    return null;
  }

  function clearCookies() {
    if (!production) return;
    try {
      for (const pair of document.cookie.split(";")) {
        const name = pair.split("=")[0].trim();
        if (name !== "_ga" && name !== "_ga_" + id.slice(2)) continue;
        for (const domain of ["", "; Domain=ludver.com"]) {
          document.cookie = name + "=; Path=/; Max-Age=0; Secure; SameSite=Lax" + domain;
        }
      }
    } catch { /* Cookies may be blocked by the browser. */ }
  }

  function pageFields() {
    // Never use location.href, document.referrer or form/search text as event fields.
    const fields = {
      page_location: document.querySelector('link[rel="canonical"]').href,
      page_title: document.querySelector('meta[property="og:title"]').content,
      page_referrer: "",
    };
    try {
      const ref = new URL(document.referrer);
      if (ref.protocol === "https:" && ref.hostname !== "mail.google.com")
        fields.page_referrer = ref.origin + "/";
    } catch { /* No referrer. */ }
    const params = new URLSearchParams(location.search);
    const sources = ["thomasnet", "packagingstrategies", "curlie", "sourceforge", "land-book"];
    // Landbook supplies fixed ref values instead of standard UTM fields.
    if (["land-book", "land-book.com"].includes(params.get("ref"))) {
      fields.campaign_source = "land-book";
      fields.campaign_medium = "referral";
      fields.campaign_name = params.get("ref") === "land-book" ? "design_profile" : "design_gallery";
    } else if (sources.includes(params.get("utm_source")) &&
        params.get("utm_medium") === "referral" &&
        params.get("utm_campaign") === "supplier_profiles") {
      fields.campaign_source = params.get("utm_source");
      fields.campaign_medium = "referral";
      fields.campaign_name = "supplier_profiles";
    }
    return fields;
  }

  function start() {
    if (!production || active) return;
    active = true;
    const fields = pageFields();
    window.dataLayer = window.dataLayer || [];
    function gtag() { window.dataLayer.push(arguments); }
    window.gtag = gtag;
    gtag("consent", "default", {
      analytics_storage: "granted", ad_storage: "denied",
      ad_user_data: "denied", ad_personalization: "denied",
    });
    gtag("set", {
      ...fields, send_page_view: false, allow_google_signals: false,
      allow_ad_personalization_signals: false, ads_data_redaction: true,
      cookie_expires: lifetime, cookie_update: false,
    });
    gtag("js", new Date());
    const send = (name, extra) => gtag("event", name, { ...fields, send_to: id, ...extra });
    send("page_view");
    window.ludverEvent = (name, mode, method) => {
      if (!active || restricted() || choice()?.value !== "allow") return;
      if (name === "quote_item_added") return send(name);
      if (!["quote_start", "quote_brief_copied", "quote_draft_requested"].includes(name)) return;
      const extra = { mode: mode === "match" ? "match" : "standard" };
      if (name === "quote_draft_requested") {
        if (!["gmail", "mailto"].includes(method)) return;
        extra.method = method;
      }
      send(name, extra);
    };
    const script = document.createElement("script");
    script.async = true;
    script.referrerPolicy = "no-referrer";
    script.src = "https://www.googletagmanager.com/gtm.js?id=GTM-MKL9CNMF";
    document.head.append(script);
  }

  function update() {
    clearTimeout(expiryTimer);
    const saved = choice();
    const blocked = restricted();
    panel.hidden = !!saved || blocked;
    if (!panel.hidden) home.insertBefore(panel, original);
    if (saved) {
      const remaining = Math.max(1, saved.until - Date.now());
      expiryTimer = setTimeout(update, Math.min(remaining, 2147483647));
    }
    if (!blocked && saved?.value === "allow") {
      start();
    } else {
      if (active) window["ga-disable-" + id] = true;
      clearCookies();
      if (active) {
        active = false;
        window.gtag("consent", "update", { analytics_storage: "denied" });
        // Remove the loaded tag and its event listeners. Brief fields use session storage.
        location.reload();
      }
    }
  }

  function decide(value) {
    const saved = { value, until: Date.now() + lifetime * 1000 };
    try {
      localStorage.setItem(choiceKey, JSON.stringify(saved));
      temporary = null;
    } catch { temporary = saved; }
    const fromFooter = panel.parentElement !== home;
    update();
    if (fromFooter) settings.focus();
  }

  settings.hidden = false;
  settings.addEventListener("click", () => {
    if (restricted()) {
      copy.textContent = "Analytics is off because your browser sends a privacy signal.";
      allow.hidden = true;
      deny.textContent = "Close";
    }
    settings.closest("footer").after(panel);
    panel.hidden = false;
    deny.focus();
    panel.scrollIntoView({ block: "nearest" });
  });
  deny.addEventListener("click", () => decide("deny"));
  allow.addEventListener("click", () => decide("allow"));
  window.addEventListener("storage", (event) => {
    if (event.key === choiceKey || event.key === null) update();
  });
  window.addEventListener("pageshow", (event) => { if (event.persisted) update(); });
  update();
})();
