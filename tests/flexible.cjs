// Local-only catalogue journey. No email client or external requests.
const assert = require("node:assert/strict");
const {chromium} = require("playwright");
const data = require("../catalogue-data.json");
const baseURL = process.env.TEST_URL || "http://127.0.0.1:8775";
const families = data.categories.filter(c => c.products[0].measures);
const all = families.flatMap(c => c.products);

(async () => {
  assert.equal(families.length,4);
  assert.equal(all.length,32);
  const browser = await chromium.launch({executablePath:process.env.CHROMIUM_PATH});
  try {
    for (let width of [375, 1360]) {
      const page = await browser.newPage({baseURL, viewport:{width,height:800}, reducedMotion:"reduce"});
      page.setDefaultTimeout(4200);
      const faults = [];
      page.on("pageerror",e=>faults.push(e.message));
      page.on("response",r=>{if(r.status()>=400) faults.push(r.url());});
      await page.route("**/*", route => new URL(route.request().url()).origin === new URL(baseURL).origin ? route.continue() : route.abort());
      const noOverflow = async () => assert(await page.evaluate(()=>document.documentElement.scrollWidth <= innerWidth+1), page.url());
      await page.goto("/");
      if(width<900) await page.click(".menu-toggle");
      await page.click(".packaging-menu summary");
      await page.click("#flex-heading");
      const search = page.locator("input[name=search]");
      const found = page.locator(".product-card:visible h3");
      assert.equal(await found.count(),32);
      for (let product of all) {
        await search.fill(product.name);
        assert.equal(await found.first().innerText(),product.name);
        assert.equal(product.example.length,product.measures.length);
      }
      await search.fill("");
      for(const key of ["material","feature"]){
        const facet = page.locator("select[name="+key+"]");
        for(const v of await facet.locator("option").evaluateAll(list=>list.map(e=>e.value).filter(Boolean))) {
          await facet.selectOption(v);
          assert.equal(await found.count(),all.filter(p=>p[key+"s"].includes(v)).length, v);
        }
        await facet.selectOption("");
      }
      await page.click('.flex-choices a[href="/packaging/labels/"]');
      for(const term of ["bottle","jar","adhesive","waterproof"]) {
        await search.fill(term);
        assert(await found.count()>0,term);
      }
      await search.fill("clear");
      await page.selectOption("[name=material]","BOPP");
      await page.selectOption("[name=feature]","White");
      await page.reload();
      assert.equal(await found.first().innerText(),"BOPP labels");
      await page.click(".filter-reset");
      await page.waitForFunction(()=>document.querySelectorAll(".product-card:not([hidden])").length===11);
      await page.click(".material-help summary");
      await noOverflow();
      await page.click('h3 a[href="/formats/bopp-labels/"]');
      await page.selectOption(".buyer-input select","BOPP");
      await page.click(".product-intro a.btn");
      const spec = page.locator(".request-item input").last();
      assert.equal(await spec.inputValue(),"BOPP");
      await page.click('.request-item a[href="/formats/bopp-labels/"]');
      assert.equal(await page.inputValue(".buyer-input input"),"");
      assert.equal(await page.inputValue(".buyer-input select"),"BOPP");
      await page.click(".wrap-calc summary");
      await page.fill("[name=diameter]","70");
      await page.fill("[name=height]","55");
      await page.fill("[name=gap]","250");
      assert(await page.isDisabled(".wrap-calc button"));
      await page.fill("[name=gap]","3");
      assert.match(await page.innerText(".wrap-calc output"),/216.91 × 55 mm/);
      await page.selectOption("[name=units]","in");
      assert.match(await page.innerText(".wrap-calc output"),/8.54 × 2.165 in/);
      await page.selectOption("[name=units]","mm");
      await noOverflow();
      await page.click(".wrap-calc button");
      await page.click(".product-intro a.secondary");
      await page.reload();
      assert.equal(await spec.inputValue(),"216.91 × 55 mm · BOPP");
      assert(await page.isVisible("#match-fields"));
      assert(!page.url().includes("216.91"));
      await noOverflow();
      for (const c of families) {
        await page.goto("/packaging/"+c.id+"/");
        await page.click(".measure-art");
        await noOverflow();
        await page.click(".flex-guide a");
        await page.waitForSelector("#match-fields");
        assert.equal(await page.inputValue("[name=family]"),c.title);
      }
      await page.goto("/packaging/");
      for (const q of ["shrink sleeve labels","in mould labels","flow wrap film","aluminium foil","wicketed bags"]) {
        await search.fill(q);
        assert(await found.count()>0,q);
      }
      assert.deepEqual(faults,[]);
      console.log("PASS", width, "menu, all formats and facets, calculator, sizing, match and quote persistence");
      await page.close();
    }
  } finally { await browser.close(); }
})();
