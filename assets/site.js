(() => {
  "use strict";

  const year = document.getElementById("year");
  if (year) year.textContent = String(new Date().getFullYear());

  const email = String(window.LUDVER_SITE?.enquiryAddress || "").trim();
  if (!/^[^\s@]+@[^\s@]+\.[^\s@]+$/.test(email)) return;
  const subject = String(
    window.LUDVER_SITE?.enquirySubject || "[LUDVER] Packaging Project",
  );
  const gmailURL = (body = "") => {
    const url = new URL("https://mail.google.com/mail/");
    url.search = new URLSearchParams({
      view: "cm",
      fs: "1",
      to: email,
      su: subject,
      body,
    });
    return url.href;
  };

  document.querySelectorAll("[data-enquiry]").forEach((link) => {
    link.href = gmailURL();
    link.target = "_blank";
    link.rel = "noopener noreferrer";
  });

  const form = document.getElementById("briefForm");
  const status = document.getElementById("status");
  if (!form || !status) return;
  form.hidden = false;

  const fields = [
    ["company", "Company"],
    ["family", "Packaging need"],
    ["quantity", "Quantity per order"],
    ["annual_usage", "Estimated annual usage"],
    ["destination", "Delivery city / country / postal code"],
    ["timing", "Target delivery"],
    ["currency", "Preferred quotation currency"],
    ["details", "Product and project details"],
  ];

  let automaticFamily = null;
  form.elements.family.addEventListener("change", () => {
    automaticFamily = null;
  });

  document.querySelectorAll("[data-family]").forEach((link) => {
    link.addEventListener("click", () => {
      // Industry paths leave the format open. Preserve an explicit visitor choice.
      if (link.dataset.family) {
        form.elements.family.value = link.dataset.family;
        automaticFamily = link.dataset.family;
      } else if (automaticFamily !== null) {
        form.elements.family.value = "";
        automaticFamily = null;
      }
      status.textContent = "";
    });
  });

  form.addEventListener("submit", (event) => {
    event.preventDefault();
    const values = new FormData(form);
    const body =
      "LUDVER PACKAGING — PROJECT BRIEF\n\n" +
      fields
        .map(([key, label]) => {
          const value = String(values.get(key) || "").trim();
          return `${label}: ${value || "To be discussed"}`;
        })
        .join("\n\n");

    if (event.submitter?.value === "mailto") {
      window.location.href = `mailto:${encodeURIComponent(email)}?subject=${encodeURIComponent(subject)}&body=${encodeURIComponent(body)}`;
      status.textContent =
        "Email draft requested. Review and send it in your email app to contact us. If no app opens, use the Gmail option.";
    } else {
      window.open(gmailURL(body), "_blank", "noopener,noreferrer");
      status.textContent =
        "Gmail draft requested in a new tab. Review and send it there to contact us. If it did not open, allow the new tab or use your email app.";
    }
  });
})();
