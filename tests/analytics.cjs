// Exercise the public tag queue against a synthetic DOM. No network or real customer data.
const assert = require("node:assert/strict");
const fs = require("node:fs");
const vm = require("node:vm");
const source = fs.readFileSync("assets/analytics.js", "utf8");
const canonical = "https://ludver.com/quote/";
const id = "G-BBVMJZ4QFR";
const saved = value => JSON.stringify({ value, until: Date.now() + 123450 });

function visit({ value, gpc, dnt, preview, broken, search, referrer } = {}) {
  const elements = {}, scripts = [], cleared = [];
  const events = () => ({
    addEventListener(type, handler) { this[type] = handler; },
    focus() {}, scrollIntoView() {}, closest() { return { after() {} }; },
  });
  const el = selector => elements[selector] ??= { ...events(), href: canonical,
    content: "Quote | Ludver Packaging", querySelector: el, parentElement: { insertBefore() {} } };
  const document = {
    querySelector: el, head: { append(script) { scripts.push(script); } },
    createElement: () => ({}), referrer: referrer ?? "https://example.org/private?search=SECRET",
    get cookie() { return "_ga=old; _ga_BBVMJZ4QFR=old; other=keep"; },
    set cookie(text) { cleared.push(text); }
  };
  const window = events();
  const location = { origin: preview ? "http://localhost:8775" : "https://ludver.com",
    href: canonical + "?body=SECRET#SECRET", search: search ?? "?search=SECRET&format=SECRET&utm_source=SECRET",
    reload() { this.reloaded = true; } };
  const localStorage = {
    value, getItem() { if (broken) throw Error(); return this.value ?? null; },
    setItem(k, v) { if (broken) throw Error(); this.value = v; }, removeItem() { delete this.value; }
  };
  vm.runInNewContext(source, { document, window, navigator: { globalPrivacyControl: gpc, doNotTrack: dnt },
    URL, URLSearchParams, location, localStorage, clearTimeout() {}, setTimeout() {} });
  return { scripts, cleared, window, location, localStorage, panel: el(".privacy-choice"),
    manage: el("[data-privacy-settings]").click, accept: el('[data-decision="allow"]').click,
    decline: el('[data-decision="deny"]').click };
}

for (const options of [{gpc: true}, {dnt: "1"}, {preview: true}]) {
  const page = visit({ ...options, value: saved("allow") });
  assert.equal(page.scripts.length, 0);
}
for (const value of [undefined, "{", JSON.stringify({ value: "allow", until: 1 })]) {
  const page = visit({ value });
  assert.equal(page.scripts.length, 0);
  assert.equal(page.panel.hidden, false);
  page.decline();
  assert.equal(page.scripts.length, 0);
  assert.equal(page.panel.hidden, true);
  assert.equal(visit({value: page.localStorage.value}).scripts.length, 0);
}
const session = visit({ broken: true });
session.accept();
assert.equal(session.scripts.length, 1);
session.manage();
session.decline();
assert.equal(session.window["ga-disable-" + id], true);

const page = visit();
page.accept();
page.window.pageshow({ persisted: true });
page.manage();
page.accept();
assert.equal(page.scripts.length, 1);
assert.equal(page.scripts[0].referrerPolicy, "no-referrer");
const queue = page.window.dataLayer;
assert.equal(queue[0][2].ad_storage, "denied");
assert.equal(queue[1][1].send_page_view, false);
assert.equal(queue[1][1].allow_google_signals, false);
assert.equal(queue[1][1].page_referrer, "https://example.org/");
assert.equal(queue[1][1].page_location, canonical);
for (const action of [["quote_item_added", "SECRET"], ["quote_start", "SECRET"], ["quote_brief_copied", "match"],
  ["quote_draft_requested", "match", "mailto"], ["quote_draft_requested", "new", "gmail"],
  ["quote_draft_requested", "SECRET", "SECRET"], ["generate_lead"], ["SECRET"]]) page.window.ludverEvent(...action);
const sent = () => queue.filter(q => q[0] === "event");
assert.deepEqual(Array.from(sent(), q => q[1]), ["page_view", "quote_item_added", "quote_start",
  "quote_brief_copied", "quote_draft_requested", "quote_draft_requested"]);
assert.ok(sent().every(q => q[2].send_to === id && q[2].page_location === canonical));
assert.doesNotMatch(JSON.stringify(queue), /SECRET|private/);
page.manage();
page.decline();
page.window.ludverEvent("quote_start");
assert.equal(sent().length, 6);
assert.equal(page.location.reloaded, true);
assert.ok(page.cleared.some(v => v.includes("_ga_BBVMJZ4QFR=")));
assert.ok(page.cleared.every(v => !v.includes("other=")));
for (const [ref, name] of [["land-book", "design_profile"], ["land-book.com", "design_gallery"], ["SECRET", undefined]]) {
  const page = visit({value: saved("allow"), search: "?ref=" + ref + "&body=SECRET"});
  assert.equal(page.window.dataLayer[1][1].campaign_name, name);
  assert.doesNotMatch(JSON.stringify(page.window.dataLayer), /SECRET/);
}
const cross = visit({value: saved("allow"), referrer: "https://mail.google.com/mail/?body=SECRET",
  search: "?utm_source=thomasnet&utm_medium=referral&utm_campaign=supplier_profiles&body=SECRET"});
assert.equal(cross.window.dataLayer[1][1].campaign_source, "thomasnet");
assert.equal(cross.window.dataLayer[1][1].page_referrer, "");
cross.localStorage.value = saved("deny");
cross.window.storage({ key: "ludver-analytics-v1" });
assert.ok(cross.location.reloaded);
console.log("PASS: Consent, preview, privacy signals, blocked storage, one page_view, referrals, four events, sanitization, withdrawal and cross-tab changes.");
