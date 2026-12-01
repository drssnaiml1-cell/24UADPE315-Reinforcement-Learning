// Build the official-format syllabus for 24UADPE315 Reinforcement Learning as DOCX.
// Usage (repo root):  node tools/build_syllabus.js   -> 00_Syllabus/24UADPE315_Syllabus.docx
const fs = require("fs");
const path = require("path");
const {
  Document, Packer, Paragraph, TextRun, Table, TableRow, TableCell, WidthType, AlignmentType,
  ShadingType, BorderStyle, Header, Footer, PageNumber, TabStopType, LevelFormat, VerticalAlign, ImageRun,
} = require("docx");

const NAVY = "0B1F4B", GOLD = "C9A227", LIGHT = "E8ECF5", FONT = "Times New Roman";
const W = 9638; // A4 text width at 0.8" margins (DXA)
const border = { style: BorderStyle.SINGLE, size: 4, color: "7F8AA3" };
const borders = { top: border, bottom: border, left: border, right: border };

const r = (text, o = {}) => new TextRun({ text, font: FONT, size: o.size || 20, bold: o.bold, italics: o.italics, color: o.color });
const p = (text, o = {}) => new Paragraph({
  children: Array.isArray(text) ? text : [r(text, o)], alignment: o.align,
  spacing: { before: o.before ?? 40, after: o.after ?? 40 }, keepNext: o.keepNext,
});
const h = (text) => new Paragraph({
  children: [r(text, { bold: true, size: 22, color: NAVY })], spacing: { before: 200, after: 80 }, keepNext: true,
  border: { bottom: { style: BorderStyle.SINGLE, size: 8, color: GOLD, space: 2 } },
});
const bullet = (text) => new Paragraph({ numbering: { reference: "b", level: 0 }, children: [r(text)], spacing: { before: 20, after: 20 } });

function cell(content, width, o = {}) {
  const paras = (Array.isArray(content) ? content : [content]).map((c) =>
    c instanceof Paragraph ? c : new Paragraph({ children: [r(String(c), { bold: o.bold, size: o.size || 18, color: o.color })], alignment: o.align ?? AlignmentType.LEFT, spacing: { before: 20, after: 20 } }));
  return new TableCell({
    children: paras, width: { size: width, type: WidthType.DXA }, borders, columnSpan: o.span, rowSpan: o.rowSpan,
    verticalAlign: VerticalAlign.CENTER,
    shading: o.fill ? { fill: o.fill, type: ShadingType.CLEAR, color: "auto" } : undefined,
    margins: { top: 40, bottom: 40, left: 80, right: 80 },
  });
}
function table(widths, rows, o = {}) {
  return new Table({
    width: { size: widths.reduce((a, b) => a + b, 0), type: WidthType.DXA }, columnWidths: widths,
    rows: rows.map((row, i) => new TableRow({
      tableHeader: i === 0 && o.header !== false,
      children: row.map((c, j) => {
        if (c && c.__cell) return c.__cell;
        const isHead = (i === 0 && o.header !== false) || (o.firstColHead && j === 0);
        return cell(c, widths[j], { bold: isHead, fill: i === 0 && o.header !== false ? NAVY : (o.firstColHead && j === 0 ? LIGHT : undefined),
          color: i === 0 && o.header !== false ? "FFFFFF" : undefined, align: o.center && j > 0 ? AlignmentType.CENTER : AlignmentType.LEFT, size: o.size });
      }),
    })),
  });
}

// ------------------------------------------------------------------ content
const COS = [
  ["COPE315.1", "Understand the importance of Reinforcement Learning primitives.", "2"],
  ["COPE315.2", "Understand the RL Framework and Markov Decision Process.", "2"],
  ["COPE315.3", "Illustrate the value functions for optimal decision-making.", "3"],
  ["COPE315.4", "Implement dynamic programming to solve complex problems.", "3"],
  ["COPE315.5", "Apply the Monte Carlo methods to solve the real-world problems.", "3"],
];
const MAP = [
  ["COPE315.1", 3, 2, 1, 1, 1, "-", "-", "-", 2, 3, 1, 3, 2, 1, 3],
  ["COPE315.2", 3, 1, 2, 2, 1, "-", "-", "-", 1, 2, 1, 3, 2, 2, 1],
  ["COPE315.3", 2, 3, 2, 3, 1, "-", "-", "-", 3, 1, 1, 3, 1, 1, 1],
  ["COPE315.4", 1, 2, 3, 3, 3, "-", "-", "-", 3, 3, 1, 2, 1, 3, 3],
  ["COPE315.5", 2, 3, 3, 1, 3, "-", "-", "-", 2, 2, 1, 2, 2, 2, 3],
];
const UNITS = [
  ["UNIT I", "REINFORCEMENT LEARNING PRIMITIVES", "09 Hrs",
   "The Reinforcement Learning Problem - Elements of Reinforcement Learning - Limitations and Scope - Multi-arm Bandits - An n-Armed Bandit Problem - Tracking a Non-stationary Problem - Upper-Confidence-Bound Action Selection - Gradient Bandits.",
   "Explain the RL problem and its elements; implement and compare bandit action-selection methods."],
  ["UNIT II", "MARKOV DECISION PROCESS", "09 Hrs",
   "The Agent–Environment Interface - Goal and Rewards - Returns - Unified Notation for Episodic and Continuing Tasks - The Markov Property - Markov Decision Processes - Sequential Decision Making with Evaluative Feedback - Learning Action Values - Estimating Action Values Incrementally.",
   "Formulate sequential decision problems as finite MDPs; compute returns; estimate action values incrementally."],
  ["UNIT III", "VALUE FUNCTIONS & BELLMAN EQUATIONS", "09 Hrs",
   "Specifying Policies - Value Functions - Bellman Equation Derivation - Why Bellman Equations - Optimal Policies - Optimal Value Functions - Using Optimal Value Functions to Get Optimal Policies.",
   "Derive and solve Bellman expectation and optimality equations; extract optimal policies."],
  ["UNIT IV", "DYNAMIC PROGRAMMING", "09 Hrs",
   "Policy Evaluation vs. Control - Iterative Policy Evaluation - Dynamic Programming: Policies - Evaluation - Improvement - Iteration - Value Iteration - Asynchronous Dynamic Programming - Generalized Policy Iteration - Efficiency of Dynamic Programming.",
   "Implement policy evaluation, policy iteration and value iteration; explain GPI and the cost of DP."],
  ["UNIT V", "MONTE CARLO METHODS", "09 Hrs",
   "Monte Carlo Prediction - Estimation of Action Values - Control and Control without Exploring Starts - Off-policy Prediction via Importance Sampling - Incremental Implementation - Off-Policy Monte Carlo Control - Importance Sampling on Truncated Returns - Applications of Reinforcement Learning.",
   "Apply on-policy and off-policy Monte Carlo prediction and control to real-world problems."],
];

const children = [];
children.push(p([r("SANJIVANI UNIVERSITY", { bold: true, size: 28, color: NAVY })], { align: AlignmentType.CENTER, after: 0 }));
children.push(p([r("School of Engineering and Technology · Department of Artificial Intelligence & Data Science", { size: 18 })], { align: AlignmentType.CENTER, after: 0 }));
children.push(p([r("Regulation 2024 (24U Scheme) · B.Tech Artificial Intelligence & Data Science", { size: 18, italics: true })], { align: AlignmentType.CENTER, after: 120 }));

children.push(table([2000, 5838, 600, 600, 600], [
  ["Course Code", "Course Title", "L", "T", "P"],
  ["24UADPE315", "REINFORCEMENT LEARNING", "3", "0", "0"],
], { center: true, size: 20 }));
children.push(p(""));
children.push(table([2400, 7238], [
  ["Category", "Professional Elective (PEC)"],
  ["Type", "Theory"],
  ["Credits", "3"],
  ["Prerequisites", "Basic Programming (Python); probability and linear algebra at first-year level"],
], { header: false, firstColHead: true }));

children.push(h("Course Objectives"));
["To introduce the reinforcement learning problem, its elements, and the exploration–exploitation trade-off through multi-armed bandits.",
 "To formalise sequential decision making as Markov decision processes with rewards, returns and the Markov property.",
 "To develop value functions and Bellman equations as the basis for optimal decision-making.",
 "To solve known MDPs with dynamic programming: policy evaluation, policy iteration and value iteration.",
 "To learn from experience without a model using on-policy and off-policy Monte Carlo methods, and to relate them to real applications."].forEach((t) => children.push(bullet(t)));

children.push(h("Course Outcomes"));
children.push(p("After completing the course, students are expected to achieve the following industry-relevant outcomes."));
children.push(table([1500, 7238, 900], [["CO Number", "Course Outcome", "BTL"], ...COS], { center: false }));

children.push(h("CO–PO / PSO Mapping"));
children.push(p("Mapping of Course Outcomes to Program Outcomes (POs) & Program Specific Outcomes (PSOs):", { size: 18 }));
const head = ["CO", ...Array.from({ length: 12 }, (_, i) => `PO${i + 1}`), "PSO1", "PSO2", "PSO3"];
children.push(table([1438, ...Array(15).fill(546)], [head, ...MAP.map((row) => row.map(String))], { center: true, size: 16 }));
children.push(p("Legend: High (3), Medium (2), Low (1) and No mapping (-)", { size: 16, italics: true }));

children.push(h("Course Contents"));
UNITS.forEach(([u, t, hrs, body, uo]) => {
  children.push(new Paragraph({
    children: [r(`${u}\t${t}\t${hrs}`, { bold: true, color: NAVY })], keepNext: true, spacing: { before: 120, after: 40 },
    tabStops: [{ type: TabStopType.LEFT, position: 1300 }, { type: TabStopType.RIGHT, position: W }],
  }));
  children.push(p(body, { align: AlignmentType.JUSTIFIED }));
  children.push(p([r("Unit outcome: ", { bold: true, size: 18 }), r(uo, { size: 18, italics: true })]));
});
children.push(new Paragraph({ children: [r("Total Hours:\t45 Hrs", { bold: true })], tabStops: [{ type: TabStopType.RIGHT, position: W }], alignment: AlignmentType.RIGHT, spacing: { before: 80 } }));

children.push(h("Learning Resources"));
children.push(p([r("Text Books:", { bold: true })]));
["Richard S. Sutton and Andrew G. Barto, “Reinforcement Learning: An Introduction”, Second Edition, MIT Press, 2018.",
 "Phil Winder, “Reinforcement Learning: Industrial Applications of Intelligent Agents”, O’Reilly Media, First Edition, 2020."].forEach((t, i) => children.push(p(`${i + 1}. ${t}`)));
children.push(p([r("Reference Books:", { bold: true })]));
["Michael Wooldridge, “An Introduction to MultiAgent Systems”, John Wiley, 2002.",
 "Marco Wiering and Martijn van Otterlo (Eds.), “Reinforcement Learning: State-of-the-Art”, Springer, Berlin Heidelberg, 2012."].forEach((t, i) => children.push(p(`${i + 1}. ${t}`)));
children.push(p([r("Online References:", { bold: true })]));
["https://cs234.stanford.edu", "https://huggingface.co/learn/deep-rl-course", "https://www.davidsilver.uk/teaching/"].forEach((t) => children.push(bullet(t)));

children.push(h("Instructional / Implementation Strategies"));
["Lecture-Based Learning", "Problem-Based Learning", "Project-Based Learning", "Flipped Classroom"].forEach((t) => children.push(bullet(t)));

children.push(h("Teaching Pedagogy"));
[["Conceptual Foundation: ", "Begin with the fundamentals — the agent–environment loop, rewards, returns and the exploration–exploitation trade-off — using intuitive examples such as slot machines, gridworlds and games before formal notation."],
 ["Application-Oriented Learning: ", "Connect each method to practical problems — recommendation and pricing (bandits), robotics and inventory control (MDPs, DP), games and treatment policies (Monte Carlo, off-policy evaluation)."],
 ["Use of Technology: ", "Use Python, NumPy, Matplotlib and Gymnasium environments; every unit is supported by executed notebooks that students run, modify and extend."],
 ["Active Learning Techniques: ", "Problem-based learning with hand-worked Bellman backups; think-pair-share on reward design and policy comparison; mini-projects that implement and analyse an algorithm end to end."]]
  .forEach(([a, b]) => children.push(p([r(a, { bold: true }), r(b)], { align: AlignmentType.JUSTIFIED })));

children.push(h("Teaching, Learning and Assessment (TLA) Scheme"));
const tla = [
  ["CI (L)", "CI (T)", "LI (P)", "SL", "Total Hrs (CI+LI+SL)", "Credits (Total/30)", "CIA Exam", "Capstone", "End Sem Theory", "Lab Assess.", "End Lab Assess.", "Total Marks"],
  ["45", "-", "-", "45", "90", "90/30 = 3", "50", "20", "30", "-", "-", "100"],
];
children.push(table(Array(12).fill(803).map((w, i) => (i === 11 ? W - 803 * 11 : w)), tla, { center: true, size: 15 }));
children.push(p("Legend: CI – Classroom Instruction (lecture, tutorial, case method, demonstrations, video demonstration, problem-based learning); LI – Laboratory Instruction; SL – Self Learning (MOOCs, spoken tutorials, online educational resources). Progressive Theory Assessment (T) = CIA Exam + Capstone; End Theory Assessment = End Semester examination.", { size: 16, italics: true }));

children.push(h("Assessment Criteria and Evaluation Methods"));
children.push(p([r("A) Specification Table for Progressive Theory Assessment (T) – CIA Exam – 50 Marks", { bold: true })]));
children.push(table([1400, 2400, 1600, 1200, 1500, 1538], [
  ["CIA Exam", "Unit Number", "Relevant CO(s)", "Total Marks", "Remember & Understand", "Apply, Analyse, Evaluate & Create"],
  ["CIA-1", "Unit-1", "COPE315.1", "10", "4", "6"],
  ["CIA-1", "Unit-2", "COPE315.2", "10", "4", "6"],
  ["CIA-1", "Unit-3 (First Half)", "COPE315.3", "05", "-", "5"],
  ["CIA-2", "Unit-3 (Second Half)", "COPE315.3", "05", "-", "5"],
  ["CIA-2", "Unit-4", "COPE315.4", "10", "4", "6"],
  ["CIA-2", "Unit-5", "COPE315.5", "10", "4", "6"],
  ["", "Total", "", "50", "16", "34"],
], { center: true, size: 17 }));
children.push(p(""));
children.push(p([r("B) Specification Table for Progressive Theory Assessment (T) – Capstone – 20 Marks", { bold: true })]));
children.push(table([2100, 1700, 2238, 1100, 1250, 1250], [
  ["Unit Number & CO", "Capstone Model 1", "Capstone Model 2", "Total Marks", "Remember & Understand", "Apply, Analyse, Evaluate & Create"],
  ["Unit-1 & COPE315.1", "Assignment", "-", "20", "20", "-"],
  ["Unit-2 & COPE315.2", "Assignment", "-", "20", "20", "-"],
  ["Unit-3 & COPE315.3", "Assignment", "-", "20", "-", "20"],
  ["Unit-4 & COPE315.4", "-", "Presentation / Project-Based Learning", "20", "-", "20"],
  ["Unit-5 & COPE315.5", "-", "Presentation / Project-Based Learning", "20", "-", "20"],
  ["Total Marks", "", "", "100", "40", "60"],
  ["Scaled to", "", "", "20", "", ""],
], { center: true, size: 17 }));
children.push(p(""));
children.push(p([r("C) Specification Table for End Theory Assessment (ETA) – End Semester – 30 Marks (Examination Time: 2.5 hrs)", { bold: true })]));
children.push(table([2000, 2400, 1600, 1800, 1838], [
  ["Unit Number", "Relevant CO", "Total Marks", "Remember & Understand", "Apply, Analyse, Evaluate & Create"],
  ["Unit-1", "COPE315.1", "12", "-", "12"],
  ["Unit-2", "COPE315.2", "12", "4", "8"],
  ["Unit-3", "COPE315.3", "12", "-", "12"],
  ["Unit-4", "COPE315.4", "12", "4", "8"],
  ["Unit-5", "COPE315.5", "12", "4", "8"],
  ["Total", "", "60", "12", "48"],
  ["Scaled to", "", "30 Marks", "", ""],
], { center: true, size: 17 }));

children.push(h("Suggested Self-Learning (SL)"));
children.push(table([600, 1600, 1300, 900, 5238], [
  ["SL", "Particulars", "Targeted CO", "No. of Hrs", "Topics"],
  ["1", "Self-Learning Topics", "COPE315.1", "30", "Reinforcement Learning Specialization (University of Alberta) — https://www.coursera.org/specializations/reinforcement-learning. In-depth and academic, but well-structured for learners at all levels."],
  ["2", "Self-Learning Topics", "COPE315.2", "15", "Hugging Face – Deep Reinforcement Learning Course — https://huggingface.co/learn/deep-rl-course. Uses Python + Gymnasium + PyTorch with real examples."],
], { center: false, size: 17 }));

const doc = new Document({
  creator: "Department of AI & DS, Sanjivani University",
  title: "24UADPE315 Reinforcement Learning – Syllabus",
  styles: { default: { document: { run: { font: FONT, size: 20 } } } },
  numbering: { config: [{ reference: "b", levels: [{ level: 0, format: LevelFormat.BULLET, text: "•", alignment: AlignmentType.LEFT, style: { paragraph: { indent: { left: 400, hanging: 260 } } } }] }] },
  sections: [{
    properties: { page: { size: { width: 11906, height: 16838 }, margin: { top: 1000, bottom: 1000, left: 1134, right: 1134 } } },
    headers: { default: new Header({ children: [new Paragraph({ children: [new ImageRun({ type: "png", data: fs.readFileSync(path.join(__dirname, "..", "common", "sanjivani_logo.png")), transformation: { width: 156, height: 38 }, altText: { title: "Sanjivani University", description: "Sanjivani University logo", name: "logo" } }), r("\tREGULATION 2024", { bold: true, size: 16, color: NAVY })], tabStops: [{ type: TabStopType.RIGHT, position: W }], border: { bottom: { style: BorderStyle.SINGLE, size: 8, color: GOLD, space: 2 } } })] }) },
    footers: { default: new Footer({ children: [new Paragraph({ children: [r("SCHOOL OF ENGINEERING AND TECHNOLOGY", { size: 14 }), new TextRun({ children: ["\t24UADPE315 · Page ", PageNumber.CURRENT, " of ", PageNumber.TOTAL_PAGES], font: FONT, size: 14 }), r("\tDEPARTMENT OF AIDS", { size: 14 })], tabStops: [{ type: TabStopType.CENTER, position: W / 2 }, { type: TabStopType.RIGHT, position: W }] })] }) },
    children,
  }],
});

Packer.toBuffer(doc).then((buf) => {
  const out = path.join(__dirname, "..", "00_Syllabus", "24UADPE315_Syllabus.docx");
  fs.writeFileSync(out, buf);
  console.log("wrote", out);
});
