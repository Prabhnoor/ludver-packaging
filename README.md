# Ludver Packaging

The global company website at [ludver.com](https://ludver.com/), hosted on GitHub Pages as requested. One site serves all markets, with offices in San Francisco, Surrey and Linyi, Shandong.

## Structure and publishing

The repository contains 118 indexable static pages plus a custom 404: homepage, packaging directory, 11 families, a flexible packaging division and 80 example formats, industry overview/3 applications, process, about and quote pages, portfolio, FAQ, privacy policy, terms and conditions, two buying guides and a collection of ten articles with an index. Normal navigation uses independent URLs; there is no client-side router or backend dependency.

GitHub Pages publishes `main` from the repository root. Preserve `CNAME` and `.nojekyll`. The user explicitly requested continuing with GitHub hosting after being informed of its commercial-use restrictions. Do not migrate hosting or change DNS without a new instruction.

Edit `catalogue-data.json` for product-family/format content, `site-source/home-hero.html` for the approved homepage hero, and `tools/build_site.py` for shared layouts and other page content. Regenerate the committed HTML and browser data after source changes:

```sh
python3 tools/build_site.py
python3 tools/check_site.py
node tests/request-core.cjs
python3 -m http.server 8775 --bind 127.0.0.1
```

Open `http://127.0.0.1:8775/`. Generated HTML, `assets/catalogue-data.js` and `sitemap.xml` are committed so Pages needs no build step. Python's standard library is sufficient. Core brand styles are in `assets/styles.css`; multi-page/catalogue styles are in `assets/catalogue.css`. Bump `VERSION` in the generator when changing served CSS/JS/data.

## Catalogue and enquiries

The catalogue is an illustrative format library, not an inventory feed or a list of qualified stock SKUs. LD references identify example formats for enquiries. Exact materials, dimensions, compatibility, documentation, samples, quantities and terms must be confirmed for the specific application. New products need an appropriate concept or permitted supplier image at `assets/catalogue/{slug}.webp`, plus the relevant category image.

The Packaging dropdown groups Glass, Plastic, Tin and Closures and seals under Containers. Flexible Packaging & Labels groups Labels, Sleeves & Bands, Pouches & Bags and Films & Rollstock. Cartons and boxes and Protective packaging have individual links. The legacy pouches-rollstock URL retains Pouches & Bags. Printed rollstock retains its original product URL. Warehouse supplies is omitted from the dropdown and remains available through the full catalogue and quote flow. Each thumbnail uses the first format in that family. It works with native HTML. JavaScript adds mobile navigation, outside dismissal, Arrow Down and Escape. Search and family filters work in the browser. Selected format references, quantities and draft form fields persist across pages in this browser tab using `sessionStorage`. The quote page explains this and provides a control to clear saved form fields. Nothing is saved on a website server. The quote page allows reviewing/removing selections, entering quantities and preparing one email brief.

Enquiries open a Gmail draft or the visitor's email app. They **do not send a message**, upload attachments or submit/store form content on a website backend. Visitors review, attach references and send their email themselves. Long briefs can be copied in full rather than truncated to fit an email-handler URL. A blank Gmail link remains available without JavaScript. Optional Google Analytics runs on ludver.com after opt-in. See the [privacy notice](https://ludver.com/privacy-policy/#analytics).

## Search and measurement

Edit product metadata and guide links in `tools/seo.py`. The shared template generates Organization markup for the homepage and BreadcrumbList from the visible breadcrumb trail. The co-packer PDF is a blank worksheet for local use.

`assets/analytics.js` gates the Google-provided tag behind an affirmative choice. Keep enhanced measurement, Google signals and ad features off. Both data retention controls are set to two months and reset on new activity is off. The site sends one explicit page_view with static page data, the referrer origin and approved referral codes. The only business events are quote_item_added, quote_start, quote_brief_copied and quote_draft_requested. The two fixed Landbook ref codes map to design_profile and design_gallery with source land-book and medium referral. A draft records intent. Deduplicate actual enquiries in the inbox. Never pass user text, email links or full URLs into tracking. Run `node tests/analytics.cjs` before publishing changes.

The recipient and subject are configured in `site-config.js`. The generator derives the static fallback Gmail URL from that same configuration; regenerate pages after changing the address. The configured Ludver alias shares the existing Northam mailbox; domain verification, Gmail activation and alias setup are managed separately from the website. No phone or email address is displayed in page copy.

`assets/request-core.js` holds browser-independent request validation and draft-encoding logic; `assets/site.js` handles navigation, filters, session selections and the quote UI. Meaningful checks cover 80 actual format IDs, invalid/duplicate storage, quantity preservation and exact email encoding.

## Imagery and claims

The header, footer and organization markup use the primary Ludver vector in `assets/ludver-logo.svg` (980 × 340, no tagline). The tagline remains separate footer text. The homepage carton label uses the same SVG. Remove the `carton-label` class if the photo changes. The browser and touch icons use the folded L. Link previews use the same primary artwork centered on a 1200 × 630 ivory PNG. When updating it, use a fresh social image URL and refresh the PNGs at previously shared URLs. Keep the fillable co-packer worksheet in sync.

The approved hero and the original 9 category/62 format images are AI-generated illustrative packaging concepts, not photographs of customer orders or evidence of technical specifications. Category sheets illustrate the original four examples in each family. The 26 additional concept formats and ten editorial scenes were generated locally with FLUX.2-klein-4B. Full-resolution originals, prompts and image provenance are preserved outside this public repository in the dated Ludver website work folder. The four new tins use local FLUX.2-klein-4B concepts. Exact prompts, alternative styles and originals stay in the dated tin study outside this repository.

Do not imply owned factories, local inventory, warehousing services, certifications, performance, MOQ/lead-time guarantees or customer endorsements without verification. Office locations do not imply a warehouse or manufacturing site.

The private client machinery proposal remains separate in `Prabhnoor/ludver-machinery` at `machinery.ludver.com`. Never copy its source, internal strategy, client information, supplier identities or prospect lists into this public repository. No competitor assets are used.

## Editing resources

The 2026 collection uses editorial dates only. Edit the ten records in `tools/articles.py` with a full-size WebP and a 600px thumbnail per scene under `assets/articles`. Brands are illustrative concepts.

## Regional contacts

Edit office cards, regional mail links and the addresses in the organization markup in `tools/offices.py`. The quote and policy contact in `site-config.js` is separate.

## Website policies

Edit the website policies in `tools/legal_pages.py` and review the effective date before publishing. The contact address comes from `site-config.js`. Review the privacy wording whenever the hosting, analytics, storage or quote process changes.

## Portfolio

Add projects in display order to `LUDVER_PROJECTS` in `tools/resources.py`. Store the WebP as `assets/portfolio/key.webp`. Include the brand, format, intrinsic width and height, and alt text. The gallery uses 4:3 frames. Check that square photos show the entire package on mobile and desktop before publishing.

The eight order-planner quantities are per-design benchmarks from [Paking Duck](https://www.pakingduck.com/low-moq-custom-packaging). Keep attribution and qualification until Ludver issues its own confirmed minimums and lead times. Change the single MINIMUMS list for both the table and planner. Country choices vary by format. Do not use editorial concepts as production proof.

Each format has a sampleCheck for a physical check and a specLabel for its optional per-item quote field. The quote modes share the request list. The match form at /quote/?mode=match adds the current package, items to keep and requested changes to the email draft. Reference images must be attached in the email app. Edit site-source/quote.html for the form. Run node tests/packaging-match.cjs against the local server to check both modes.

The catalogue includes 12 supplementary packaging examples under assets/examples. The styled jar family leads the PET jar gallery. Informal views illustrate details and do not represent customer projects. Category heroView uses the same image record as a gallery. The gallery helper accepts optional product views with file (under assets/examples), width, height, alt and caption. Set leadWithExample to use a supporting image first. Only include approved public images in this repository. Do not claim tooling availability, application performance or compatibility without verification.

Add a search aliases string to each new catalogue record. The related-format map uses the short part of the LD code. Check pairings and sample requirements before publishing. The quote flow keeps session drafts. Estimates prefill an empty quantity and preserve any existing manual entry.

Use the optional imageSlug field when the photo filename differs from the format URL. Run `node tests/catalogue-images.cjs` to verify image decoding and recovery after a failed request.

Run the optional Playwright journeys with the server running using `node tests/resource-journeys.cjs`. Set TEST_URL or CHROMIUM_PATH when using a different port or browser executable.

## Flexible Packaging & Labels

Edit family guides, sizing examples and filter labels in tools/flexible.py and product facts in catalogue-data.json. The 18 new product drawings and two family images are explanatory illustrations. Example sizes are millimetres, converted to inches by the builder. They are neither tooling limits nor promises of supply. Confirm material combinations and trial details per project. Roll-wrap estimates assume a straight cylinder and a gap. Entered sizes and materials are stored as the existing per-item specification in session storage. Product selections and details go into the editable email brief only after a visitor chooses to prepare it.

Run node tests/flexible.cjs against the local server for search, facets, material round-trips, wrap estimates and family match forms at two screen sizes.
