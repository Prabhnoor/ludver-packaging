(() => {
  "use strict";
  const year = document.getElementById("year");
  if (year) year.textContent = String(new Date().getFullYear());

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
    request = core.add(request, params.get("product"), validIDs);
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
      request = core.add(request, id, validIDs);
      if (!persist()) {
        location.href = "/quote/?product=" + encodeURIComponent(id);
        return;
      }
      updateCounts();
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

  const filters = document.querySelector(".catalogue-filters");
  if (filters) {
    const cards = [...document.querySelectorAll("[data-catalogue-card]")];
    const count = document.querySelector(".result-count");
    const empty = document.querySelector(".empty-results");
    filters.hidden = false;
    filters.elements.search.value = (params.get("search") || "").slice(0, 100);
    const category = params.get("category") || "";
    if (
      [...filters.elements.category.options].some(
        (option) => option.value === category,
      )
    )
      filters.elements.category.value = category;
    const apply = () => {
      const search = filters.elements.search.value.trim().toLowerCase();
      // Match short terms at word starts so “tin” skips “coating” and “printing”.
      const tokens = (value) => value.split(/[^\p{L}\p{N}]+/u).filter(Boolean);
      const terms = tokens(search);
      const family = filters.elements.category.value;
      let visible = 0;
      cards.forEach((card) => {
        const words = tokens(card.dataset.search);
        const show =
          (!family || card.dataset.category === family) &&
          terms.every((term) =>
            term.length <= 3
              ? words.some((word) => word.startsWith(term))
              : card.dataset.search.includes(term),
          );
        card.hidden = !show;
        if (show) visible++;
      });
      count.textContent = `${visible} ${visible === 1 ? "example format" : "example formats"}`;
      empty.hidden = visible !== 0;
      const url = new URL(location.href);
      search
        ? url.searchParams.set("search", filters.elements.search.value.trim())
        : url.searchParams.delete("search");
      family
        ? url.searchParams.set("category", family)
        : url.searchParams.delete("category");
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
  const familyParam = params.get("family");
  if (
    familyParam &&
    [...form.elements.family.options].some(
      (option) => option.value === familyParam,
    )
  )
    form.elements.family.value = familyParam;
  else if (request.length && !form.elements.family.value)
    form.elements.family.value = "My selected formats";
  if (params.get("industry") && !form.elements.details.value)
    form.elements.details.value =
      "Industry: " + params.get("industry").slice(0, 100) + "\n";
  if (params.has("family") || params.has("industry")) {
    const consumedURL = new URL(location.href);
    consumedURL.searchParams.delete("family");
    consumedURL.searchParams.delete("industry");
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
      status.textContent =
        "Brief copied. Paste it into your email, review it and send it to contact us.";
    } catch {
      previewText.focus();
      previewText.select();
      status.textContent =
        "Select and copy the brief above, then paste it into your email.";
    }
  });
  form.addEventListener("input", () => {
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
  });
  const clearBrief = document.createElement("button");
  clearBrief.type = "button";
  clearBrief.className = "draft-alternative clear-brief";
  clearBrief.textContent = "Clear saved form fields";
  clearBrief.addEventListener("click", () => {
    form.reset();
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
      image.src = "/assets/catalogue/" + product.slug + ".webp";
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
      detail.append(ref, link, label, remove);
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
    const url = core.draftURLs(email, subject, body)[channel];
    // Long request lists can exceed email-handler URL limits; the complete text remains available.
    if (url.length > (channel === "mailto" ? 4000 : 7500)) {
      preview.open = true;
      previewText.focus();
      previewText.select();
      status.textContent =
        "This is a long brief. Copy the full text above into your email, or open a blank Gmail draft using the link below.";
      return;
    }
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
