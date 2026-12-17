// Run against the local preview. Intercept draft requests before any email app opens.
const assert = require("node:assert/strict");
const { chromium } = require("playwright");
const baseURL = process.env.TEST_URL || "http://127.0.0.1:8775";
(async () => {
  const browser = await chromium.launch({ executablePath: process.env.CHROMIUM_PATH });
  try {
    for (const width of [390, 1440]) {
      const page = await browser.newPage({baseURL,viewport:{width,height:850},reducedMotion:"reduce"});
      page.setDefaultTimeout(4000);
      const faults = [];
      page.on("pageerror", err => faults.push(err.message));
      await page.route("**/*", route => new URL(route.request().url()).origin === new URL(baseURL).origin
        ? route.continue() : route.abort());
      await page.addInitScript(() => { window.open = url => {window.draft = url;}; });
      await page.goto("/");
      await page.click(".match-invite a");
      await page.waitForSelector("#match-fields");
      assert.equal(await page.locator(".request-item").count(),0);
      await page.fill('[name="current"]', "Jar & black lid");
      await page.fill('[name="keep"]', "Existing neck");
      await page.fill('[name="change"]', "Lower case count");
      await page.goto("/formats/straight-sided-glass-jar/");
      await page.click('.product-detail-hero a[href*="mode=match"]');
      await page.waitForSelector(".request-item");
      assert.equal(await page.locator(".request-item").count(),1);
      assert.equal(await page.inputValue("[name=current]"),"Jar & black lid");
      const row = page.locator(".request-item input");
      await row.first().fill("12000");
      await row.last().fill("212 ml, 12/case");
      await page.fill("[name=company]", "Example Co");
      await page.fill("[name=destination]", "Montréal, Canada");
      await page.reload();
      assert.equal(await row.first().inputValue(),"12000");
      assert.equal(await row.last().inputValue(),"212 ml, 12/case");
      await page.click('[value="gmail"]');
      const draft = new URL(await page.evaluate(()=>window.draft));
      assert.match(draft.searchParams.get("su"),/Match my packaging/);
      const body = draft.searchParams.get("body");
      for (const value of ["LD-G01", "12000", "Jar & black lid", "Existing neck", "Lower case count", "212 ml, 12/case", "Montréal"]) assert(body.includes(value),value);
      await page.click('.brief-mode label:first-of-type span');
      assert(!(await page.isVisible("#match-fields")));
      await page.click('[value="gmail"]');
      const plain = new URL(await page.evaluate(()=>window.draft));
      assert(!plain.searchParams.get("body").includes("Existing neck"));
      assert(plain.searchParams.get("body").includes("212 ml, 12/case"));
      await page.click('.brief-mode label:last-of-type span');
      assert.equal(await page.inputValue("[name=keep]"),"Existing neck");
      await page.click(".brief-preview summary");
      await page.click(".clear-brief");
      assert.equal(await row.last().inputValue(),"");
      assert.equal(await page.inputValue("[name=current]"),"");
      assert(!(await page.isVisible("#match-fields")));
      await page.goto("/packaging/labels/");
      await page.click('.category-hero a[href*="mode=match"]');
      await page.waitForSelector("#match-fields");
      assert.equal(await page.inputValue("[name=family]"),"Labels");
      await page.waitForSelector("#match-fields");
      assert.deepEqual(faults, []);
      console.log("PASS: match entry, saved spec, draft, mode isolation and clearing at",width);
      await page.close();
    }
  } finally { await browser.close(); }
})();
