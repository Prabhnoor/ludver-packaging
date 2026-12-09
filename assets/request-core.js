/* Shared request-list and email-brief logic. No network or browser storage here. */
((root) => {
  "use strict";
  const clean = (value, max = 100) =>
    String(value ?? "")
      .trim()
      .slice(0, max);
  function normalise(entries, validIDs) {
    const seen = new Set();
    return (Array.isArray(entries) ? entries : [])
      .flatMap((entry) => {
        if (!entry || !validIDs.has(entry.id) || seen.has(entry.id)) return [];
        seen.add(entry.id);
        return [{ id: entry.id, quantity: clean(entry.quantity, 70) }];
      })
      .slice(0, 32);
  }
  function add(entries, id, validIDs) {
    return normalise([...entries, { id, quantity: "" }], validIDs);
  }
  function brief(entries, productMap, values) {
    const lines = entries.map((entry) => {
      const product = productMap.get(entry.id);
      return `${entry.id} — ${product.name}\nQuantity per order: ${clean(entry.quantity, 70) || "To be discussed"}`;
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
    return (
      "LUDVER PACKAGING — PROJECT BRIEF\n\n" +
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
