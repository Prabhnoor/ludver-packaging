// Optional browser tests. Start the local server in README first.
const { chromium } = require("playwright");
const assert = require("node:assert/strict");

(async () => {
  const browser = await chromium.launch({ executablePath: process.env.CHROMIUM_PATH });
  const baseURL = process.env.TEST_URL || "http://127.0.0.1:8775";
  try {
    for (const width of [390, 1440]) {
      const page = await browser.newPage({baseURL, viewport: {width, height: 844}});
      const faults = [];
      page.on("pageerror", err => faults.push(err.message));
      await page.goto("/packaging/");
      const search = page.locator("input[name=search]");
      const visible = page.locator(".product-card:visible h3");
      for (const [query, expected] of [
        ["glass jars", /glass jar/i], ["coffee bag", /degassing valve/i],
        ["spice jar", /spice jar/i], ["card slab", /slab (cradle|compartment mailer)/i],
        ["aluminum tin", /aluminium/i], ["mason jar", /mason/i],
        ["doypack", /stand-up/i], ["polymailer", /poly mailer/i],
        ["zipper pouch", /zipper/i], ["sticker", /label/i],
        ["tea caddies", /tea caddy/i], ["salsa jars", /salsa/i],
        ["squeeze bottles", /hdpe squeeze/i], ["shaker caps", /dual-flap/i],
        ["center seal bag", /centre-seal/i], ["belly band", /paperboard sleeve/i],
        ["wrap around label", /wraparound/i], ["twin slab mailer", /multi-slab/i],
      ]) {
        await search.fill(query);
        assert.match((await visible.allTextContents())[0] || "", expected, query);
      }
      await search.fill("unlisted format");
      await page.click("[data-custom-search]");
      assert.match(await page.inputValue("[name=details]"), /unlisted format/);
      await page.goto("/minimums-by-product/");
      await page.selectOption("#plan-format", { index: 3 });
      await page.fill("#designs", "0");
      assert(!await page.isVisible(".planner a"));
      await page.fill("#designs", "3");
      assert.match(await page.innerText("output"), /15,000/);
      await page.click(".planner a");
      await page.reload();
      assert.equal(await page.inputValue("[name=family]"), "Pouches and rollstock");
      assert.match(await page.inputValue("[name=quantity]"), /15000/);
      await page.fill("[name=quantity]", "16000");
      await page.goto("/articles/coffee-packaging-degassing-valves/");
      await page.click('[data-add-product="LD-F05"]');
      await page.click(".cta-strip a");
      assert.match(await page.innerText("#request-items"), /Coffee bag/);
      assert.equal(await page.inputValue("[name=quantity]"), "16000");
      assert.match(await page.inputValue("[name=details]"), /degassing/);
      assert.deepEqual(faults, []);
      await page.close();
    }
    console.log("PASS: catalogue, quantity planner, saved fields and article-to-quote on phone and desktop.");
  } finally {
    await browser.close();
  }
})();
