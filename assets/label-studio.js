const $ = (s) => document.getElementById(s),
  esc = (v) =>
    String(v)
      .replaceAll("&", "&amp;")
      .replaceAll("<", "&lt;")
      .replaceAll('"', "&quot;"),
  list = (s) => s.split("|"),
  fmt = (n) => Number(n).toLocaleString("en-CA"),
  paths = {
    summary: "M5 5h14v16H5z M9 3h6v4H9z M9 12h6M9 16h4",
    upload: "M12 16V3m-5 5 5-5 5 5M4 15v6h16v-6",
    arrow: "M3 12h18m-7-7 7 7-7 7",
    flat: "M3 5h18v14H3z",
    jar: "M5 3h14v4H5zM7 7l-2 3v10h14V10l-2-3M5 12h14M5 17h14",
  };
const icon = (k) =>
  '<svg width="17" height="17" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.7" stroke-linejoin="round" stroke-linecap="round"><path d="' +
  paths[k] +
  '"/></svg>';
$("summary").innerHTML = icon("summary") + "<span>Quote summary</span>";
// All requests are assembled locally. Dimensions are stored in inches.
const defaults = {
  Corners: "Standard",
  Liner: "Standard",
  Perforation: "No",
  Shape: "Rounded rectangle",
  Width: 3,
  Height: 2,
  Material: "White film (BOPP)",
  Finish: "Gloss lamination",
  Adhesive: "Permanent",
  Printing: "Full colour (CMYK)",
  Quantity: 10000,
  Designs: 1,
  Format: "Rolls",
  Application: "Hand-applied",
  "Labels per roll": "1,000",
  Core: "3″",
  Unwind: "No preference",
  Artwork: "Print-ready artwork",
  Proof: "PDF proof",
  Delivery: "Standard Shipping (3-5 weeks)",
  Placement: "Front only",
};
let squareLast = false,
  s = { ...defaults },
  step = 0,
  unit = "in",
  jar = false,
  art = "",
  filename = "",
  guide = "",
  sizes = [];
const names = ["Size", "Material", "Print", "Quantity", "Delivery"],
  square = () => ["Circle", "Square"].includes(s.Shape),
  factor = () => (unit === "in" ? 1 : 25.4),
  num = (v) => +Number(v).toFixed(3);
function picture() {
  let leaves = Array.from(
    { length: 10 },
    (_, i) =>
      '<path d="M0 0Q18 -27 53 -9Q33 14 0 0" transform="rotate(' +
      i * 36 +
      ')" fill="#245440"/>',
  ).join("");
  return `<svg xmlns="http://www.w3.org/2000/svg" xmlns:xlink="http://www.w3.org/1999/xlink" viewBox="0 0 360 240"><defs><g id="fruit">
<circle r="48" fill="#ef691e"/><circle r="43" fill="#ffe6a5"/>${Array.from({ length: 10 }, (_, i) => '<path transform="rotate(' + i * 36 + ')" d="M3 0L37 -10Q42 0 37 10Z" fill="' + (i % 2 ? "#ed5117" : "#fa8427") + '"/>').join("")}</g>
<g id="branch"><path d="M0 0Q62 38 59 121" stroke="#34523b" stroke-width="3" fill="none"/>${[0, 1, 2].map((i) => '<g transform="translate(' + [25, 46, 57][i] + " " + [23, 55, 91][i] + ')"><path d="M0 0Q-37 9 -47 -29Q-10 -27 0 0" fill="#104432"/><path d="M0 0Q-9 -36 19 -52Q28 -22 0 0" fill="#487048"/></g>').join("")}</g></defs>
<use xlink:href="#branch" transform="translate(-7 0)"/><use xlink:href="#branch" transform="translate(366 240) rotate(180)"/>
<use xlink:href="#branch" transform="translate(352 -10) scale(-.76 .76)"/><use xlink:href="#branch" transform="translate(8 250) scale(.76 -.76)"/>
<use xlink:href="#fruit" x="6" y="119"/><use xlink:href="#fruit" x="354" y="121"/>
<g fill="#ef691e"><circle cx="70" cy="4" r="32"/><circle cx="290" cy="236" r="32"/><circle cx="20" cy="227" r="30"/><circle cx="340" cy="13" r="30"/></g>
<g text-anchor="middle" fill="#103f2d"><text x="180" y="46" font-family="M" font-weight="bold" font-size="10" letter-spacing="3">SMALL BATCH</text>
<text x="175" y="134" font-family="Georgia,serif" font-size="94" font-weight="bold" letter-spacing="-7" font-style="italic">Grove</text>
<text x="180" y="164" font-family="M" font-size="13" font-weight="bold" letter-spacing="2">BLOOD ORANGE</text>
<text x="180" y="184" font-family="Georgia,serif" font-style="italic" font-size="16">Marmalade</text><text x="180" y="216" font-family="M" font-size="9" letter-spacing="1">NET WT 250 g</text></g></svg>`;
}
const mats = list(
  "White film (BOPP)|Clear film (BOPP)|Metallic silver film (BOPP)|White flexible film (PE)|Clear flexible film (PE)|White polyester (PET)|Semi-gloss paper|Gloss paper|Matte paper|Brown kraft paper",
);
const finishes =
  "Gloss lamination|Matte lamination|Gloss varnish|Matte varnish|No coating";
const adhesives =
  "Permanent|Removable|High-tack|Refrigeration-grade|Freezer-grade";
const effects = "Gold hot foil|Silver hot foil|Spot gloss UV|Embossing";
const sw = [
  "#fff",
  "linear-gradient(115deg,#b8d0cc88,#ffffffaa,#a5b5ae88)",
  "linear-gradient(115deg,#888,#eee,#aaa,#ddd)",
  "#f7fafb",
  "linear-gradient(120deg,#dae4e488,#ffffffaa,#a5b5ae88)",
  "#f4f7f8",
  "#fffdf8",
  "#fff",
  "#f3eee2",
  "#c99e67",
];
const stockHelp = [
  "An opaque white base for everyday jars and bottles.",
  "Lets the container show through. Specify white ink behind areas that need to stay opaque.",
  "A reflective silver base. Specify white ink where you want to hide the metallic surface.",
  "For squeeze bottles and flexible pouches.",
  "For transparent designs on flexible packaging.",
  "A firmer film for durable product and equipment labels.",
  "A lightly coated paper for dry products and cartons.",
  "A shiny paper for dry packaging.",
  "A low-sheen paper for dry packaging.",
  "Natural brown paper. Its colour will show through printed inks.",
];
const finishHelp = [
  "Shiny protective film.",
  "Low-shine protective film.",
  "A thin, shiny coating.",
  "A thin, low-shine coating.",
  "Keeps the original surface of the material.",
];
const adhesiveHelp = [
  "For labels intended to stay in place.",
  "For labels meant to peel off. Test for residue.",
  "Extra grip for hard-to-stick surfaces.",
  "For chilled products. Specify the temperature when applying.",
  "For frozen products. Specify application and storage temperatures.",
];
let previewRun = 0;
// Use the same relative radius on the screen, jar and PDF, regardless of unit.
function cornerFraction() {
  if (s.Corners === "Fully rounded") return 0.5;
  if (s.Corners === "Slightly rounded") return 0.025;
  if (s.Corners === "Custom" && +s["Radius (mm)"] > 0)
    return Math.min(
      0.5,
      +s["Radius (mm)"] / (25.4 * Math.min(s.Width, s.Height)),
    );
  return 0.075;
}
function preview() {
  $("views").innerHTML = [false, true]
    .map(
      (v, i) =>
        `<button aria-pressed="${v === jar}" class="${v === jar ? "on" : ""}" onclick="jar=${v};preview()">${icon(i ? "jar" : "flat")}${i ? "On jar" : "Flat label"}</button>`,
    )
    .join("");
  let m = $("mock"),
    r = s.Width > 0 && s.Height > 0 ? s.Width / s.Height : 1,
    k = Math.min(
      (jar ? 214 : m.clientWidth * 0.72) / r,
      jar ? 175 : m.clientHeight * 0.7,
    ),
    w = k * r,
    h = k,
    t = s.Shape,
    round = /Circle|Oval/.test(t)
      ? "50%"
      : t.includes("Rounded")
        ? Math.min(w, h) * cornerFraction() + "px"
        : "0",
    clip =
      t === "Custom die-cut"
        ? "polygon(0 18%,22% 18%,30% 0,70% 0,78% 18%,100% 18%,100% 82%,78% 82%,70% 100%,30% 100%,22% 82%,0 82%)"
        : "none";
  let bg = sw[mats.indexOf(s.Material)] || "#faf6ef",
    blank = s.Printing === "Blank",
    shine = /Gloss/.test(s.Finish)
      ? "linear-gradient(118deg,transparent 25%,#ffffff30 40%,transparent 49%,#ffffff16 70%,transparent)"
      : "none";
  let body = `<div class=sample style="width:${w}px;height:${h}px"><div class=stock style="border-radius:${round};clip-path:${clip};background:${bg};--shine:${shine};filter:${s.Printing === "Black only" ? "grayscale(1)" : "none"}">${blank ? "" : art ? '<img alt="Your artwork" src="' + art + '">' : picture()}</div>${jar ? "" : `<div class=measure>${num(s.Width * factor())} ${unit}</div><div class="measure vert" style="width:${h}px">${num(s.Height * factor())} ${unit}</div>`}</div>`;
  m.innerHTML = jar ? "<div class=jar>" + body + "</div>" : body;
  let run = ++previewRun;
  if (jar && s.Width > 0 && s.Height > 0)
    labelVisuals(true)
      .then((canvas) => {
        if (run !== previewRun) return;
        canvas.style.cssText =
          "width:" +
          Math.min(m.clientHeight * 0.93, m.clientWidth * 0.9) +
          "px;border-radius:16px";
        canvas.setAttribute("aria-label", "Illustrative jar with label");
        m.replaceChildren(canvas);
      })
      .catch(console.warn);
  $("caption").textContent = jar
    ? "Illustrative jar · Fit varies by container"
    : s.Material + " · " + s.Finish + " · Preview only";
  $("artname").textContent = blank
    ? "Blank label"
    : art
      ? "Your artwork"
      : "Sample artwork";
  $("upload").hidden = blank && !art;
  $("artnote").textContent = blank
    ? "Printing set to blank"
    : art
      ? "Saved in this session only"
      : "PNG, JPG or WebP";
  $("upload").innerHTML = art
    ? "Remove artwork"
    : icon("upload") + "Add artwork";
}
function pick() {
  if (art) {
    URL.revokeObjectURL(art);
    art = filename = "";
    preview();
  } else $("file").click();
}
$("file").onchange = async (e) => {
  let f = e.target.files[0];
  if (!f) return;
  e.target.value = "";
  if (!["image/png", "image/jpeg", "image/webp"].includes(f.type)) {
    alert("Choose a PNG, JPG or WebP file.");
    return;
  }
  let img = new Image();
  img.src = URL.createObjectURL(f);
  try {
    await img.decode();
    art = img.src;
    filename = f.name;
    preview();
  } catch {
    URL.revokeObjectURL(img.src);
    alert("Choose a valid PNG, JPG or WebP file.");
  }
};
window.addEventListener("resize", preview);
function cards(key, a, draw) {
  return (
    "<div class=grid>" +
    a
      .map(
        (v, i) =>
          `<button class="${s[key] == v ? "chosen" : ""}" aria-pressed="${s[key] == v}" onclick="set('${key}','${v}')">${draw(i)}${v}</button>`,
      )
      .join("") +
    "</div>"
  );
}
function field(key, opts = "", type = "text", title = key) {
  let a = list(opts),
    v = s[key] ?? (opts ? a[0] : "");
  if (opts) {
    if (!a.includes(v)) v = a[0];
    s[key] = v;
  }
  return `<label>${title}${opts ? `<select onchange="set('${key}',this.value)">${a.map((z) => "<option " + (v === z ? "selected" : "") + ">" + esc(z) + "</option>").join("")}</select>` : `<input type=${type} value="${esc(v)}" oninput="s['${key}']=this.value;if('${key}'==='Radius (mm)')preview();updateTotals()">`}</label>`;
}
function checks(key, a) {
  return (
    "<div class=checks>" +
    list(a)
      .map(
        (v) =>
          `<label><input type=checkbox ${s[key]?.includes(v) ? "checked" : ""} onchange="toggle('${key}','${v}',this.checked)">${v}</label>`,
      )
      .join("") +
    "</div>"
  );
}
function toggle(key, v, on) {
  s[key] = (s[key] || []).filter((x) => x !== v);
  if (on) s[key].push(v);
  if (key === "Requirements") {
    guide = "";
    $("panel").querySelector("[data-recommendation]")?.remove();
  }
  updateTotals();
}
const group = (title, body) =>
    `<details><summary>${title}</summary>${body}</details>`,
  pair = (a, b) => "<div class=pair>" + a + b + "</div>",
  section = (t) => "<h3 class=studio-section>" + t + "</h3>",
  note = (t) => "<div class=note>" + t + "</div>";
function set(key, v) {
  if (["Material", "Finish", "Adhesive", "Surface"].includes(key)) guide = "";
  s[key] = v;
  if (key === "Shape" && !square() && squareLast) s.Height = (s.Width * 2) / 3;
  squareLast = square();
  if (square()) s.Height = s.Width;

  if (key === "Shape" && v !== "Custom die-cut")
    delete s["Cut outline instructions"];
  if (key === "Shape" && v === "Rounded rectangle") s.Corners ??= "Standard";
  if (key === "Shape" && v !== "Rounded rectangle") delete s.Corners;
  if (
    key === "Artwork" &&
    v !== "Repeat previous order" &&
    s.Proof.startsWith("Skip")
  )
    s.Proof = "PDF proof";
  if (
    key === "Application" &&
    v === "Hand-applied" &&
    s.Unwind === "Confirm with operator"
  )
    s.Unwind = "No preference";
  if (
    key === "Application" &&
    v !== "Hand-applied" &&
    s.Unwind === "No preference"
  )
    s.Unwind = "Confirm with operator";
  render();
}
function dimension(key, title) {
  return `<label class=dim>${title}<input type=number min="0.001" step=any value="${num(s[key] * factor())}" oninput="s['${key}']=Number(this.value)/factor();if(square())s.Height=s.Width;preview();updateTotals()"><span>${unit}</span></label>`;
}
function sizePage() {
  return (
    section("Choose a shape") +
    cards(
      "Shape",
      [
        "Rectangle",
        "Rounded rectangle",
        "Square",
        "Circle",
        "Oval",
        "Custom die-cut",
      ],
      (i) =>
        `<svg width="52" height="33" viewBox="0 0 52 34" stroke="currentColor" fill="#8c9b8317" stroke-width="1.65">${i === 5 ? '<path d="M26 2Q32 -1 35 5Q45 4 44 13Q52 19 43 24Q43 32 33 30Q26 36 19 30Q9 32 9 24Q0 19 8 13Q7 4 17 5Q20 -1 26 2Z"/>' : `<rect x="${[2, 2, 11, 11, 2][i]}" y="2" width="${[48, 48, 30, 30, 48][i]}" height="30" rx="${[0, 6, 0, 15, 24][i]}" ry="${[0, 6, 0, 15, 15][i]}"/>`}</svg>`,
    ) +
    `<div class="spread studio-section"><h3>Dimensions</h3><div class="tabs unit">${["in", "mm"].map((u) => `<button aria-pressed="${unit === u}" class="${unit === u ? "on" : ""}" onclick="unit='${u}';render()">${u}</button>`).join("")}</div></div><div class="pair dims">${dimension("Width", s.Shape === "Circle" ? "Diameter" : square() ? "Side length" : "Width") + (square() ? "" : dimension("Height", "Height"))}</div>` +
    (s.Shape.includes("Rounded")
      ? group(
          "Corner radius",
          field("Corners", "Standard|Slightly rounded|Fully rounded|Custom") +
            (s.Corners === "Custom" ? field("Radius (mm)", "", "number") : ""),
        )
      : "") +
    (s.Shape === "Custom die-cut"
      ? field("Cut outline instructions") +
        note(
          "The preview shows an example contour. We’ll need a cut line to confirm the shape.",
        )
      : "")
  );
}
const surfaces =
  "Unspecified|Glass|PET plastic|HDPE plastic|PP plastic|Flexible packaging|Aluminum|Tin or steel|Paper|Cardboard|Corrugated cardboard|Wood|Other";
function material() {
  let draw = (i) => '<span class=sw style="background:' + sw[i] + '"></span>';
  let warning =
    s["When applied"] === "Wet or damp"
      ? "Wet application requires a separate adhesive test. Confirm the adhesive with Ludver before production."
      : s.Requirements?.includes("Outdoor")
        ? "Confirm outdoor durability and UV protection before production."
        : "";
  return (
    (guide ? "<div data-recommendation>" + note(guide) + "</div>" : "") +
    section("Film") +
    cards("Material", mats.slice(0, 6), draw) +
    section("Paper") +
    "<div class=paper>" +
    cards("Material", mats.slice(6), (i) => draw(i + 6)) +
    "</div><p class=tip>" +
    stockHelp[mats.indexOf(s.Material)] +
    "</p>" +
    pair(
      "<div>" +
        field("Finish", finishes) +
        "<p class=tip>" +
        finishHelp[list(finishes).indexOf(s.Finish)] +
        "</p></div>",
      "<div>" +
        field("Adhesive", adhesives) +
        "<p class=tip>" +
        adhesiveHelp[list(adhesives).indexOf(s.Adhesive)] +
        "</p></div>",
    ) +
    (warning ? note(warning) : "") +
    group(
      "Surface & storage conditions",
      pair(
        field("Surface", surfaces),
        field(
          "Container shape",
          "Unspecified|Flat|Cylindrical|Tapered|Curved|Textured|Squeezable|Small diameter",
        ),
      ) +
        pair(
          field("Application °C", "", "number"),
          field("Storage °C", "", "number"),
        ) +
        checks(
          "Requirements",
          "Dry indoor|Refrigerated|Frozen|Waterproof|Condensation|Oil and grease|Chemical resistance|Heat resistance|UV protection|Outdoor|Scuff resistance|Dishwasher|Tamper evidence|Food contact|Recyclability",
        ),
    )
  );
}
function printPage() {
  const ink = field(
    "Printing",
    "Full colour (CMYK)|CMYK + white|Black only|Blank|Single colour|Two colours|Three colours|Pantone or spot colours|5+ colours|Reverse printing",
  );
  if (s.Printing === "Blank")
    return (
      ink +
      note(
        "Blank labels have no print or artwork. Choose another printing option to add inks or special effects.",
      )
    );
  return (
    ink +
    (section("Special effects") +
      "<small>Optional. Leave these unchecked for standard printing.</small>" +
      checks("Effects", effects) +
      "<p class=tip>Foil adds metallic details. Spot gloss makes selected areas shine. Embossing raises part of the design.</p>" +
      group(
        "Colour matching & variable data",
        field("Ink or Pantone references") +
          checks(
            "Print extras",
            "Full coverage|Barcodes|QR codes|Serial numbers|Batch numbers|Unique IDs",
          ),
      ) +
      note(
        "The preview illustrates layout and material. Special inks, foil and texture require a physical proof for an accurate match.",
      ))
  );
}
function split() {
  let n = +s.Designs,
    q = +s.Quantity;
  if (!Number.isInteger(n) || n < 1 || n > 1000) return [];
  return Array.from({ length: n }, (_, i) =>
    s.Designs > 1 && s.Split === "Custom"
      ? +(sizes[i] ?? 0)
      : Math.floor(q / n) + (i < q % n ? 1 : 0),
  );
}
const edges = ["Top", "Bottom", "Right", "Left"],
  positions = Array.from(
    { length: 8 },
    (_, i) =>
      i +
      1 +
      " - " +
      (i < 4 ? "Outside" : "Inside") +
      " / " +
      edges[i % 4] +
      " first",
  );
const shipping = [
  "Standard Shipping (3-5 weeks)",
  "Express Shipping (2-3 weeks)",
  "Freight (2 months)",
];
function rollArt(i) {
  const inside = i >= 4,
    angle = [180, 0, 90, -90][i % 4],
    green = "#073b2a",
    gold = "#bf8644";
  const roll = `<rect x="20" y="6" width="66" height="32" rx="4" fill="${inside ? "#f9f5e9" : green}" stroke="#65776b" stroke-width="1.4"/><path d="M25 11H82" stroke="${inside ? "#ddd6c6" : "#49705e"}" stroke-width="3"/><ellipse cx="86" cy="22" rx="9" ry="16" fill="#e7dcc4" stroke="#486252" stroke-width="1.5"/><ellipse cx="86" cy="22" rx="4" ry="8" fill="#775735"/>`;
  const strip = `<path d="M20 ${inside ? 36 : 7}H76V85H20Z" fill="#f7f0dc" stroke="#8c9b83"/><rect x="24" y="42" width="48" height="39" rx="4" fill="${green}"/><g transform="translate(48 61.5) rotate(${angle})"><path d="M-5 -8L0 -13L5 -8Z" fill="#efd29e"/><text x="0" y="5" text-anchor="middle" font-weight="bold" font-size="11" font-family="Arial,sans-serif" fill="white">ABC</text><path d="M-9 10H9" stroke="#efd29e" stroke-width="2"/></g><path d="M20 85H76" stroke="${gold}" stroke-width="3"/><path d="M88 50V82m-6-7 6 7 6-7" fill="none" stroke="${green}" stroke-width="3" stroke-linecap="round" stroke-linejoin="round"/>`;
  return `<svg xmlns="http://www.w3.org/2000/svg" width="324" height="276" viewBox="0 0 108 92" aria-hidden="true">${inside ? strip + roll : roll + strip.replace("H76V85", "H76V85").replace("M20 7H76", "M20 36H76")}<path d="M22 37H74" stroke="${inside ? "#b8b39e" : green}" stroke-width="3"/></svg>`;
}
let closeTimer,
  pinned = false;
function unwindField() {
  return `<div class=uhead><label for=wind>Unwind</label><button class=info id=uinfo aria-label="Show all eight unwind positions" aria-haspopup="dialog" aria-expanded="false" aria-controls="windGuide" onpointerenter="if(event.pointerType==='mouse')openWind(false)" onpointerleave="leaveWind()" onclick="openWind(true)">i</button></div><select id=wind onchange="set('Unwind',this.value)">${["No preference", "Confirm with operator", ...positions].map((x) => "<option " + (x === s.Unwind ? "selected" : "") + ">" + x + "</option>").join("")}</select><p class=tip>Hand applying? Choose no preference. For a machine, check the roll direction with your operator.</p>`;
}
function leaveWind() {
  if (!pinned) closeTimer = setTimeout(closeWind, 320);
}
function closeWind() {
  clearTimeout(closeTimer);
  pinned = false;
  $("windGuide").hidden = true;
  $("uinfo")?.setAttribute("aria-expanded", "false");
}
function openWind(lock) {
  clearTimeout(closeTimer);
  let box = $("windGuide"),
    anchor = $("uinfo");
  if (lock && pinned) {
    closeWind();
    return;
  }
  pinned = lock || pinned;
  if (box.hidden) {
    box.innerHTML =
      '<div class="spread windtitle"><b>Label unwind guide</b><button aria-label="Close guide" onclick="closeWind();$(\'uinfo\').focus()">×</button></div><div class=windbody><p>Follow the arrow. The gold line marks the edge that comes off first. Select a diagram to use it.</p>' +
      [0, 4]
        .map(
          (j) =>
            "<h3>" +
            (j
              ? "Inside wound · print faces in"
              : "Outside wound · print faces out") +
            "</h3><div class=windrow>" +
            positions
              .slice(j, j + 4)
              .map(
                (v, k) =>
                  `<button aria-label="${v}" aria-pressed="${s.Unwind === v}" onclick="set('Unwind',positions[${j + k}]);$('wind').focus()"><b>${j + k + 1}</b>${rollArt(j + k)}<span>${edges[k]} first</span></button>`,
              )
              .join("") +
            "</div>",
        )
        .join("") +
      "</div>";
    box.hidden = false;
    anchor.setAttribute("aria-expanded", "true");
    let r = anchor.getBoundingClientRect(),
      w = box.offsetWidth,
      h = box.offsetHeight;
    box.style.left =
      Math.max(8, Math.min(innerWidth - w - 8, r.left - w - 10)) + "px";
    box.style.top =
      Math.max(8, Math.min(innerHeight - h - 8, r.top - h / 2)) + "px";
  }
  if (lock) box.querySelector("button").focus({ preventScroll: true });
}
document.addEventListener("keydown", (e) => {
  if (e.key === "Escape" && !$("windGuide").hidden) {
    closeWind();
    $("uinfo")?.focus();
  }
});
document.addEventListener("pointerdown", (e) => {
  if (!e.target.closest("#windGuide,#uinfo")) closeWind();
});
document.addEventListener("focusin", (e) => {
  if (!e.target.closest("#windGuide,#uinfo")) closeWind();
});
function shippingField() {
  return (
    section("Delivery") +
    shipping
      .map(
        (v, i) =>
          `<button class=ship aria-pressed="${s.Delivery === v}" onclick="set('Delivery',shipping[${i}])"><span>${v.split(" (")[0]}</span><small>${v.split("(")[1].slice(0, -1)}</small></button>`,
      )
      .join("")
  );
}

// Leave both number inputs mounted while typing or tabbing between fields.
function updateOrder(key, value) {
  s[key] = Number.isFinite(value) ? value : 0;
  if (key === "Designs") {
    if (value === 1) s.Split = "Equal";
    $("splitFields").innerHTML = splitFields();
  } else {
    $("panel")
      .querySelectorAll(".grid button")
      .forEach((b) => {
        const selected = b.textContent === fmt(value);
        b.classList.toggle("chosen", selected);
        b.setAttribute("aria-pressed", String(selected));
      });
  }
  updateTotals();
}
function splitFields() {
  return s.Designs > 1
    ? field("Split", "Equal|Custom") +
        (s.Split === "Custom"
          ? split()
              .map(
                (v, i) =>
                  `<label>Design ${i + 1}<input type=number min=1 value="${v}" oninput="sizes[${i}]=+this.value;updateTotals()"></label>`,
              )
              .join("")
          : "")
    : "";
}
function order() {
  return (
    section("Total labels across all designs") +
    cards(
      "Quantity",
      [1000, 2500, 5000, 10000, 25000, 50000],
      (i) => "",
    ).replace(/>(\d+)<\/button>/g, (_, v) => ">" + fmt(v) + "</button>") +
    pair(
      ...["Quantity", "Designs"].map(
        (k) =>
          `<label>${k === "Quantity" ? "Exact quantity" : "Number of designs"}<input type=number min=1 value="${esc(s[k])}" oninput="updateOrder('${k}',this.valueAsNumber)"></label>`,
      ),
    ) +
    '<div id="splitFields">' +
    splitFields() +
    "</div>" +
    "<div id=allocation></div>" +
    pair(
      field("Format", "Rolls|Sheets|Individually cut|Fan-fold"),
      field(
        "Application",
        "Hand-applied|Semi-automatic|Automatic|Print-and-apply",
      ),
    ) +
    field(
      "Placement",
      "Front only|Back only|Front and back|Full wraparound|Partial wraparound|Lid|Bottom|Neck|Tamper seal|Corner wrap",
    ) +
    (s.Format === "Rolls"
      ? section("Roll setup") +
        pair(
          field(
            "Labels per roll",
            "250|500|1,000|1,500|2,000|2,500|5,000|Maximum possible|Custom",
          ),
          field("Core", "1″|1.5″|2″|3″|Custom"),
        ) +
        (s.Core === "Custom" ? field("Core ID (mm)", "", "number") : "") +
        (s["Labels per roll"] === "Custom"
          ? field("Custom roll count", "", "number", "Labels on each roll")
          : "") +
        unwindField() +
        group(
          "Machine specifications",
          pair(
            field("Max roll OD (mm)", "", "number"),
            field("Gap (mm)", "", "number"),
          ) +
            pair(
              field("Liner width (mm)", "", "number"),
              field("Liner", "Standard|Glassine|Kraft|PET"),
            ) +
            field("Perforation", "No|Yes") +
            (s.Placement === "Front and back"
              ? field("Pairing", "Same roll|Separate rolls")
              : ""),
        )
      : "")
  );
}
function delivery() {
  return (
    (s.Printing === "Blank"
      ? note("Blank labels will be quoted without print artwork.")
      : field(
          "Artwork",
          "Print-ready artwork|Adjust my artwork|New design needed|Match a physical label|Repeat previous order",
        ) +
        field(
          "Proof",
          "PDF proof|Physical printed proof|Material sample|Production sample|Colour-matched proof" +
            (s.Artwork === "Repeat previous order"
              ? "|Skip proof for approved reorder"
              : ""),
        )) +
    shippingField() +
    note(
      "These are planning estimates. Tell us where the labels are going so we can confirm delivery.",
    ) +
    field("Delivery city and country") +
    field("Needed by", "", "date") +
    field("Project notes") +
    note(
      "Review your specifications, then download your PDF or an email draft with the PDF attached. Ludver confirms price and timing after review.",
    )
  );
}
function render() {
  if (!$("windGuide").hidden) closeWind();
  let opened = [...$("panel").querySelectorAll("details[open]")].map(
    (x) => x.firstChild.textContent,
  );
  $("steps").innerHTML = names
    .map(
      (n, i) =>
        `<button aria-current="${i === step ? "step" : "false"}" class="${i === step ? "active" : ""}" onclick="go(${i})"><b>${i + 1}</b>${n}</button>`,
    )
    .join("<i></i>");
  $("panel").innerHTML =
    "<h2>" +
    [
      "Shape & size",
      "Material & finish",
      "Printing & effects",
      "Quantity & setup",
      "Proofing & delivery",
    ][step] +
    "</h2><p>" +
    [
      guide
        ? "Material selected. Confirm the shape and dimensions below."
        : "Choose the outline and enter the finished size without the backing.",
      "Choose how your label looks, feels and sticks.",
      "Select your inks and any finishing touches.",
      "Set the order total, then choose how you’ll apply it.",
      "Tell us how you’d like to approve and receive your labels.",
    ][step] +
    "</p>" +
    [sizePage, material, printPage, order, delivery][step]() +
    "<div id=error role=alert></div><div class=studio-actions>" +
    (step ? '<button class=plain onclick="go(step-1)">← Back</button>' : "") +
    '<div id=cost aria-live=polite></div><button class=primary onclick="go(step+1)">' +
    (step === 4 ? "Review request" : "Continue") +
    icon("arrow") +
    "</button></div>";
  $("panel")
    .querySelectorAll("details")
    .forEach((d) => (d.open = opened.includes(d.firstChild.textContent)));
  updateTotals();
  preview();
}
function issue() {
  if (!(
    num(s.Width * factor()) > 0 &&
    num(s.Height * factor()) > 0 &&
    Number.isFinite(s.Width * s.Height * factor() ** 2)
  ))
    return "Enter positive label dimensions of at least 0.001 " + unit + ".";
  if (
    s.Corners === "Custom" &&
    !(
      +s["Radius (mm)"] > 0 &&
      +s["Radius (mm)"] <= Math.min(s.Width, s.Height) * 12.7
    )
  )
    return "Choose a corner radius above zero and no larger than half the shorter side in mm.";
  if (
    !Number.isSafeInteger(+s.Quantity) ||
    s.Quantity < 1 ||
    !split().length ||
    s.Quantity < s.Designs
  )
    return "Enter whole quantities with at least one label per design (1–1,000 designs).";
  if (
    split().some((n) => !Number.isInteger(n) || n < 1) ||
    split().reduce((a, b) => a + b, 0) != s.Quantity
  )
    return "Allocate the exact total across your designs, with at least one label per design.";
  if (s.Format === "Rolls") {
    if (s.Core === "Custom" && !(+s["Core ID (mm)"] > 0))
      return "Enter the inside diameter for the custom core in mm.";
    if (
      s["Labels per roll"] === "Custom" &&
      !(
        +s["Custom roll count"] > 0 &&
        Number.isSafeInteger(+s["Custom roll count"])
      )
    )
      return "Enter a positive whole number of labels on each roll.";
    for (let key of ["Max roll OD (mm)", "Liner width (mm)", "Gap (mm)"])
      if (s[key] && !(+s[key] > 0))
        return "Enter a positive value for " + key + ".";
  }
  return "";
}
function updateTotals() {
  const problem = issue();
  $("error").textContent =
    problem && step === issueStep(problem) ? problem : "";
  $("cost").innerHTML =
    "<strong>Custom quote</strong><small>" +
    fmt(s.Quantity) +
    " labels</small>";
  if ($("allocation")) {
    if (
      !split().length ||
      !Number.isSafeInteger(s.Quantity) ||
      s.Quantity < s.Designs
    ) {
      $("allocation").textContent = "";
      return;
    }
    $("allocation").innerHTML = note(
      s.Designs > 1 && s.Split === "Custom"
        ? fmt(split().reduce((a, b) => a + b, 0)) +
            " of " +
            fmt(s.Quantity) +
            " labels allocated."
        : fmt(Math.floor(s.Quantity / s.Designs)) +
            " labels per design" +
            (s.Quantity % s.Designs
              ? " + 1 extra for the first " + fmt(s.Quantity % s.Designs)
              : "") +
            ".",
    );
  }
}
function issueStep(problem = issue()) {
  return /dimension|corner radius/.test(problem) ? 0 : 3;
}
function correctIssue() {
  step = issueStep();
  render();
  $("error").scrollIntoView({ block: "center" });
}
function go(i) {
  if (issue() && i > issueStep()) return correctIssue();
  if (i === 5) return review();
  step = i;
  render();
  $("panel").focus({ preventScroll: true });
  $(matchMedia("(max-width:760px)").matches ? "panel" : "steps").scrollIntoView(
    { block: "start" },
  );
}
const modal = $("modal");
modal.addEventListener("close", () => {
  // The browser queues close events. A reopened summary owns its own PDF.
  if (modal.open) return;
  revision++;
  pdfBytes = null;
});
function show(title, body) {
  modal.setAttribute("aria-label", title);
  modal.innerHTML =
    "<div class=spread><h2>" +
    title +
    '</h2><button aria-label="Close" class=plain onclick="modal.close()">✕</button></div>' +
    body;
  if (!modal.open) modal.showModal();
  modal.scrollTop = 0;
}
let rows;
function review() {
  if (issue()) return correctIssue();
  rows = [
    ["Shape", s.Shape],
    [
      "Dimensions",
      num(s.Width * factor()) + " × " + num(s.Height * factor()) + " " + unit,
    ],
    ["Quantity", fmt(s.Quantity)],
    ["Designs", s.Designs],
    [
      "Per design",
      s.Designs > 1 && s.Split !== "Custom" && s.Quantity % s.Designs === 0
        ? fmt(s.Quantity / s.Designs) + " each"
        : split().map(fmt).join(" / "),
    ],
    ...Object.entries(s)
      .filter(
        ([k, v]) =>
          String(v) &&
          !(
            s.Printing === "Blank" &&
            [
              "Effects",
              "Print extras",
              "Ink or Pantone references",
              "Artwork",
              "Proof",
            ].includes(k)
          ) &&
          ![
            "Shape",
            "Width",
            "Height",
            "Quantity",
            "Designs",
            "Split",
          ].includes(k) &&
          !["Unspecified", "Standard liner"].includes(v) &&
          (s.Format === "Rolls" ||
            ![
              "Core",
              "Labels per roll",
              "Unwind",
              "Core ID (mm)",
              "Custom roll count",
              "Liner",
              "Gap (mm)",
              "Max roll OD (mm)",
              "Liner width (mm)",
              "Perforation",
              "Pairing",
            ].includes(k)) &&
          (k !== "Pairing" || s.Placement === "Front and back") &&
          (k !== "Radius (mm)" || s.Corners === "Custom") &&
          (k !== "Custom roll count" || s["Labels per roll"] === "Custom") &&
          (k !== "Core ID (mm)" || s.Core === "Custom"),
      )
      .map(([k, v]) => [k, Array.isArray(v) ? v.join(", ") : v]),
    [
      "Preview file",
      s.Printing === "Blank" ? "No print" : filename || "Sample only",
    ],
    ...(s["When applied"] === "Wet or damp"
      ? [
          [
            "Adhesive review",
            "Wet application - test and confirm before production",
          ],
        ]
      : []),
  ];

  show(
    "Quote summary",
    '<div class="spread quotehead"><b>Custom quote</b><span>' +
      fmt(s.Quantity) +
      ' labels</span></div><div class="spread"><strong>Label specifications</strong><button class=plain onclick="modal.close()">Edit selections</button></div><small>Scroll to review all specifications ↓</small><div class=lines tabindex=0 aria-label="Label specifications" role="region">' +
      rows
        .map(
          ([k, v]) =>
            "<div class=line><span>" +
            esc(k) +
            "</span><b>" +
            esc(v) +
            "</b></div>",
        )
        .join("") +
      '</div><div class=outputs><button disabled onclick="savePDF()">Download PDF ↓</button><button disabled class=primary onclick="emailQuote()">Download email draft ↓</button></div><p id=pdfstatus role=status>Preparing your illustrated PDF…</p><p class=intro id=mailhint role=status>The email draft (.eml) includes your PDF. Open it in your mail app, review and send. Your original artwork stays on this device.</p><p class=intro>Using webmail? Download the PDF, then <a href="https://mail.google.com/mail/?view=cm&fs=1&to=' +
      encodeURIComponent(recipient) +
      '&su=Custom%20label%20quote%20request" rel="noopener noreferrer" target="_blank">open Gmail ↗</a> and attach it yourself.</p>',
  );
  preparePDF();
}
const recipient = window.LUDVER_SITE.enquiryAddress,
  pdfName = "Ludver-Label-Request.pdf";
let pdfBytes;
const jarPhoto = "/assets/label-jar.jpg";
function fetchImg(src) {
  return new Promise((resolve, reject) => {
    let img = new Image();
    img.onload = () => resolve(img);
    img.onerror = reject;
    img.src = src;
  });
}
function svgImage(svg) {
  return fetchImg(
    "data:image/svg+xml;charset=utf-8," + encodeURIComponent(svg),
  );
}
function surface(w, h, color = "#fff") {
  let c = document.createElement("canvas");
  c.width = w;
  c.height = h;
  let g = c.getContext("2d");
  g.fillStyle = color;
  g.fillRect(0, 0, w, h);
  return g;
}
function jpeg(g) {
  return {
    bytes: atob(g.canvas.toDataURL("image/jpeg", 0.94).split(",")[1]),
    w: g.canvas.width,
    h: g.canvas.height,
  };
}
async function labelVisuals(onlyJar = false) {
  const [photo, design] = await Promise.all([
    fetchImg(jarPhoto),
    s.Printing === "Blank"
      ? null
      : art
        ? fetchImg(art)
        : svgImage(
            picture().replace("<svg ", '<svg width="1080" height="720" '),
          ),
  ]);
  const g = surface(900, 900),
    flat = surface(900, 900, "#eff2ec"),
    ratio = s.Width / s.Height,
    hh = Math.min(490, 660 / ratio),
    ww = hh * ratio;
  g.drawImage(photo, 0, 0, 900, 900);
  function place(ctx, cx, cy, w, h) {
    ctx.save();
    ctx.translate(cx, cy);
    ctx.beginPath();
    if (/Circle|Oval/.test(s.Shape))
      ctx.ellipse(0, 0, w / 2, h / 2, 0, 0, Math.PI * 2);
    else if (s.Shape === "Custom die-cut") {
      for (let [x, y] of [
        [0, 0.18],
        [0.22, 0.18],
        [0.3, 0],
        [0.7, 0],
        [0.78, 0.18],
        [1, 0.18],
        [1, 0.82],
        [0.78, 0.82],
        [0.7, 1],
        [0.3, 1],
        [0.22, 0.82],
        [0, 0.82],
      ])
        ctx.lineTo((x - 0.5) * w, (y - 0.5) * h);
      ctx.closePath();
    } else if (s.Shape.includes("Rounded") && ctx.roundRect)
      ctx.roundRect(-w / 2, -h / 2, w, h, Math.min(w, h) * cornerFraction());
    else ctx.rect(-w / 2, -h / 2, w, h);
    ctx.clip();
    ctx.fillStyle = s.Material.includes("Clear")
      ? "rgba(255,255,255,.25)"
      : s.Material.includes("kraft")
        ? "#cfa36b"
        : s.Material.toLowerCase().includes("silver")
          ? "#ccc"
          : "#fffdf6";
    ctx.fillRect(-w / 2, -h / 2, w, h);
    if (design) {
      let k = Math.min(w / design.width, h / design.height);
      ctx.filter = s.Printing === "Black only" ? "grayscale(1)" : "none";
      ctx.drawImage(
        design,
        (-design.width * k) / 2,
        (-design.height * k) / 2,
        design.width * k,
        design.height * k,
      );
      ctx.filter = "none";
    }
    if (ctx === g) {
      let grad = ctx.createLinearGradient(-w / 2, 0, w / 2, 0);
      for (let [pos, col] of [
        [0, "#231c1538"],
        [0.16, "#ffffff1d"],
        [0.32, "#ffffff00"],
        [0.68, "#ffffff00"],
        [1, "#231c1540"],
      ])
        grad.addColorStop(pos, col);
      ctx.fillStyle = grad;
      ctx.fillRect(-w / 2, -h / 2, w, h);
    }
    ctx.restore();
  }
  place(g, 450, 511, ww, hh);
  if (onlyJar) return g.canvas;
  let k = 770 / Math.max(ww, hh);
  place(flat, 450, 450, ww * k, hh * k);
  let i = positions.indexOf(s.Unwind),
    icons = [];
  if (s.Format === "Rolls")
    icons = await Promise.all(
      (i < 0 ? positions.map((_, j) => j) : [i]).map(async (j) => {
        let ctx = surface(324, 276);
        ctx.drawImage(await svgImage(rollArt(j)), 0, 0);
        return jpeg(ctx);
      }),
    );
  return { photo: jpeg(g), flat: jpeg(flat), icons, i };
}
let revision = 0;
async function preparePDF() {
  const current = ++revision;
  pdfBytes = null;
  try {
    const visuals = await labelVisuals();
    const logo = surface(980, 340);
    logo.drawImage(
      await fetchImg(document.querySelector(".site-brand img").src),
      0,
      0,
      980,
      340,
    );
    visuals.logo = jpeg(logo).bytes;
    if (current !== revision) return;
    pdfBytes = pdfDocument(rows, visuals);
    modal
      .querySelectorAll(".outputs button")
      .forEach((b) => (b.disabled = false));
    $("pdfstatus").textContent = "";
  } catch (error) {
    if (current !== revision) return;
    console.error(error);
    $("pdfstatus").innerHTML =
      'Preview unavailable. <button onclick="preparePDF()">Retry PDF</button>';
  }
}

// Build a letter-size PDF with paginated specifications and a separate preview sheet.
function pdfDocument(data, vis) {
  const forest = "0.027 0.231 0.165",
    kraft = "0.78 0.61 0.38",
    muted = "0.27 0.35 0.31",
    light = "0.84 0.87 0.84";
  const logo = vis.logo,
    stream = (dict, x) =>
      "<< " +
      dict +
      " /Length " +
      x.length +
      " >>\nstream\n" +
      x +
      "\nendstream";
  const obj = [
    "",
    "<< /Type /Catalog /Pages 2 0 R >>",
    "",
    "<< /Type /Font /Subtype /Type1 /BaseFont /Helvetica /Encoding /WinAnsiEncoding >>",
    "<< /Type /Font /Subtype /Type1 /BaseFont /Helvetica-Bold /Encoding /WinAnsiEncoding >>",
    stream(
      "/Type /XObject /Subtype /Image /Width 980 /Height 340 /ColorSpace /DeviceRGB /BitsPerComponent 8 /Filter /DCTDecode",
      logo,
    ),
    "<< /Type /ExtGState /ca 0.065 >>",
  ];
  let pages = [],
    cmd = "",
    y,
    extra = "";
  const rect = (x, y, w, h, c) =>
    (cmd +=
      c + " rg " + x + " " + (792 - y - h) + " " + w + " " + h + " re f\n");
  function write(x, y, t, size = 10, bold = false, color = forest) {
    t = String(t)
      .replaceAll("″", '"')
      .replace(/[‘’]/g, "'")
      .replace(/[“”]/g, '"')
      .replace(/[–—]/g, "-")
      .replace(/\s/g, " ");
    if (/[^\x20-\xff]/.test(t)) {
      let can = document.createElement("canvas"),
        ctx = can.getContext("2d");
      can.width = 1350;
      can.height = 64;
      ctx.fillStyle = "white";
      ctx.fillRect(0, 0, 1350, 64);
      ctx.fillStyle = "#073B2A";
      ctx.font = "40px sans-serif";
      ctx.fillText(t, 0, 46, 1340);
      let id = obj.length;
      obj.push(
        stream(
          "/Type /XObject /Subtype /Image /Width 1350 /Height 64 /ColorSpace /DeviceRGB /BitsPerComponent 8 /Filter /DCTDecode",
          atob(can.toDataURL("image/jpeg", 0.97).split(",")[1]),
        ),
      );
      extra += " /T" + id + " " + id + " 0 R";
      cmd +=
        "q 337.5 0 0 16 " +
        x +
        " " +
        (792 - y - 4.5) +
        " cm /T" +
        id +
        " Do Q\n";
      return;
    }
    cmd +=
      color +
      " rg BT /F" +
      (bold ? 2 : 1) +
      " " +
      size +
      " Tf " +
      x +
      " " +
      (792 - y) +
      " Td (" +
      t.replace(/[\\()]/g, "\\$&") +
      ") Tj ET\n";
  }
  function start(title = "Label specifications") {
    cmd =
      "q /Light gs 396 0 0 137.4 108 327.3 cm /Logo Do Q\nq 136 0 0 47.2 40 729 cm /Logo Do Q\n";
    rect(0, 0, 612, 5, forest);
    write(440, 39, "LABEL STUDIO    /    RFQ", 10, true);
    write(
      441,
      55,
      new Date().toLocaleDateString("en-CA", {
        year: "numeric",
        month: "long",
        day: "numeric",
      }),
      9,
      false,
      muted,
    );
    rect(40, 77, 532, 50, forest);
    rect(40, 77, 5, 50, kraft);
    write(57, 109, title, 20, true, "1 1 1");
    write(463, 107, "Custom quote", 12, true, "0.96 0.90 0.77");
    rect(40, 744, 532, 1, kraft);
    write(
      40,
      763,
      "LUDVER PACKAGING    /    Quote request only. Preview only. Supply print files separately.",
      9,
      false,
      muted,
    );
    write(524, 763, "Page " + (pages.length + 1), 9, true);
    y = 147;
  }
  function finish() {
    let content = obj.push(stream("", cmd)) - 1;
    pages.push(
      obj.push(
        "<< /Type /Page /Parent 2 0 R /MediaBox [0 0 612 792] /Resources << /Font << /F1 3 0 R /F2 4 0 R >> /XObject << /Logo 5 0 R " +
          extra +
          " >> /ExtGState << /Light 6 0 R >> >> /Contents " +
          content +
          " 0 R >>",
      ) - 1,
    );
    extra = "";
  }
  start();
  const groups = [
    [
      "01    LABEL & ORDER",
      [
        "Shape",
        "Dimensions",
        "Corners",
        "Radius (mm)",
        "Cut outline instructions",
        "Quantity",
        "Designs",
        "Per design",
      ],
    ],
    [
      "02    MATERIAL & PRINT",
      [
        "Material",
        "Finish",
        "Adhesive",
        "Printing",
        "Effects",
        "Print extras",
        "Ink or Pantone references",
      ],
    ],
    [
      "03    APPLICATION & PRODUCTION",
      [
        "Product",
        "Surface",
        "Container shape",
        "Storage",
        "When applied",
        "Application °C",
        "Storage °C",
        "Requirements",
        "Adhesive review",
        "Look",
        "Budget",
        "Application",
        "Placement",
        "Format",
        "Labels per roll",
        "Core",
        "Unwind",
        "Liner",
        "Perforation",
        "Max roll OD (mm)",
        "Liner width (mm)",
        "Gap (mm)",
        "Core ID (mm)",
        "Custom roll count",
        "Pairing",
      ],
    ],
    [
      "04    ARTWORK & DELIVERY",
      [
        "Artwork",
        "Preview file",
        "Proof",
        "Delivery",
        "Delivery city and country",
        "Needed by",
        "Project notes",
      ],
    ],
  ];
  for (let [title, keys] of groups) {
    const heading = () => {
      rect(40, y - 10, 3, 11, kraft);
      write(50, y, title, 9, true);
      y += 17;
    };
    if (y > 689) {
      finish();
      start();
    }
    heading();
    for (let key of keys) {
      let v = data.find((r) => r[0] === key)?.[1];
      if (v == null) continue;
      let line = "",
        width = 0,
        lines = [];
      for (let c of String(v)) {
        let n = /[ilI., ':/|]/.test(c)
          ? 3.1
          : /[A-Z]/.test(c) && !/[MW]/.test(c)
            ? 7.8
            : /[mwMW@]|[^\x00-\xff]/.test(c)
              ? 10
              : 6;
        if (width + n > 327) {
          lines.push(line);
          line = "";
          width = 0;
        }
        line += c;
        width += n;
      }
      lines.push(line);
      for (let i = 0; i < lines.length; i++) {
        if (y > 727) {
          finish();
          start();
          heading();
        }
        if (!i || y === 164) write(50, y, key, 9.5, false, muted);
        write(218, y, lines[i], 10, true);
        y += 13;
      }
      rect(49, y - 8, 520, 0.42, light);
      y += 4;
    }
    y += 10;
  }
  finish();
  function put(pic, x, top, w, h) {
    let n = obj.length;
    obj.push(
      stream(
        "/Type /XObject /Subtype /Image /Width " +
          pic.w +
          " /Height " +
          pic.h +
          " /ColorSpace /DeviceRGB /BitsPerComponent 8 /Filter /DCTDecode",
        pic.bytes,
      ),
    );
    extra += " /P" + n + " " + n + " 0 R";
    cmd +=
      "q " +
      w +
      " 0 0 " +
      h +
      " " +
      x +
      " " +
      (792 - top - h) +
      " cm /P" +
      n +
      " Do Q\n";
  }
  start("Label preview");
  write(40, 154, "01   ILLUSTRATIVE JAR", 10, true);
  write(318, 154, "02   FLAT LABEL", 10, true);
  put(vis.photo, 40, 166, 252, 252);
  put(vis.flat, 318, 166, 252, 252);
  write(
    40,
    437,
    "Illustrative placement only. Jar and label shown at different scales.",
    9,
    false,
    muted,
  );
  write(
    40,
    454,
    (s.Printing === "Blank"
      ? "Blank label"
      : art
        ? "Customer artwork"
        : "Sample artwork") +
      "   /   " +
      s.Material +
      "   /   " +
      s.Finish,
    10,
    true,
  );
  rect(40, 474, 532, 1, kraft);
  if (s.Format === "Rolls") {
    write(40, 500, "03   LABEL UNWIND", 10, true);
    if (vis.i >= 0) {
      put(vis.icons[0], 48, 518, 204, 174);
      write(280, 554, "Position " + (vis.i + 1), 22, true);
      write(280, 582, vis.i < 4 ? "Outside wound" : "Inside wound", 15, true);
      write(280, 606, edges[vis.i % 4] + " edge first", 15, true);
      write(
        280,
        638,
        "Follow the arrow in the direction of feed.",
        10,
        false,
        muted,
      );
      write(
        280,
        655,
        "The gold line marks the leading edge.",
        10,
        false,
        muted,
      );
    } else {
      write(200, 500, s.Unwind + "  /  Reference only", 10, true);
      for (let j = 0; j < 8; j++) {
        let x = 145 + (j % 4) * 105,
          top = j < 4 ? 511 : 609;
        if (j % 4 === 0)
          write(40, top + 41, j ? "Inside wound" : "Outside wound", 10, true);
        put(vis.icons[j], x, top, 81, 69);
        write(
          x + 4,
          top + 82,
          j + 1 + "   " + edges[j % 4] + " first",
          9,
          true,
        );
      }
      write(
        40,
        717,
        "No position selected. The gold line marks the edge that comes off first.",
        9,
        false,
        muted,
      );
    }
  } else {
    write(40, 500, "03   SUPPLY FORMAT", 10, true);
    write(40, 536, s.Format, 18, true);
    write(
      40,
      563,
      "Roll unwind does not apply to this format.",
      11,
      false,
      muted,
    );
  }
  finish();
  obj[2] =
    "<< /Type /Pages /Kids [" +
    pages.map((i) => i + " 0 R").join(" ") +
    "] /Count " +
    pages.length +
    " >>";
  let out = "%PDF-1.4\n",
    xref = "xref\n0 " + obj.length + "\n0000000000 65535 f \n";
  for (let i = 1; i < obj.length; i++) {
    xref += String(out.length).padStart(10, "0") + " 00000 n \n";
    out += i + " 0 obj\n" + obj[i] + "\nendobj\n";
  }
  out +=
    xref +
    "trailer\n<< /Size " +
    obj.length +
    " /Root 1 0 R >>\nstartxref\n" +
    out.length +
    "\n%%EOF\n";
  return out;
}
function downloadFile(name, type, bytes) {
  let link = document.createElement("a");
  link.href = URL.createObjectURL(
    new Blob([Uint8Array.from(bytes, (c) => c.charCodeAt(0))], { type }),
  );
  link.download = name;
  document.body.append(link);
  link.click();
  link.remove();
  setTimeout(() => URL.revokeObjectURL(link.href), 60000);
}
function savePDF() {
  downloadFile(pdfName, "application/pdf", pdfBytes);
}
function draft(bytes) {
  let boundary = "Ludver_Quote_" + Date.now();
  return [
    "X-Unsent: 1",
    "To: " + recipient,
    "Subject: Custom label quote request - " + fmt(s.Quantity) + " labels",
    "Date: " + new Date().toUTCString(),
    "MIME-Version: 1.0",
    'Content-Type: multipart/mixed; boundary="' + boundary + '"',
    "",
    "--" + boundary,
    "Content-Type: text/plain; charset=UTF-8",
    "",
    "Hello Ludver Packaging,",
    "",
    "Please quote the custom labels described in the attached PDF. Could you also confirm the lead time and any setup costs?",
    "",
    "Thank you,",
    "",
    "--" + boundary,
    'Content-Type: application/pdf; name="' + pdfName + '"',
    'Content-Disposition: attachment; filename="' + pdfName + '"',
    "Content-Transfer-Encoding: base64",
    "",
    btoa(bytes)
      .match(/.{1,76}/g)
      .join("\r\n"),
    "--" + boundary + "--",
    "",
  ].join("\r\n");
}
function emailQuote() {
  downloadFile("Ludver-Quote-Request.eml", "message/rfc822", draft(pdfBytes));
  $("mailhint").textContent =
    "Open the downloaded .eml in your mail app. If it opens read-only, choose Forward and enter " +
    (recipient || "the Ludver email address") +
    ". Check the attachment before sending.";
}
function assist() {
  show(
    "Help me choose",
    "<p>Find a starting point for your product.</p>" +
      [
        [
          "Product",
          "Jam or sauce|Beverage|Oil or dressing|Dry goods|Personal care|Other",
        ],
        [
          "Container",
          "Glass|PET plastic|HDPE plastic|PP plastic|Flexible packaging|Cardboard|Tin or steel",
        ],
        ["When applying", "Dry, room temperature|Cold and dry|Wet or damp"],
        ["Storage", "Dry indoor|Refrigerated|Frozen|Outdoor"],
        ["Look", "Bright and glossy|Subtle matte|Natural kraft|Clear"],
        ["Budget", "Balanced|Lowest cost|Premium"],
      ]
        .map(
          ([k, a], i) =>
            "<label>" +
            k +
            "<select id=g" +
            i +
            ">" +
            list(a)
              .map((v) => "<option>" + v + "</option>")
              .join("") +
            "</select></label>",
        )
        .join("") +
      '<div class=studio-actions><button class=plain onclick="modal.close()">I know what I need</button><button class=primary onclick="recommend()">See my match →</button></div>',
  );
}
function recommend() {
  let [p, c, a, t, l, b] = Array.from(
      { length: 6 },
      (_, i) => $("g" + i).value,
    ),
    wet = a.startsWith("Wet"),
    dry =
      t === "Dry indoor" &&
      a.startsWith("Dry") &&
      ["Dry goods", "Other"].includes(p),
    flex = c === "Flexible packaging",
    mat = flex
      ? l === "Clear"
        ? mats[4]
        : mats[3]
      : l === "Clear"
        ? mats[1]
        : dry && l === "Natural kraft"
          ? mats[9]
          : dry && b === "Lowest cost"
            ? l === "Bright and glossy"
              ? mats[7]
              : mats[8]
            : mats[0],
    adh =
      t === "Frozen"
        ? "Freezer-grade"
        : a.startsWith("Cold")
          ? "Refrigeration-grade"
          : ["HDPE plastic", "PP plastic"].includes(c)
            ? "High-tack"
            : "Permanent",
    finish = mat.includes("paper")
      ? "No coating"
      : l === "Bright and glossy"
        ? "Gloss lamination"
        : "Matte lamination";
  let nextGuide =
    (flex
      ? "PE flexes with a pouch. "
      : mat.includes("paper")
        ? "Paper is a cost-conscious choice for dry products. "
        : mat.includes("PE")
          ? "Flexible film follows the package. "
          : "Film helps resist spills and handling. ") +
    (wet
      ? "The adhesive is provisional. Wet application requires testing on your container. "
      : t === "Frozen"
        ? "Confirm the minimum application and freezer temperatures. "
        : a.startsWith("Cold")
          ? "Check the minimum application temperature. "
          : t === "Refrigerated"
            ? "Apply to a dry container before chilling and verify cold storage performance. "
            : "Test the adhesive on your container. ") +
    (l === "Natural kraft" && !mat.includes("paper")
      ? "Print a kraft look on film. "
      : "") +
    (l === "Clear" ? "Consider white ink under opaque areas. " : "");
  let rec = {
    Product: p,
    Surface: c,
    "When applied": a,

    Look: l,
    Budget: b,
    Material: mat,
    Adhesive: adh,
    Finish: finish,
    Requirements: [
      t,
      ...(t === "Outdoor" ? ["UV protection"] : []),
      ...(wet ? ["Condensation"] : []),
      ...(p === "Oil or dressing" ? ["Oil and grease"] : []),
    ],
  };
  show(
    "Your starting point",
    note("<b>" + mat + " · " + adh + " · " + finish + "</b><br>" + nextGuide) +
      '<p style="margin-top:14px">Applying this updates material, finish, adhesive, surface and storage requirements. Confirm compatibility with samples.</p><div class=studio-actions><button onclick="assist()">Try again</button><button class=primary id=apply>Use these settings →</button></div>',
  );
  $("apply").onclick = () => {
    guide = nextGuide;
    Object.assign(s, rec);
    modal.close();
    go(step === 0 ? 0 : 1);
  };
}
function resetAll() {
  show(
    "Start over?",
    note("This clears your selections and preview artwork.") +
      '<div class=studio-actions><button onclick="modal.close()">Cancel</button><button class=primary onclick="location.reload()">Reset labels</button></div>',
  );
}
render();
