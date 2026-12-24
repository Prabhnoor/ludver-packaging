// Test the generated pages from disk without sending quote requests.
const assert = require("node:assert/strict");
const path = require("node:path");
const { chromium } = require("playwright");

(async () => {
  const browser = await chromium.launch({ executablePath: process.env.CHROMIUM_PATH });
  try {
    for (const width of [390, 1280]) {
      const page = await browser.newPage({ viewport: { width, height: 900 }, reducedMotion: "reduce" });
      page.setDefaultTimeout(4000);
      const faults = [];
      page.on("pageerror", err => faults.push(err.message));
      await page.route("**/*", route => {
        const url = new URL(route.request().url());
        if (url.origin !== "https://local.test") return route.abort();
        const file = url.pathname.endsWith("/") ? url.pathname + "index.html" : url.pathname;
        return route.fulfill({ path: path.join(__dirname, "..", file) });
      });
      const guide = "https://local.test/packaging/tin-containers/";
      await page.goto(guide);
      const rows = page.locator(".tin-size:visible");
      const inputs = page.locator("#tin-fields input");
      const shapes = page.locator(".tin-shapes button");
      const more = page.locator("#tin-more");
      assert.equal(await page.locator(".tin-grid a").count(), 20);
      assert.equal(await page.locator("#tin-faq details").count(), 10);
      assert.equal(await page.locator(".tin-finishes article").count(), 6);
      assert.equal(await page.locator('.tin-size[data-check="1"]').count(), 5);
      for (const [i, count] of [15, 17, 12].entries()) {
        await shapes.nth(i).click();
        await more.click();
        assert.equal(await rows.count(), count);
        await inputs.first().fill("1");
        await more.click();
        assert.equal(await rows.count(), [11, 17, 11][i]);
      }
      await inputs.first().fill("64.5");
      await inputs.last().fill("128");
      assert.match(await rows.first().innerText(), /LD-SQ05/);
      await shapes.first().click();
      await inputs.first().fill("76");
      await inputs.last().fill("35");
      assert.match(await rows.first().innerText(), /LD-RD01/);
      await shapes.nth(1).click();
      for (const [i, value] of ["127", "178", "30"].entries()) await inputs.nth(i).fill(value);
      await page.getByRole("button", {name:"in", exact:true}).click();
      assert.equal(await inputs.first().inputValue(), "5");
      assert.match(await rows.first().innerText(), /LD-RT11/);
      assert.equal(await page.evaluate(() => document.documentElement.scrollWidth), width);
      await rows.first().click();
      assert.equal(await page.inputValue("[name=family]"), "Tin containers");
      assert.match(await page.inputValue("textarea[name=details]"), /LD-RT11, nominal 178 × 127 × 30 mm \(7.0079 × 5 × 1.1811 in\)/);
      await page.goto(guide);
      await inputs.first().fill("0");
      assert.equal(await rows.count(), 0);
      assert.ok(await page.locator("#tin-custom-link").isHidden());
      await inputs.first().fill("900");
      assert.equal(await rows.count(), 0);
      await page.click("#tin-custom-link");
      assert.match(await page.inputValue("textarea[name=details]"), /Custom round tin, diameter 900 mm/);
      assert.deepEqual(faults, []);
      await page.close();
    }
    console.log("PASS: tin shapes, drawing flags, filtering, units, standard and custom quote forms.");
  } finally {
    await browser.close();
  }
})();
