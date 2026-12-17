/* Shared request-list and email-brief logic. No network or browser storage here. */
((root) => {
  "use strict";
  const clean = (value, max = 100) =>
    String(value ?? "")
      .trim()
      .slice(0, max);
  function normalise(entries, validIDs) {
    const seen = new Set();
    return (Array.isArray(entries) ? entries : []).flatMap((entry) => {
      if (!entry || !validIDs.has(entry.id) || seen.has(entry.id)) return [];
      seen.add(entry.id);
      const item = { id: entry.id, quantity: clean(entry.quantity, 70) };
      const spec = clean(entry.spec, 180);
      if (spec) item.spec = spec;
      return [item];
    });
  }
  function add(entries, id, validIDs) {
    return normalise([...entries, { id, quantity: "" }], validIDs);
  }
  function brief(entries, productMap, values) {
    const lines = entries.map((entry) => {
      const product = productMap.get(entry.id);
      const spec = clean(entry.spec, 180);
      const extra = spec ? `\n${product.specLabel || "Specification"}: ${spec}` : "";
      return `${entry.id} — ${product.name}\nQuantity per order: ${clean(entry.quantity, 70) || "To be discussed"}${extra}`;
    });
    const fields = [
      ["company", "Company", 100],
      ["family", "Packaging focus", 100],
      ["quantity", "Overall quantity per order", 70],
      ["annual_usage", "Estimated annual usage", 70],
      ["destination", "Delivery city / country / postal code", 120],
      ["timing", "Target delivery", 70],
      ["currency", "Preferred quotation currency", 60],
      ["details", "Product and project details", 1500],
    ];
    const matching = values.mode === "match";
    if (matching) {
      fields.unshift(
        ["current", "Current packaging", 220],
        ["keep", "Keep the same", 400],
        ["change", "Requested changes", 400],
      );
    }
    return (
      (matching ? "LUDVER PACKAGING — MATCH MY PACKAGING\n\n" :
        "LUDVER PACKAGING — PROJECT BRIEF\n\n") +
      (lines.length
        ? "SELECTED EXAMPLE FORMATS\n\n" + lines.join("\n\n") + "\n\n"
        : "") +
      fields
        .map(
          ([key, label, max]) =>
            `${label}: ${clean(values[key], max) || "To be discussed"}`,
        )
        .join("\n\n")
    );
  }
  function draftURLs(email, subject, body) {
    if (!/^[^\s@]+@[^\s@]+\.[^\s@]+$/.test(email))
      throw new Error("Invalid enquiry address");
    const gmail = new URL("https://mail.google.com/mail/");
    gmail.search = new URLSearchParams({
      view: "cm",
      fs: "1",
      to: email,
      su: subject,
      body,
    });
    return {
      gmail: gmail.href,
      mailto: `mailto:${encodeURIComponent(email)}?subject=${encodeURIComponent(subject)}&body=${encodeURIComponent(body)}`,
    };
  }
  const api = Object.freeze({ normalise, add, brief, draftURLs });
  if (typeof module !== "undefined" && module.exports) module.exports = api;
  else root.LudverRequest = api;
})(typeof window !== "undefined" ? window : globalThis);
