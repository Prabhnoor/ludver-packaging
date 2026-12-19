(() => {
  "use strict";
  const year = document.getElementById("year");
  if (year) year.textContent = String(new Date().getFullYear());

  const policyIndex = document.querySelector(".policy-index");
  if (policyIndex) {
    const compact = matchMedia("(max-width: 760px), (max-height: 540px)");
    policyIndex.open = !compact.matches;
    compact.addEventListener("change", () => { policyIndex.open = !compact.matches; });
  }

  // A failed lazy image can remain broken after a transient request failure.
  // Give local catalogue photos one fresh request, including failures before defer ran.
  const retryPhoto = (img) => {
    if (!(img instanceof HTMLImageElement) || !img.getAttribute("src")?.startsWith("/assets/catalogue/")) return;
    const url = new URL(img.src);
    if (url.searchParams.has("retry")) return;
    url.searchParams.set("retry", "1");
    setTimeout(() => {
      if (img.isConnected && !img.naturalWidth) img.src = url.pathname + url.search;
    }, 350);
  };
  document.addEventListener("error", (event) => retryPhoto(event.target), true);
  document.querySelectorAll('img[src^="/assets/catalogue/"]').forEach((img) => {
    if (img.complete && !img.naturalWidth) retryPhoto(img);
  });

  document.querySelectorAll("[data-gallery]").forEach((gallery) => {
    const choices = gallery.querySelector(".gallery-choices");
    const image = gallery.querySelector(".gallery-stage img");
    const caption = gallery.querySelector(".image-disclosure");
    choices.hidden = false;
    choices.querySelectorAll("button").forEach((button) => {
      button.addEventListener("click", () => {
        const thumb = button.querySelector("img");
        choices.querySelector('[aria-pressed="true"]').setAttribute("aria-pressed", "false");
        button.setAttribute("aria-pressed", "true");
        image.classList.toggle("portrait-view", thumb.getAttribute("height") / thumb.getAttribute("width") > 1.04);
        image.src = thumb.getAttribute("src");
        image.alt = thumb.alt;
        caption.textContent = button.dataset.caption;
      });
    });
  });

  const menu = document.querySelector(".page-nav");
  const menuToggle = document.querySelector(".menu-toggle");
  const packaging = menu?.querySelector(".packaging-menu");
  const trigger = packaging?.querySelector("summary");
  if (menu && menuToggle && packaging && trigger) {
    menu.dataset.enhanced = "true";
    menuToggle.hidden = false;
    const closeMenu = () => {
      packaging.open = false;
      menu.classList.remove("is-open");
      menuToggle.setAttribute("aria-expanded", "false");
    };
    menuToggle.addEventListener("click", () => {
      if (menu.classList.contains("is-open")) return closeMenu();
      menu.classList.add("is-open");
      menuToggle.setAttribute("aria-expanded", "true");
    });
    trigger.addEventListener("keydown", (event) => {
      if (event.key !== "ArrowDown") return;
      event.preventDefault();
      packaging.open = true;
      packaging.querySelector("a").focus();
    });
    document.addEventListener("keydown", (event) => {
      if (event.key !== "Escape") return;
      if (packaging.open) {
        packaging.open = false;
        trigger.focus();
      } else if (menu.classList.contains("is-open")) {
        closeMenu();
        menuToggle.focus();
      }
    });
    const dismissOutside = (event) => {
      if (!packaging.contains(event.target)) packaging.open = false;
      if (!menu.contains(event.target) && !menuToggle.contains(event.target))
        closeMenu();
    };
    document.addEventListener("click", dismissOutside);
    document.addEventListener("focusin", dismissOutside);
    matchMedia("(max-width: 900px)").addEventListener("change", closeMenu);
    window.addEventListener("pageshow", (event) => {
      if (event.persisted) closeMenu();
    });
  }

  // Preserve links shared while Ludver was a single-page website.
  if (location.pathname === "/") {
    const destinations = {
      "#quote": "/quote/",
      "#packaging": "/packaging/",
      "#systems": "/industries/",
      "#process": "/how-we-work/",
      "#offices": "/about/#offices",
    };
    if (destinations[location.hash]) {
      location.replace(destinations[location.hash]);
      return;
    }
  }

  const core = window.LudverRequest;
  const products = (window.LUDVER_CATALOGUE?.categories || []).flatMap(
    (category) =>
      category.products.map((p) => ({ ...p, category: category.title })),
  );
  const productMap = new Map(products.map((p) => [p.id, p]));
  const validIDs = new Set(productMap.keys());
  if (!core) return;
  const key = "ludver_request_v1";
  let request = [];
  let storageAvailable = true;
  try {
    request = core.normalise(
      JSON.parse(sessionStorage.getItem(key) || "[]"),
      validIDs,
    );
  } catch {
    storageAvailable = false;
  }
  const persist = () => {
    try {
      sessionStorage.setItem(key, JSON.stringify(request));
      storageAvailable = true;
      return true;
    } catch {
      storageAvailable = false;
      return false;
    }
  };
  const params = new URLSearchParams(location.search);
  if (location.pathname === "/quote/" && validIDs.has(params.get("product"))) {
    const wasSelected = request.some((item) => item.id === params.get("product"));
    request = core.add(request, params.get("product"), validIDs);
    if (!wasSelected) window.ludverEvent?.("quote_item_added");
    persist();
    const consumedURL = new URL(location.href);
    consumedURL.searchParams.delete("product");
    history.replaceState(null, "", consumedURL);
  }
  const globalStatus = document.querySelector(".selection-status");
  function announce(text, link = false) {
    if (!globalStatus) return;
    globalStatus.replaceChildren(document.createTextNode(text));
    if (link) {
      const a = document.createElement("a");
      a.href = "/quote/";
      a.textContent = "View request";
      globalStatus.append(a);
    }
  }
  // Quote details stay in this tab, never in a link or analytics event.
  const plan = document.querySelector("[data-plan]");
  let savePlan = () => {};
  if (plan && storageAvailable) {
    const id = plan.dataset.plan;
    const input = plan.querySelector("input");
    const material = plan.querySelector("select");
    const saved = request.find(row => row.id === id);
    const message = plan.querySelector(".plan-status");
    // Preserve free-form specifications edited on the quote page.
    const previous = saved?.spec || "";
    const choice = [...material.options].find(o => o.value && (previous === o.value || previous.endsWith(" · " + o.value)));
    input.value = choice ? previous.slice(0, Math.max(0, previous.length - choice.value.length - 3)) : previous;
    if (choice) material.value = choice.value;
    plan.querySelector(".buyer-input").hidden = false;
    const validate = () => {
      const spec = [input.value.trim(), material.value].filter(Boolean).join(" · ");
      message.textContent = spec.length > 180 ? "Shorten your notes by " + (spec.length - 180) + " characters to include the material." : "";
      input.setCustomValidity(message.textContent);
      return spec;
    };
    let changed = false;
    const fields = plan.querySelector(".buyer-input");
    fields.addEventListener("input", () => { changed = true; validate(); });
    const calculator = plan.querySelector(".wrap-calc");
    if (calculator) {
      calculator.hidden = false;
      if (location.hash === "#calculator") calculator.open = true;
      const result = calculator.querySelector("output");
      const apply = calculator.querySelector("button");
      const [diameter, height, gap] = calculator.querySelectorAll("input");
      const units = calculator.querySelector("select");
      let size = "";
      function calculate() {
        const d = diameter.valueAsNumber, h = height.valueAsNumber, g = gap.valueAsNumber;
        const width = Math.PI * d - g;
        const round = x => Number(x.toFixed(units.value === "mm" ? 2 : 3));
        const valid = d > 0 && h > 0 && g >= 0 && isFinite(width) && round(width) > 0 && round(h) > 0;
        size = valid ? round(width) + " × " + round(h) + " " + units.value : "";
        result.textContent = valid ? "Estimated size • " + size :
          width <= 0 && d > 0 ? "The gap must be smaller than the circumference." : "Enter positive dimensions and a gap of zero or more.";
        apply.disabled = !valid;
      }
      units.addEventListener("change", () => {
        const scale = units.value === "mm" ? 25.4 : 1 / 25.4;
        for (const field of [diameter, height, gap]) {
          if (field.value) field.value = Number((field.valueAsNumber * scale).toFixed(6));
          field.placeholder = "";
        }
        calculate();
      });
      calculator.addEventListener("input", event => { if (event.target !== units) calculate(); });
      apply.addEventListener("click", () => {
        if (!size) return;
        const notes = input.value.trim();
        const remainder = notes.replace(/^[0-9.]+ × [0-9.]+ (mm|in)(, |$)/, "");
        const combined = [size, remainder].filter(Boolean).join(", ");
        if (combined.length > input.maxLength) {
          message.textContent = "Shorten your notes to make room for the size.";
          return;
        }
        input.value = combined;
        input.dispatchEvent(new Event("input", {bubbles:true}));
        input.dispatchEvent(new Event("change", {bubbles:true}));
        calculator.open = false;
        input.focus();
      });
    }
    savePlan = () => {
      const spec = validate();
      if (!input.reportValidity()) return false;
      const item = request.find(row => row.id === id);
      if (item && (changed || !item.spec)) {
        item.spec = spec;
        if (!persist()) message.textContent = "Your browser could not save this size. Include it in the quote notes.";
      }
      return true;
    };
    for (const link of plan.closest(".product-detail-hero").parentElement.querySelectorAll('a[href*="?product=' + id + '"]')) {
      link.addEventListener("click", event => {
        if (!input.reportValidity()) { event.preventDefault(); return; }
        if (!request.some(row => row.id === id)) window.ludverEvent?.("quote_item_added");
        request = core.add(request, id, validIDs);
        savePlan();
        updateCounts();
      });
    }
    fields.addEventListener("change", () => {
      if (request.some(row => row.id === id)) savePlan();
    });
  }
  function updateCounts() {
    document.querySelectorAll(".request-count").forEach((el) => {
      el.textContent = String(request.length);
      el.hidden = request.length === 0;
      el.setAttribute("aria-label", `${request.length} selected formats`);
    });
    document.querySelectorAll("[data-add-product]").forEach((button) => {
      const selected = request.some(
        (item) => item.id === button.dataset.addProduct,
      );
      button.hidden = false;
      button.disabled = selected;
      button.textContent = selected ? "Added to request ✓" : "Add to request +";
      const product = productMap.get(button.dataset.addProduct);
      if (product)
        button.setAttribute(
          "aria-label",
          `${selected ? "Added to request" : "Add to request"}: ${product.name}`,
        );
    });
    const total = document.querySelector(".request-total");
    if (total) total.textContent = String(request.length);
  }
  document.querySelectorAll("[data-add-product]").forEach((button) => {
    button.addEventListener("click", () => {
      const id = button.dataset.addProduct;
      if (!validIDs.has(id)) return;
      if (id === plan?.dataset.plan && !plan.querySelector("input").reportValidity()) return;
      request = core.add(request, id, validIDs);
      if (id === plan?.dataset.plan) savePlan();
      if (!persist()) {
        location.href = "/quote/?product=" + encodeURIComponent(id);
        return;
      }
      updateCounts();
      window.ludverEvent?.("quote_item_added");
      announce(productMap.get(id).name + " added. ", true);
    });
  });
  updateCounts();
  window.addEventListener("pageshow", (event) => {
    if (!event.persisted || !storageAvailable) return;
    try {
      request = core.normalise(
        JSON.parse(sessionStorage.getItem(key) || "[]"),
        validIDs,
      );
      updateCounts();
      if (document.getElementById("request-items")) {
        renderRequest();
        updatePreview();
      }
    } catch {
      /* Keep the current selection if browser storage becomes unavailable. */
    }
  });

  const planner = document.querySelector("[data-planner]");
  if (planner) {
    planner.hidden = false;
    const { format, designs } = planner.elements;
    const output = planner.querySelector("output");
    const link = planner.querySelector("a");
    const update = () => {
      const option = format.selectedOptions[0];
      const units = Number(option.dataset.units);
      const valid = designs.validity.valid;
      const n = designs.valueAsNumber;
      output.textContent = valid
        ? (units * n).toLocaleString("en-US") + " units total"
        : "Enter 1 to 999 whole designs";
      link.hidden = !valid;
      if (valid) link.href = "/quote/?" + new URLSearchParams({
        family: option.dataset.family,
        format: option.text + " · " + n + (n === 1 ? " design" : " designs") +
          " · Please confirm the minimum per design.",
        units: units * n + " units (planning estimate)",
      });
    };
    planner.addEventListener("submit", (event) => event.preventDefault());
    planner.addEventListener("input", update);
    update();
  }

  const filters = document.querySelector(".catalogue-filters");
  if (filters) {
    const cards = [...document.querySelectorAll("[data-catalogue-card]")];
    const count = document.querySelector(".result-count");
    const empty = document.querySelector(".empty-results");
    filters.hidden = false;
    filters.elements.search.value = (params.get("search") || "").slice(0, 100);
    const facets = [...filters.querySelectorAll("select")];
    for (const control of facets) {
      const value = params.get(control.name);
      if ([...control.options].some(o => o.value === value)) control.value = value;
    }
    const examples = document.querySelector(".search-examples");
    if (examples) examples.hidden = false;
    const grid = cards[0].parentElement;
    const tokens = (value) => (value.toLowerCase().match(/[\p{L}\p{N}]+/gu) || [])
      .map(word => word.replace(/ies$/, "y").replace(/(box|pouch|brush)es$/, "$1")
        .replace(/([^s])s$/, "$1").replace(/^standup$/, "doypack"));
    const primaryTypes = new Map([
      ["jar", ["glass-containers", "plastic-containers"]],
      ["bottle", ["glass-containers", "plastic-containers"]],
      ["pouch", ["pouches-rollstock", "protective-packaging"]],
      ["bag", ["pouches-rollstock", "protective-packaging"]],
      ["carton", ["cartons-boxes"]],
      ["box", ["cartons-boxes", "tin-containers", "protective-packaging"]],
      ["mailer", ["protective-packaging", "cartons-boxes"]],
    ]);
    const index = cards.map(card => ({
      card, name: tokens(card.dataset.name), aliases: tokens(card.dataset.aliases),
      text: tokens(card.dataset.search),
    }));
    const apply = () => {
      const search = filters.elements.search.value.trim().toLowerCase();
      const terms = tokens(search.replace(/aluminium/g, "aluminum").replace(/in[ -]mould/g, "in mold")).filter(t => !["custom", "packaging", "for", "with", "and"].includes(t));
      const family = filters.elements.category?.value || "";
      const material = filters.elements.material?.value;
      const feature = filters.elements.feature?.value;
      let visible = 0;
      const accessory = terms.some(t =>
        ["label", "cap", "lid", "divider", "sticker", "seal", "closure", "insert", "sleeve"].includes(t)
      );
      const labelsOnly = terms.some(t => t === "label" || t === "sticker");
      const hint = filters.elements.category && !family && (labelsOnly ? ["labels", "sleeves-bands"] :
        !accessory && primaryTypes.get(terms.find(t => primaryTypes.has(t))));
      const ranked = index.map(({card, name, aliases, text}) => {
        let score = 0;
        const show = (!family || card.dataset.category === family) &&
          (!hint || hint.includes(card.dataset.category)) &&
          (!material || card.dataset.materials.split("|").includes(material)) &&
          (!feature || card.dataset.features.split("|").includes(feature)) &&
          terms.every(term => {
            if (name.includes(term)) score += 10;
            else if (aliases.includes(term)) score += 6;
            else if (term === "pouch" && filters.elements.category && !family) return false;
            else if (text.includes(term)) score += 3;
            else if (term === "stick") return false;
            else if (term.length > 1 && [...name, ...aliases, ...text].some(w => w.startsWith(term))) score++;
            else return false;
            return true;
          });
        card.hidden = !show;
        if (show) visible++;
        return { card, score };
      });
      ranked.sort((a,b) => b.score - a.score).forEach(({card}, i) => {
        if (grid.children[i] !== card) grid.insertBefore(card, grid.children[i]);
      });
      empty.querySelector("a").href = search ?
        "/quote/?format=" + encodeURIComponent(search.slice(0,100)) : "/quote/";
      count.textContent = `${visible} ${visible === 1 ? "example format" : "example formats"}`;
      empty.hidden = visible !== 0;
      const url = new URL(location.href);
      search
        ? url.searchParams.set("search", filters.elements.search.value.trim())
        : url.searchParams.delete("search");
      for (const {name, value} of facets) {
        if (value) url.searchParams.set(name, value);
        else url.searchParams.delete(name);
      }
      history.replaceState(null, "", url);
    };
    filters.addEventListener("input", apply);
    filters.addEventListener("change", apply);
    filters.addEventListener("submit", (event) => {
      event.preventDefault();
      apply();
    });
    filters.addEventListener("reset", () => {
      setTimeout(apply, 0);
    });
    apply();
  }

  const email = String(window.LUDVER_SITE?.enquiryAddress || "").trim();
  if (!/^[^\s@]+@[^\s@]+\.[^\s@]+$/.test(email)) return;
  const subject = String(
    window.LUDVER_SITE?.enquirySubject || "[LUDVER] Packaging Project",
  );
  document.querySelectorAll("[data-enquiry]").forEach((link) => {
    link.href = core.draftURLs(email, subject, "").gmail;
    link.target = "_blank";
    link.rel = "noopener noreferrer";
  });
  const form = document.getElementById("briefForm");
  const status = document.getElementById("status");
  if (!form || !status) return;
  form.hidden = false;
  const briefKey = "ludver_brief_v1";
  const fieldLimits = {
    mode: 5,
    current: 220,
    keep: 400,
    change: 400,
    company: 100,
    family: 100,
    quantity: 70,
    annual_usage: 70,
    destination: 120,
    timing: 70,
    currency: 60,
    details: 1500,
  };
  try {
    const saved = JSON.parse(sessionStorage.getItem(briefKey) || "{}");
    if (saved && typeof saved === "object") {
      Object.entries(fieldLimits).forEach(([name, max]) => {
        if (typeof saved[name] !== "string") return;
        const field = form.elements[name];
        const value = saved[name].slice(0, max);
        if (
          field.tagName !== "SELECT" ||
          [...field.options].some((option) => option.value === value)
        )
          field.value = value;
      });
    }
  } catch {
    /* The brief still works without saved form fields. */
  }
  const familyParam = params.get("family") === "Pouches and rollstock" ? "Pouches & Bags" : params.get("family");
  if (
    familyParam &&
    [...form.elements.family.options].some(
      (option) => option.value === familyParam,
    )
  )
    form.elements.family.value = familyParam;
  else if (request.length && (!form.elements.family.value || validIDs.has(params.get("product"))))
    form.elements.family.value = "My selected formats";
  if (params.get("industry") && !form.elements.details.value)
    form.elements.details.value =
      "Industry: " + params.get("industry").slice(0, 100) + "\n";
  const requestedFormat = params.get("format")?.trim().slice(0, 160);
  if (requestedFormat) {
    const detail = form.elements.details;
    const note = "Packaging request: " + requestedFormat;
    if (!detail.value.includes(note) && detail.value.length + note.length < fieldLimits.details)
      detail.value = (detail.value + "\n" + note).trim();
    const quantity = form.elements.quantity;
    if (params.has("units") && (!quantity.value || quantity.value.endsWith(" (planning estimate)")))
      quantity.value = params.get("units").slice(0, fieldLimits.quantity);
  }
  if (params.has("family") || params.has("industry") || requestedFormat) {
    const consumedURL = new URL(location.href);
    consumedURL.searchParams.delete("family");
    consumedURL.searchParams.delete("industry");
    consumedURL.searchParams.delete("format");
    consumedURL.searchParams.delete("units");
    history.replaceState(null, "", consumedURL);
  }

  const preview = document.createElement("details");
  preview.className = "brief-preview";
  const summary = document.createElement("summary");
  summary.textContent = "Review or copy the full brief";
  const previewText = document.createElement("textarea");
  previewText.readOnly = true;
  previewText.setAttribute("aria-label", "Full packaging brief");
  previewText.rows = 12;
  const copyButton = document.createElement("button");
  copyButton.type = "button";
  copyButton.className = "draft-alternative";
  copyButton.textContent = "Copy brief";
  preview.append(summary, previewText, copyButton);
  form.append(preview);
  const fullBrief = () =>
    core.brief(request, productMap, Object.fromEntries(new FormData(form)));
  const updatePreview = () => {
    previewText.value = fullBrief();
  };
  copyButton.addEventListener("click", async () => {
    updatePreview();
    try {
      await navigator.clipboard.writeText(previewText.value);
      window.ludverEvent?.("quote_brief_copied", mode.value);
      status.textContent =
        "Brief copied. Paste it into your email, review it and send it to contact us.";
    } catch {
      previewText.focus();
      previewText.select();
      status.textContent =
        "Select and copy the brief above, then paste it into your email.";
    }
  });
  const saveBrief = () => {
    updatePreview();
    try {
      const values = Object.fromEntries(
        Object.keys(fieldLimits).map((name) => [
          name,
          form.elements[name].value.slice(0, fieldLimits[name]),
        ]),
      );
      sessionStorage.setItem(briefKey, JSON.stringify(values));
    } catch {
      /* Saving is optional; the current brief stays usable. */
    }
  };
  const mode = form.elements.mode;
  const choices = document.querySelector(".brief-mode");
  const guide = document.querySelector(".match-help");
  const wide = matchMedia("(min-width: 901px)");
  guide.open = wide.matches;
  wide.addEventListener("change", () => { guide.open = wide.matches; });
  const matchFields = document.getElementById("match-fields");
  const title = document.getElementById("brief-title");
  const defaultTitle = title.textContent;
  choices.hidden = false;
  function showMode() {
    const matching = mode.value === "match";
    title.textContent = matching ? "Match my packaging." : defaultTitle;
    matchFields.hidden = matchFields.disabled = !matching;
    guide.hidden = !matching;
    form.elements.details.placeholder = matching
      ? "Any other requirements, such as filling conditions or delivery instructions?"
      : "What are you packing? Include dimensions, finishes or the problem to solve.";
    const url = new URL(location.href);
    if (matching) url.searchParams.set("mode", "match");
    else url.searchParams.delete("mode");
    history.replaceState(null, "", url);
  }
  if (["new", "match"].includes(params.get("mode"))) mode.value = params.get("mode");
  choices.addEventListener("change", () => {
    showMode();
    saveBrief();
    status.textContent = "";
  });
  showMode();
  form.addEventListener("input", saveBrief);
  function onFirstEdit() {
    form.removeEventListener("input", onFirstEdit);
    document.getElementById("request-items")?.removeEventListener("input", onFirstEdit);
    window.ludverEvent?.("quote_start", mode.value);
  }
  form.addEventListener("input", onFirstEdit);
  document.getElementById("request-items")?.addEventListener("input", onFirstEdit);
  if (requestedFormat || params.has("mode") || familyParam || params.has("industry")) saveBrief();
  const clearBrief = document.createElement("button");
  clearBrief.type = "button";
  clearBrief.className = "draft-alternative clear-brief";
  clearBrief.textContent = "Clear saved form fields";
  clearBrief.addEventListener("click", () => {
    form.reset();
    request.forEach((entry) => {
      entry.quantity = "";
      delete entry.spec;
    });
    persist();
    renderRequest();
    showMode();
    if (request.length) form.elements.family.value = "My selected formats";
    try {
      sessionStorage.removeItem(briefKey);
    } catch {
      /* No saved data to clear. */
    }
    updatePreview();
    status.textContent =
      "Form fields cleared. Your selected formats remain in the request.";
  });
  preview.append(clearBrief);
  function renderRequest() {
    const container = document.getElementById("request-items");
    const empty = document.querySelector(".request-empty");
    if (!container) return;
    container.replaceChildren();
    empty.hidden = request.length !== 0;
    const selectedOption = [...form.elements.family.options].find(
      (option) => option.value === "My selected formats",
    );
    selectedOption.disabled = request.length === 0;
    if (!request.length && form.elements.family.value === "My selected formats")
      form.elements.family.value = "";
    for (const entry of request) {
      const product = productMap.get(entry.id);
      const row = document.createElement("article");
      row.className = "request-item";
      const image = document.createElement("img");
      image.src = "/assets/catalogue/" + (product.imageSlug || product.slug) + ".webp";
      image.alt = "";
      image.width = 72;
      image.height = 72;
      const detail = document.createElement("div");
      const ref = document.createElement("small");
      ref.textContent = product.id;
      const link = document.createElement("a");
      link.href = "/formats/" + product.slug + "/";
      link.textContent = product.name;
      const label = document.createElement("label");
      label.textContent = "Quantity per order";
      const qty = document.createElement("input");
      qty.value = entry.quantity;
      qty.maxLength = 70;
      qty.placeholder = "Estimate or not sure";
      qty.setAttribute("aria-label", "Quantity per order for " + product.name);
      qty.addEventListener("input", () => {
        entry.quantity = qty.value.slice(0, 70);
        persist();
        updatePreview();
      });
      label.append(qty);
      const remove = document.createElement("button");
      remove.type = "button";
      remove.className = "remove-format";
      remove.textContent = "Remove";
      remove.setAttribute("aria-label", "Remove " + product.name);
      remove.addEventListener("click", () => {
        request = request.filter((item) => item.id !== entry.id);
        persist();
        renderRequest();
        updateCounts();
        updatePreview();
        status.textContent = product.name + " removed from your request.";
        const next = container.querySelector(".remove-format");
        if (next) next.focus();
        else form.elements.company.focus();
      });
      const specLabel = document.createElement("label");
      specLabel.textContent = product.specLabel;
      const spec = document.createElement("input");
      spec.maxLength = 180;
      spec.placeholder = "If known";
      spec.value = entry.spec || "";
      spec.addEventListener("input", () => {
        entry.spec = spec.value;
        persist();
        updatePreview();
      });
      specLabel.append(spec);
      detail.append(ref, link, label, specLabel, remove);
      row.append(image, detail);
      container.append(row);
    }
    if (!storageAvailable)
      document.querySelector(".selection-help").textContent =
        "Your browser has not saved this selection. Include the format reference in your email brief.";
  }
  renderRequest();
  updatePreview();
  form.addEventListener("submit", (event) => {
    event.preventDefault();
    updatePreview();
    const body = fullBrief();
    const channel = event.submitter?.value === "mailto" ? "mailto" : "gmail";
    const draftSubject = mode.value === "match" ? subject + " — Match my packaging" : subject;
    const url = core.draftURLs(email, draftSubject, body)[channel];
    // Long request lists can exceed email-handler URL limits; the complete text remains available.
    if (url.length > (channel === "mailto" ? 4000 : 7500)) {
      preview.open = true;
      previewText.focus();
      previewText.select();
      status.textContent =
        "This is a long brief. Copy the full text above into your email, or open a blank Gmail draft using the link below.";
      return;
    }
    window.ludverEvent?.("quote_draft_requested", mode.value, channel);
    if (channel === "mailto") {
      location.href = url;
      status.textContent =
        "Email draft requested. Review and send it in your email app to contact us. If no app opens, use Gmail or copy the brief.";
    } else {
      window.open(url, "_blank", "noopener,noreferrer");
      status.textContent =
        "Gmail draft requested in a new tab. Review, attach references and send it there to contact us. If it did not open, use your email app or copy the brief.";
    }
  });
})();
