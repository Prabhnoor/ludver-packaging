const assert = require("node:assert/strict");
const fs = require("node:fs");
const core = require("../assets/request-core.js");
const data = JSON.parse(
  fs.readFileSync(
    require("node:path").join(__dirname, "../catalogue-data.json"),
    "utf8",
  ),
);
const products = new Map(
  data.categories.flatMap((c) => c.products).map((p) => [p.id, p]),
);
const ids = new Set(products.keys());
const config = fs.readFileSync(
  require("node:path").join(__dirname, "../site-config.js"),
  "utf8",
);
const email = /enquiryAddress:\s*"([^"]+)"/.exec(config)[1];
const [first, second] = [...ids];
assert.deepEqual(core.normalise(null, ids), []);
assert.deepEqual(
  core.normalise(
    [
      { id: "unknown" },
      { id: first, quantity: " 50,000 " },
      { id: first, quantity: "2" },
      { id: second, quantity: "x".repeat(100) },
    ],
    ids,
  ),
  [
    { id: first, quantity: "50,000" },
    { id: second, quantity: "x".repeat(70) },
  ],
);
assert.deepEqual(core.add([{ id: first, quantity: "50,000" }], first, ids), [
  { id: first, quantity: "50,000" },
]);
assert.equal(core.add([], "unknown", ids).length, 0);
const entries = [
  { id: first, quantity: "50,000" },
  { id: second, quantity: "" },
];
const values = {
  company: "QA & Co. / Montréal",
  family: "My selected formats",
  destination: "Vancouver, Canada V6B",
  details: "Jar & lid\nNeed a line trial?",
};
const body = core.brief(entries, products, values);
assert.ok(body.includes(first + " — " + products.get(first).name));
assert.ok(body.includes("Quantity per order: 50,000"));
assert.ok(body.includes("Company: " + values.company));
assert.ok(body.includes(values.details));
assert.ok(body.includes("Estimated annual usage: To be discussed"));
const urls = core.draftURLs(email, "[LUDVER] Packaging Project", body);
for (const url of Object.values(urls)) {
  const parsed = new URL(url);
  assert.equal(parsed.searchParams.get("body"), body);
  assert.equal(
    parsed.searchParams.get(url.startsWith("mailto:") ? "subject" : "su"),
    "[LUDVER] Packaging Project",
  );
}
assert.equal(new URL(urls.gmail).searchParams.get("to"), email);
assert.throws(() => core.draftURLs("wrong\naddress", "subject", "body"));
const all = core.normalise(
  [...ids].map((id) => ({ id, quantity: "1,000" })),
  ids,
);
assert.equal(all.length, 62);
assert.equal(all.length, ids.size);
assert.ok(all.some(({ id }) => id === "LD-T04"));
const full = core.brief(all, products, values);
for (const id of ids) assert.ok(full.includes(id + " — "));
assert.ok(!core.brief([], products, {}).includes("SELECTED EXAMPLE FORMATS"));
console.log(
  "PASS: malformed/duplicate request storage, all 62 format references, quantity limits, optional fields and Unicode/newline-safe Gmail/mailto drafts. No email opened or sent.",
);
const matchFields = { ...values, mode: "match", current: "212 ml jar", keep: "Lid & liner", change: "12 per case" };
const matched = core.normalise([{id:first, spec:"  70 mm  "}], ids);
const matchBrief = core.brief(matched, products, matchFields);
assert.match(matchBrief,/MATCH MY PACKAGING/);
assert.ok(matchBrief.includes(products.get(first).specLabel + ": 70 mm"));
for (const url of Object.values(core.draftURLs(email, "Match my packaging", matchBrief))) {
  assert.equal(new URL(url).searchParams.get("body"), matchBrief);
}
for (const key of ["current", "keep", "change"]) {
  assert.ok(matchBrief.includes(matchFields[key]));
  assert.ok(!core.brief(matched, products, {...matchFields,mode:"new"}).includes(matchFields[key]));
}
assert.equal(core.normalise([{id:first,spec:"X".repeat(200)}],ids)[0].spec.length,180);
console.log("PASS: matching fields, per-format specifications and both email draft formats.");
