// Test the generated pages from disk without sending quote requests.
const assert = require("node:assert/strict");
const path = require("node:path");
const { chromium } = require("playwright");

(async () => {
  const browser = await chromium.launch({
    executablePath: process.env.CHROMIUM_PATH,
  });
  try {
    for (const width of [1280, 390, 320, 768]) {
      const page = await browser.newPage({
        viewport: { width, height: 900 },
        reducedMotion: "reduce",
      });
      page.setDefaultTimeout(4000);
      const faults = [];
      page.on("pageerror", (err) => faults.push(err.message));
      await page.route("**/*", (route) => {
        const url = new URL(route.request().url());
        if (url.origin !== "https://local.test") return route.abort();
        const file = url.pathname.endsWith("/")
          ? url.pathname + "index.html"
          : url.pathname;
        return route.fulfill({ path: path.join(__dirname, "..", file) });
      });
      const button = (name) => page.getByRole("button", { name, exact: true });
      const step = (i) => page.locator("#steps button").nth(i).click();
      const shot = async (name) => {
        if (process.env.SHOTS)
          await page.screenshot({
            path: path.join(process.env.SHOTS, name + width + ".png"),
          });
        assert.equal(
          await page.evaluate(() => document.documentElement.scrollWidth),
          width,
          name,
        );
      };
      await page.goto("https://local.test/packaging/labels/");
      if (await page.isVisible('[data-decision="deny"]'))
        await page.click('[data-decision="deny"]');
      await shot("entry");
      await page
        .getByRole("link", { name: "Label Studio", exact: true })
        .click();
      if (await page.isVisible('[data-decision="deny"]'))
        await page.click('[data-decision="deny"]');
      await shot("studio");
      await button("On jar").click();
      await page.waitForSelector("#mock canvas");
      await button("Flat label").click();
      await button("Circle").click();
      await button("mm").click();
      assert.equal(await page.locator(".dim input").inputValue(), "76.2");
      await page.locator(".dim input").fill("0");
      await step(1);
      assert.match(await page.innerText("#error"), /positive/);
      await page.locator(".dim input").fill("76.2");
      await button("in").click();
      await button("Rounded rectangle").click();
      await button("Help me choose").click();
      await page.selectOption("#g3", { label: "Frozen" });
      await page.locator("#modal .primary").click();
      await page.click("#apply");
      assert.match(await page.innerText("#panel"), /Confirm the shape/);
      await step(1);
      await shot("material");
      await page.locator("#panel summary").click();
      await page.getByText("Frozen", { exact: true }).click();
      await page.getByText("Dry indoor", { exact: true }).click();
      await page.click("#summary");
      assert.doesNotMatch(await page.innerText("#modal"), /Frozen/);
      await button("Edit selections").click();
      await step(2);
      await page.getByText("Spot gloss UV", { exact: true }).click();
      await shot("print");
      await step(3);
      await page.getByLabel("Exact quantity").fill("4500");
      await page.keyboard.press("Tab");
      await page.keyboard.press("3");
      await page.locator("#panel .primary").click();
      await page.click("#summary");
      assert.match(await page.innerText("#modal"), /1,500 each/);
      await button("Edit selections").click();
      await step(3);
      await page.getByLabel("Number of designs").fill("0");
      assert.doesNotMatch(await page.innerText("#allocation"), /∞|NaN/);
      await page.getByLabel("Exact quantity").fill("10000");
      await page.getByLabel("Number of designs").fill("2");
      await page.keyboard.press("Tab");
      await page.getByLabel(/^Split/).selectOption({ label: "Custom" });
      await page.getByLabel("Design 1", { exact: true }).fill("6400");
      await step(4);
      assert.match(await page.innerText("#error"), /exact total/);
      await page.getByLabel("Design 2", { exact: true }).fill("3600");
      await page.click("#uinfo");
      await shot("wind");
      await page.locator("#windGuide .windrow button").nth(2).click();
      await step(4);
      await page.getByLabel("Delivery city and country").fill("Seattle, US");
      await page.getByLabel("Project notes").fill("Keep <original> & proof.");
      await shot("delivery");
      await page.locator("#panel .primary").click();
      await page.waitForSelector("#modal .outputs button:enabled");
      const summary = await page.innerText("#modal");
      for (const part of [
        "6,400 / 3,600",
        "Freezer-grade",
        "Spot gloss UV",
        "Outside / Right first",
        "Seattle, US",
        "Keep <original> & proof.",
      ])
        assert.ok(summary.includes(part), part);
      await shot("summary");
      const files = [];
      for (const btn of await page.locator("#modal .outputs button").all()) {
        const ready = page.waitForEvent("download");
        await btn.click();
        const dl = await ready;
        if (process.env.SHOTS)
          await dl.saveAs(path.join(process.env.SHOTS, dl.suggestedFilename()));
        files.push(require("node:fs").readFileSync(await dl.path()));
      }
      assert.equal(files[0].subarray(0, 5).toString(), "%PDF-");
      assert.ok(
        files[1]
          .toString()
          .replace(/\s/g, "")
          .includes(files[0].toString("base64")),
      );
      await button("Edit selections").click();
      await step(3);
      await page.getByLabel(/^Format/).selectOption({ label: "Sheets" });
      await page.click("#summary");
      assert.doesNotMatch(
        await page.innerText("#modal"),
        /Unwind|Labels per roll/,
      );
      await button("Edit selections").click();
      await step(2);
      await page.getByLabel(/^Printing/).selectOption({ label: "Blank" });
      await page.click("#summary");
      assert.doesNotMatch(
        await page.innerText("#modal"),
        /Spot gloss UV|Print-ready artwork|PDF proof/,
      );
      await page.waitForSelector("#modal .outputs button:enabled");
      // A queued close event from a previous dialog must not cancel a new PDF.
      await page.evaluate(() => {
        document.getElementById("modal").close();
        document.getElementById("summary").click();
      });
      await page.waitForSelector("#modal .outputs button:enabled");
      assert.equal(
        await page.locator("#modal .outputs button:enabled").count(),
        2,
      );
      assert.deepEqual(faults, []);
      console.log("PASS", width);
      await page.close();
    }
  } finally {
    await browser.close();
  }
})();
