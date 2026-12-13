// Build one PowerPoint deck per unit for 24UADPE315 Reinforcement Learning.
// Usage (repo root): node tools/build_ppts.js   -> decks for modules 15, 16, 17 and 19
// (Unit decks in 02_Presentations are LaTeX Beamer since Dec 2026; set BUILD_LEGACY_UNIT_PPTX=1 for the old PPTX.)
const path = require("path");
const pptxgen = require("pptxgenjs");
// Optional: write the navy/gold palette into the deck's theme (needs the pptx helper; decks are complete without it).
let applyTheme = async () => {};
try { if (process.env.PPTX_SKILL_DIR) ({ applyTheme } = require(path.join(process.env.PPTX_SKILL_DIR, "scripts/apply_theme.js"))); } catch (e) { /* optional */ }
const DECKS = require("./ppt_content.js");
const EXTRA = require("./ppt_content_extra.js");
const TIERS = require("./ppt_tiers.js");

// Restructure a unit deck into Foundation / Application / Production.
function withTiers(unit, deck) {
  const T = TIERS[unit]; if (!T) return deck;
  const s = [...deck.slides];
  const sumIdx = s.findIndex(x => x.kind === "summary");
  const head = [s[0],
    { kind: "cards", title: "How this unit is organised", cards: [["Foundation", T.roadmap[0]], ["Application", T.roadmap[1]], ["Production / Development", T.roadmap[2]]] },
    { kind: "divider", title: "Foundation Level", sub: "Concepts · definitions · derivations · proofs · BTL L1–L2" }];
  const middle = s.slice(1, sumIdx);
  const tail = [{ kind: "divider", title: "Application Level", sub: "Case study · worked problems · lab · analysis · BTL L3–L4" }, ...T.application,
    { kind: "divider", title: "Production / Development Level", sub: "Tested code · reproducibility · deployment · BTL L5–L6" }, ...T.production, ...s.slice(sumIdx)];
  return { ...deck, slides: [...head, ...middle, ...tail] };
}

const ROOT = path.join(__dirname, "..");
const FIG = path.join(ROOT, "06_Notebooks", "figures");
const LOGO = path.join(ROOT, "common", "sanjivani_logo.png");   // 390 x 95 px
const THEME = {
  name: "RL Navy Gold", headFontFace: "Times New Roman", bodyFontFace: "Times New Roman",
  colors: { dk1: "1A1A1A", lt1: "FFFFFF", dk2: "0B1F4B", lt2: "F3F5FA", accent1: "0B1F4B", accent2: "C9A227",
            accent3: "2A9D8F", accent4: "B23A48", accent5: "1D3A75", accent6: "8A6D12", hlink: "1D3A75", folHlink: "8A6D12" },
};

async function build(unit, deck, outFile) {
  const pres = new pptxgen();
  pres.layout = "LAYOUT_16x9";
  pres.theme = { headFontFace: THEME.headFontFace, bodyFontFace: THEME.bodyFontFace };
  pres.title = `24UADPE315 Unit ${unit}: ${deck.title}`;
  pres.author = "Department of AI and DS, Sanjivani University";
  const K = THEME.colors;   // explicit hex colours, so the deck renders identically with or without the theme step
  const C = { text1: K.dk1, text2: K.dk2, background1: K.lt1, background2: K.lt2, accent2: K.accent2, accent5: K.accent5, accent6: K.accent6 };

  const logoCard = (x, y) => [{ rect: { x, y, w: 2.3, h: 0.72, fill: { color: "FFFFFF" }, rectRadius: 0.06 } },
                                { image: { path: LOGO, x: x + 0.1, y: y + 0.08, w: 2.1, h: 2.1 * 95 / 390 } }];
  pres.defineSlideMaster({ title: "DARK", background: { color: THEME.colors.dk2 },
    objects: [...logoCard(7.2, 0.35),{ placeholder: { options: { name: "title", type: "title", x: 0.6, y: 1.6, w: 8.8, h: 1.3, fontSize: 38, bold: true, color: C.background1, fontFace: THEME.headFontFace, valign: "bottom" }, text: "" } },
              { placeholder: { options: { name: "body", type: "body", x: 0.6, y: 3.0, w: 8.8, h: 1.4, fontSize: 18, color: C.accent2, fontFace: THEME.bodyFontFace, valign: "top" }, text: "" } },
              { text: { text: "24UADPE315 Reinforcement Learning  ·  Dept. of AI & DS, Sanjivani University", options: { x: 0.6, y: 5.05, w: 8.8, h: 0.3, fontSize: 10, color: "BFC6D9", fontFace: THEME.bodyFontFace } } }] });
  pres.defineSlideMaster({ title: "CONTENT", background: { color: "FFFFFF" },
    objects: [{ image: { path: LOGO, x: 7.95, y: 0.36, w: 1.6, h: 1.6 * 95 / 390 } },
              { placeholder: { options: { name: "title", type: "title", x: 0.5, y: 0.25, w: 7.3, align: "left", h: 0.75, fontSize: 28, bold: true, color: C.text2, fontFace: THEME.headFontFace, valign: "middle" }, text: "" } },
              { text: { text: "24UADPE315 · Reinforcement Learning", options: { x: 0.5, y: 5.2, w: 6, h: 0.3, fontSize: 9, color: "8A93A8", fontFace: THEME.bodyFontFace } } }],
    slideNumber: { x: 9.0, y: 5.2, w: 0.5, h: 0.3, fontSize: 9, color: "8A93A8" } });
  pres.defineSlideMaster({ title: "DARKCONTENT", background: { color: THEME.colors.dk2 },
    objects: [...logoCard(7.2, 0.27),
              { placeholder: { options: { name: "title", type: "title", x: 0.5, y: 0.25, w: 6.5, align: "left", h: 0.75, fontSize: 28, bold: true, color: C.accent2, fontFace: THEME.headFontFace, valign: "middle" }, text: "" } },
              { text: { text: "24UADPE315 · Reinforcement Learning", options: { x: 0.5, y: 5.2, w: 6, h: 0.3, fontSize: 9, color: "BFC6D9", fontFace: THEME.bodyFontFace } } }],
    slideNumber: { x: 9.0, y: 5.2, w: 0.5, h: 0.3, fontSize: 9, color: "BFC6D9" } });

  const sec = (t) => pres.addSection({ title: t });
  let section = "Introduction";
  sec(section);
  // ---- title slide
  let s = pres.addSlide({ masterName: "DARK", sectionTitle: section });
  s.addText(deck.heading || `Unit ${deck.roman}: ${deck.title}`, { placeholder: "title" });
  s.addText(deck.subtitle || `Course Outcome COPE315.${unit} · ${deck.hours} · BTL ${deck.btl}`, { placeholder: "body" });
  s.addNotes(deck.notes || `Introduce Unit ${deck.roman}.`);

  for (const sl of deck.slides) {
    if (sl.kind === "divider") {
      section = sl.title; sec(section);
      s = pres.addSlide({ masterName: "DARK", sectionTitle: section });
      s.addText(sl.title, { placeholder: "title" });
      if (sl.sub) s.addText(sl.sub, { placeholder: "body" });
      continue;
    }
    s = pres.addSlide({ masterName: sl.kind === "summary" ? "DARKCONTENT" : "CONTENT", sectionTitle: section });
    s.addText(sl.title, { placeholder: "title" });
    if (sl.notes) s.addNotes(sl.notes);

    if (sl.kind === "cards") {
      const n = sl.cards.length, cols = n <= 3 ? n : 2, rows = Math.ceil(n / cols);
      const gw = 9.0, gh = 3.85, gap = 0.25;
      const cw = (gw - gap * (cols - 1)) / cols, ch = (gh - gap * (rows - 1)) / rows;
      sl.cards.forEach(([head, body], i) => {
        const x = 0.5 + (i % cols) * (cw + gap), y = 1.15 + Math.floor(i / cols) * (ch + gap);
        s.addShape(pres.shapes.ROUNDED_RECTANGLE, { x, y, w: cw, h: ch, rectRadius: 0.08, fill: { color: C.background2 }, line: { color: "D5DAE6", width: 0.75 }, objectName: `card${i + 1}` });
        s.addShape(pres.shapes.OVAL, { x: x + 0.18, y: y + 0.18, w: 0.42, h: 0.42, fill: { color: C.accent2 }, line: { type: "none" } });
        s.addText(String(i + 1), { x: x + 0.18, y: y + 0.18, w: 0.42, h: 0.42, align: "center", valign: "middle", fontSize: 14, bold: true, color: C.text2, margin: 0, isTextBox: true });
        s.addText(head, { x: x + 0.72, y: y + 0.14, w: cw - 0.85, h: 0.5, fontSize: 16, bold: true, color: C.text2, valign: "middle", margin: 0, isTextBox: true, fit: "shrink" });
        s.addText(body, { x: x + 0.2, y: y + 0.72, w: cw - 0.4, h: ch - 0.85, fontSize: n > 4 ? 12 : 14, color: C.text1, valign: "top", margin: 0, isTextBox: true, fit: "shrink" });
      });
    } else if (sl.kind === "formula") {
      s.addShape(pres.shapes.ROUNDED_RECTANGLE, { x: 0.5, y: 1.2, w: 9.0, h: 1.35, rectRadius: 0.08, fill: { color: C.text2 }, line: { type: "none" } });
      s.addText(sl.formula, { x: 0.7, y: 1.25, w: 8.6, h: 1.25, fontSize: sl.fsize || 24, color: C.background1, align: "center", valign: "middle", fontFace: "Times New Roman", isTextBox: true, fit: "shrink" });
      s.addText(sl.points.map((t, i) => ({ text: t, options: { bullet: true, breakLine: i < sl.points.length - 1 } })),
        { x: 0.6, y: 2.8, w: 8.8, h: 2.25, fontSize: 15, color: C.text1, valign: "top", paraSpaceAfter: 6, isTextBox: true, fit: "shrink" });
    } else if (sl.kind === "figure") {
      s.addImage({ path: sl.imgPath ? path.join(ROOT, sl.imgPath) : path.join(FIG, sl.img), x: 0.5, y: 1.1, w: 5.6, h: 3.95, sizing: { type: "contain", w: 5.6, h: 3.95 }, altText: sl.alt || sl.title });
      s.addShape(pres.shapes.ROUNDED_RECTANGLE, { x: 6.35, y: 1.1, w: 3.15, h: 3.95, rectRadius: 0.08, fill: { color: C.background2 }, line: { type: "none" } });
      s.addText("What to notice", { x: 6.55, y: 1.25, w: 2.8, h: 0.4, fontSize: 14, bold: true, color: C.accent6, margin: 0, isTextBox: true });
      s.addText(sl.points.map((t, i) => ({ text: t, options: { bullet: true, breakLine: i < sl.points.length - 1 } })),
        { x: 6.55, y: 1.7, w: 2.8, h: 3.2, fontSize: 13, color: C.text1, valign: "top", paraSpaceAfter: 6, isTextBox: true, fit: "shrink" });
    } else if (sl.kind === "table") {
      const rows = [sl.head.map((h) => ({ text: h, options: { bold: true, color: "FFFFFF", fill: { color: THEME.colors.dk2 } } })),
                    ...sl.rows.map((r, i) => r.map((c) => ({ text: String(c), options: { fill: { color: i % 2 ? "FFFFFF" : THEME.colors.lt2 } } })))];
      s.addTable(rows, { x: 0.5, y: 1.15, w: 9.0, colW: sl.colW, fontSize: sl.fsize || 12, color: THEME.colors.dk1, border: { type: "solid", pt: 0.5, color: "D5DAE6" }, valign: "middle", fontFace: THEME.bodyFontFace });
      if (sl.caption) s.addText(sl.caption, { x: 0.5, y: 4.7, w: 9.0, h: 0.4, fontSize: 12, italic: true, color: C.accent5, isTextBox: true });
    } else if (sl.kind === "compare") {
      [[sl.left, 0.5, C.text2], [sl.right, 5.1, C.accent6]].forEach(([col, x, colr]) => {
        s.addShape(pres.shapes.ROUNDED_RECTANGLE, { x, y: 1.15, w: 4.4, h: 3.9, rectRadius: 0.08, fill: { color: C.background2 }, line: { type: "none" } });
        s.addText(col[0], { x: x + 0.2, y: 1.25, w: 4.0, h: 0.5, fontSize: 18, bold: true, color: colr, margin: 0, isTextBox: true });
        s.addText(col[1].map((t, i) => ({ text: t, options: { bullet: true, breakLine: i < col[1].length - 1 } })),
          { x: x + 0.2, y: 1.8, w: 4.0, h: 3.1, fontSize: 14, color: C.text1, valign: "top", paraSpaceAfter: 6, isTextBox: true, fit: "shrink" });
      });
    } else if (sl.kind === "steps") {
      const n = sl.steps.length, w = (9.0 - 0.2 * (n - 1)) / n;
      sl.steps.forEach(([head, body], i) => {
        const x = 0.5 + i * (w + 0.2);
        s.addShape(pres.shapes.ROUNDED_RECTANGLE, { x, y: 1.3, w, h: 3.6, rectRadius: 0.08, fill: { color: i % 2 ? C.background2 : "FFFFFF" }, line: { color: "D5DAE6", width: 0.75 } });
        s.addShape(pres.shapes.OVAL, { x: x + w / 2 - 0.3, y: 1.45, w: 0.6, h: 0.6, fill: { color: C.text2 }, line: { type: "none" } });
        s.addText(String(i + 1), { x: x + w / 2 - 0.3, y: 1.45, w: 0.6, h: 0.6, align: "center", valign: "middle", fontSize: 18, bold: true, color: C.accent2, margin: 0, isTextBox: true });
        s.addText(head, { x: x + 0.1, y: 2.15, w: w - 0.2, h: 0.55, fontSize: 14, bold: true, color: C.text2, align: "center", isTextBox: true, fit: "shrink" });
        s.addText(body, { x: x + 0.15, y: 2.75, w: w - 0.3, h: 2.05, fontSize: 12, color: C.text1, valign: "top", isTextBox: true, fit: "shrink" });
      });
    } else if (sl.kind === "diagram") {
      const capH = sl.caption ? 0.45 : 0;
      s.addImage({ path: path.join(ROOT, sl.imgPath), x: 0.5, y: 1.1, w: 9.0, h: 3.95 - capH, sizing: { type: "contain", w: 9.0, h: 3.95 - capH }, altText: sl.alt || sl.title });
      if (sl.caption) s.addText(sl.caption, { x: 0.5, y: 4.65, w: 9.0, h: 0.4, fontSize: 12, italic: true, color: C.accent5, align: "center", isTextBox: true });
    } else if (sl.kind === "summary") {
      s.addText(sl.points.map((t, i) => ({ text: t, options: { bullet: true, breakLine: i < sl.points.length - 1 } })),
        { x: 0.6, y: 1.15, w: 8.8, h: 3.8, fontSize: 16, color: C.background1, valign: "top", paraSpaceAfter: 8, isTextBox: true, fit: "shrink" });
    }
  }
  const out = outFile || path.join(ROOT, "02_Presentations", `24UADPE315_PPT_Unit${unit}.pptx`);
  await pres.writeFile({ fileName: out });
  await applyTheme(out, THEME);
  console.log("wrote", out);
}

(async () => {
  // Unit decks (02_Presentations) are now LaTeX Beamer: see 02_Presentations/src and build.sh step [6a].
  if (process.env.BUILD_LEGACY_UNIT_PPTX) for (const [u, d] of Object.entries(DECKS)) await build(u, withTiers(u, d));
  for (const d of EXTRA) await build(null, d, path.join(ROOT, d.out));
})();
