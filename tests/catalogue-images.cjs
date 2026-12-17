// Run against the local site with Playwright. Never submits a quote.
const { chromium } = require("playwright");
const assert = require("node:assert/strict");
const data = require("../catalogue-data.json");
const products = data.categories.flatMap((family) => family.products);
const photos = products.map((p) => "/assets/catalogue/" + (p.imageSlug || p.slug) + ".webp");
const pair = products.filter((p) => ["LD-R07", "LD-R08"].includes(p.id));
const baseURL = process.env.TEST_URL || "http://127.0.0.1:8775";
const category = "/packaging/protective-packaging/";

async function checkPhotos(page, selector, count) {
  const images = page.locator(selector);
  assert.equal(await images.count(), count, page.url());
  await images.evaluateAll(async (list) => {
    await Promise.all(list.map(async (img) => {
      img.loading = "eager";
      await img.decode();
      if (!img.naturalWidth || !img.naturalHeight) throw Error(img.src);
    }));
  });
}

(async () => {
  const browser = await chromium.launch({ executablePath: process.env.CHROMIUM_PATH });
  try {
    assert.equal(pair.length, 2);
    assert.equal(new Set(photos).size, products.length);
    for (const width of [1440, 390]) {
      const page = await browser.newPage({baseURL, viewport: { width, height: 920 }, reducedMotion: "reduce"});
      page.setDefaultTimeout(6000);
      const errors = [];
      page.on("response", (response) => {
        if (response.status() >= 400) errors.push(response.url());
      });
      page.on("requestfailed", (req) => errors.push(req.url()));
      page.on("pageerror", (err) => errors.push(err.message));
      await page.goto("/packaging/");
      await checkPhotos(page, ".product-image img", products.length);
      assert.deepEqual(await page.locator(".product-image img").evaluateAll(list =>
        list.map(img => img.getAttribute("src"))), photos);
      for (const family of data.categories) {
        await page.goto("/packaging/" + family.id + "/");
        await checkPhotos(page, ".category-hero-image img", 1);
        await checkPhotos(page, ".product-image img", family.products.length);
      }
      for (const item of pair) {
        await page.goto("/formats/" + item.slug + "/");
        await checkPhotos(page, ".product-detail-image img", 1);
        await page.click('.product-detail-hero [data-add-product="' + item.id + '"]');
      }
      await page.goto("/quote/");
      await checkPhotos(page, "#request-items img", pair.length);
      assert.deepEqual(errors, []);
      await page.close();
      console.log("Checked all product and family images, both detail pages and quote thumbnails at", width);
    }
    // Drop the first requests and verify recovery under normal lazy loading.
    const page = await browser.newPage({baseURL, reducedMotion:"reduce"});
    const attempts = new Map();
    for (const item of pair) {
      const path = "/assets/catalogue/" + (item.imageSlug || item.slug) + ".webp";
      await page.route("**" + path + "*", (route) => {
        const n = (attempts.get(path) || 0) + 1;
        attempts.set(path, n);
        return n === 1 ? route.abort("connectionreset") : route.continue();
      });
    }
    await page.goto(category);
    for (const item of pair) {
      const photo = page.locator('.product-image[href="/formats/' + item.slug + '/"] img');
      await photo.scrollIntoViewIfNeeded();
      await page.waitForFunction(img => img.complete && img.naturalWidth > 0,
        await photo.elementHandle(), {timeout: 5000});
    }
    assert.deepEqual([...attempts.values()], [2, 2]);
    console.log("Both affected photos recovered from an interrupted first request.");
  } finally {
    await browser.close();
  }
})();
