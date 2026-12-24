const pptxgen = require("pptxgenjs");
const React = require("react");
const ReactDOMServer = require("react-dom/server");
const sharp = require("sharp");
const fa = require("react-icons/fa");
const { applyTheme } = require(process.env.SKILL + "/scripts/apply_theme.js");

const OUT = process.argv[2] || "deck.pptx";
const THEME = {
  name: "Kant Duty",
  headFontFace: "Cambria",
  bodyFontFace: "Calibri",
  colors: {
    dk1: "1B1F24", lt1: "FFFFFF", dk2: "22313F", lt2: "EEF1F4",
    accent1: "B23A48", accent2: "2F6E73", accent3: "D98E04", accent4: "5B6C7D",
    accent5: "8C2F39", accent6: "3E7C59", hlink: "2F6E73", folHlink: "5B6C7D",
  },
};
const HEX = THEME.colors;

async function icon(Comp, color = "FFFFFF", size = 256) {
  const svg = ReactDOMServer.renderToStaticMarkup(React.createElement(Comp, { color: "#" + color, size: String(size) }));
  const buf = await sharp(Buffer.from(svg)).png().toBuffer();
  return "image/png;base64," + buf.toString("base64");
}

(async () => {
  const pres = new pptxgen();
  pres.layout = "LAYOUT_16x9"; // 10 x 5.625
  pres.author = "Nicanor Maswili";
  pres.title = "Falsifying Information at Work: A Kantian Analysis (Revised)";
  pres.theme = { headFontFace: THEME.headFontFace, bodyFontFace: THEME.bodyFontFace };
  const C = pres.SchemeColor;

  pres.defineSlideMaster({
    title: "Title Dark",
    background: { color: C.text2 },
    objects: [
      { placeholder: { options: { name: "title", type: "title", x: 0.6, y: 1.2, w: 8.8, h: 1.6, fontSize: 38, bold: true, color: C.background1, valign: "bottom", align: "left" }, text: "" } },
      { placeholder: { options: { name: "body", type: "body", x: 0.6, y: 3.0, w: 8.8, h: 1.9, fontSize: 16, color: C.background2, valign: "top", align: "left" }, text: "" } },
    ],
  });
  pres.defineSlideMaster({
    title: "Content Light",
    background: { color: C.background1 },
    objects: [
      { placeholder: { options: { name: "title", type: "title", x: 0.5, y: 0.3, w: 9.0, h: 0.75, fontSize: 30, bold: true, color: C.text2, valign: "middle", align: "left" }, text: "" } },
    ],
    slideNumber: { x: 9.1, y: 5.2, w: 0.5, h: 0.3, fontSize: 10, color: C.accent4, align: "right" },
  });

  const I = {
    file: await icon(fa.FaFileSignature), globe: await icon(fa.FaGlobeAfrica), user: await icon(fa.FaUserShield),
    land: await icon(fa.FaLandmark), scale: await icon(fa.FaBalanceScale), warn: await icon(fa.FaExclamationTriangle),
    book: await icon(fa.FaBookOpen), check: await icon(fa.FaCheckCircle), car: await icon(fa.FaCarSide),
    server: await icon(fa.FaServer), q: await icon(fa.FaQuestionCircle), handshake: await icon(fa.FaHandshake),
  };
  const circ = (s, img, x, y, color, d = 0.7, name = "icon") => {
    s.addShape(pres.shapes.OVAL, { x, y, w: d, h: d, fill: { color }, line: { color, width: 0 }, objectName: name + " circle" });
    s.addImage({ data: img, x: x + d * 0.22, y: y + d * 0.22, w: d * 0.56, h: d * 0.56, objectName: name, altText: name });
  };
  const card = (s, x, y, w, h, name, fill = C.background2) =>
    s.addShape(pres.shapes.ROUNDED_RECTANGLE, { x, y, w, h, fill: { color: fill }, line: { color: fill, width: 0 }, rectRadius: 0.12, objectName: name });
  const txt = (s, t, o) => s.addText(t, Object.assign({ isTextBox: true, margin: 0, color: C.text1, fontSize: 15, valign: "top" }, o));
  const content = (title, section) => {
    const s = pres.addSlide({ masterName: "Content Light", sectionTitle: section });
    s.addText(title, { placeholder: "title" });
    return s;
  };

  // 1 Title
  pres.addSection({ title: "Introduction" });
  let s = pres.addSlide({ masterName: "Title Dark", sectionTitle: "Introduction" });
  s.addText("Falsifying Information at Work: A Kantian Analysis", { placeholder: "title" });
  s.addText([
    { text: "Applying the three formulations of the categorical imperative", options: { breakLine: true, italic: true } },
    { text: " ", options: { breakLine: true, fontSize: 8 } },
    { text: "Nicanor Maswili", options: { breakLine: true, bold: true } },
    { text: "PHIL 1404 Global Ethics, University of the People", options: { breakLine: true } },
    { text: "Instructor: Louis Aurel Messi  |  Unit 7 revised version, December 2026" },
  ], { placeholder: "body" });
  circ(s, I.scale, 8.4, 0.45, C.accent1, 0.95, "balance icon");
  s.addNotes("Hello everyone, my name is Nicanor Maswili. In this presentation I look at one workplace wrong, falsifying information at work, and I test it against Immanuel Kant's categorical imperative. I will assume you have never studied Kant, so I will explain each term in plain language before I use it. This revised version answers my classmates' feedback with an honest path for Alex, a clearer workplace policy, and a fuller reply on the Golden Rule.");

  // 2 Overview
  s = content("Overview", "Introduction");
  const steps = [["1", "The scenario", "A falsified outage report, and a real case"], ["2", "Kant's key terms", "Duty, maxim, categorical imperative"], ["3", "Three formulations", "Universal law, humanity, kingdom of ends"], ["4", "An objection", "What if the lie protects jobs?"], ["5", "The honest path", "Truth for the client, fair advocacy for the team"], ["6", "Conclusion", "What all three formulations require"]];
  steps.forEach(([n, h, d], i) => {
    const y = 1.2 + i * 0.62;
    s.addShape(pres.shapes.OVAL, { x: 0.7, y, w: 0.55, h: 0.55, fill: { color: i === 2 ? C.accent1 : C.accent2 }, line: { width: 0, color: C.accent2 }, objectName: "step " + n });
    txt(s, n, { x: 0.7, y, w: 0.55, h: 0.55, align: "center", valign: "middle", color: C.background1, bold: true, fontSize: 18 });
    txt(s, h, { x: 1.5, y: y - 0.02, w: 3.6, h: 0.35, bold: true, fontSize: 17, color: C.text2 });
    txt(s, d, { x: 1.5, y: y + 0.29, w: 4.2, h: 0.3, fontSize: 14, color: C.accent4 });
  });
  card(s, 6.2, 1.3, 3.2, 3.55, "question card", C.text2);
  circ(s, I.q, 7.4, 1.55, C.accent3, 0.8, "question icon");
  txt(s, "Guiding question", { x: 6.45, y: 2.55, w: 2.7, h: 0.35, bold: true, color: C.background1, align: "center", fontSize: 16 });
  txt(s, "Can falsifying a work record ever be right if it seems to help people?", { x: 6.45, y: 3.0, w: 2.7, h: 1.6, color: C.background2, align: "center", italic: true, fontSize: 15 });
  s.addNotes("Here is the plan: the scenario, three key terms, the three formulations applied to the case, an objection, and an honest path Alex could take instead. Keep one question in mind: can falsifying a work record ever be right if it seems to help people?");

  // 3 Scenario
  pres.addSection({ title: "Scenario and terms" });
  s = content("The scenario: a falsified outage report", "Scenario and terms");
  card(s, 0.5, 1.25, 4.4, 3.65, "story card");
  circ(s, I.server, 0.75, 1.45, C.accent1, 0.7, "server icon");
  txt(s, "A cloud engineer, Alex", { x: 1.6, y: 1.58, w: 3.1, h: 0.4, bold: true, fontSize: 17, color: C.text2 });
  txt(s, [
    { text: "A database outage lasts three hours.", options: { bullet: true, breakLine: true } },
    { text: "Alex edits the incident report to say 20 minutes.", options: { bullet: true, breakLine: true } },
    { text: "The monthly report shows 99.9% uptime, so the team keeps its bonus and the client is not refunded.", options: { bullet: true } },
  ], { x: 0.8, y: 2.35, w: 3.9, h: 2.4, fontSize: 15, paraSpaceAfter: 8 });
  card(s, 5.1, 1.25, 4.4, 3.65, "real case card", C.text2);
  circ(s, I.car, 5.35, 1.45, C.accent3, 0.7, "car icon");
  txt(s, "A real case: Volkswagen", { x: 6.2, y: 1.58, w: 3.1, h: 0.4, bold: true, fontSize: 17, color: C.background1 });
  txt(s, "590,000", { x: 5.4, y: 2.3, w: 3.9, h: 0.75, bold: true, fontSize: 44, color: C.accent3, fontFace: "Cambria" });
  txt(s, "US diesel cars with software that cheated emissions tests", { x: 5.4, y: 3.05, w: 3.9, h: 0.55, fontSize: 14, color: C.background2 });
  txt(s, "Up to 40 times the nitrogen oxide limit on the road (EPA, 2026)", { x: 5.4, y: 3.75, w: 3.9, h: 0.75, fontSize: 14, color: C.background2, italic: true });
  s.addNotes("My scenario is a cloud engineer I will call Alex. A database outage lasts three hours, but Alex edits the incident report to say twenty minutes. The monthly report then shows 99.9 percent uptime, so the team keeps its bonus and the client is not refunded. Alex is made up, but falsified data is real. The US Environmental Protection Agency found that Volkswagen sold about 590,000 diesel cars with software that cheated emissions tests, so on the road they emitted up to 40 times the legal limit of nitrogen oxides.");

  // 4 Key terms
  s = content("Three terms we need", "Scenario and terms");
  const terms = [
    [I.book, C.accent2, "Deontology", "From the Greek deon, \"duty\". Actions are right or wrong in themselves, not because of their results (Kranak, 2019)."],
    [I.file, C.accent1, "Maxim", "The personal rule behind an action: the action, the circumstances, and the purpose (Kranak, 2019)."],
    [I.scale, C.accent3, "Categorical imperative", "A command that binds everyone, whatever they want. A hypothetical one says \"If you want A, do B\" (Kranak, 2019)."],
  ];
  terms.forEach(([img, col, h, d], i) => {
    const x = 0.5 + i * 3.07;
    card(s, x, 1.3, 2.86, 3.55, h + " card");
    circ(s, img, x + 1.08, 1.5, col, 0.7, h + " icon");
    txt(s, h, { x: x + 0.2, y: 2.35, w: 2.46, h: 0.45, bold: true, fontSize: 17, align: "center", color: C.text2 });
    txt(s, d, { x: x + 0.22, y: 2.85, w: 2.42, h: 1.9, fontSize: 14 });
  });
  s.addNotes("Three terms. Deontology comes from the Greek word deon, meaning duty. A deontologist judges an act by whether it is right or wrong in itself, not by its results. A maxim is the personal rule behind what you do: the action, the situation, and your purpose. And Kant separates two kinds of commands. A hypothetical imperative depends on what you want: if you want to pass, study. A categorical imperative binds you no matter what you want, like 'do not steal'. Kant says one supreme categorical imperative stands behind all our duties, and he states it in three ways.");

  // 5-6 Formula 1
  pres.addSection({ title: "The three formulations" });
  s = content("Formulation 1: universal law", "The three formulations");
  circ(s, I.globe, 0.6, 1.35, C.accent2, 0.9, "globe icon");
  txt(s, "“Act only in accordance with that maxim through which you can at the same time will that it become a universal law.”", { x: 1.75, y: 1.3, w: 7.6, h: 1.0, italic: true, fontSize: 18, color: C.text2, fontFace: "Cambria" });
  txt(s, "Groundwork 4:421, quoted in Kranak (2019)", { x: 1.75, y: 2.3, w: 7.6, h: 0.3, fontSize: 12, color: C.accent4 });
  const t1 = [["State the maxim", "What rule am I really following?"], ["Universalize it", "Imagine everyone follows it."], ["Look for a contradiction", "If the rule defeats itself, it is forbidden."]];
  t1.forEach(([h, d], i) => {
    const x = 0.5 + i * 3.07;
    card(s, x, 3.0, 2.86, 1.85, "test step " + (i + 1));
    txt(s, "Step " + (i + 1), { x: x + 0.25, y: 3.15, w: 2.4, h: 0.3, fontSize: 13, bold: true, color: C.accent1 });
    txt(s, h, { x: x + 0.25, y: 3.45, w: 2.4, h: 0.4, fontSize: 17, bold: true, color: C.text2 });
    txt(s, d, { x: x + 0.25, y: 3.9, w: 2.4, h: 0.8, fontSize: 14 });
  });
  s.addNotes("The first formulation is the formula of universal law. In everyday words: only act on a rule that you could want everyone to follow. It works as a three-step test. Say what your rule really is, imagine everyone following it, and check whether the rule then defeats itself. Kant's example is a false promise: if everyone made one whenever they needed money, promises would mean nothing, so the false promise could not work. Kant calls this a contradiction in conception, and it means the act is forbidden.");

  s = content("Formulation 1 applied to Alex", "The three formulations");
  card(s, 0.5, 1.25, 9.0, 0.95, "maxim card", C.text2);
  txt(s, [{ text: "Alex's maxim: ", options: { bold: true, color: C.accent3 } }, { text: "“When the truth would cost me, I will falsify a work report to get what I want.”", options: { italic: true, color: C.background1 } }], { x: 0.8, y: 1.38, w: 8.4, h: 0.7, fontSize: 17, valign: "middle" });
  const f1 = [[I.globe, C.accent2, "Universalize", "Every employee falsifies reports whenever the truth is costly."], [I.warn, C.accent1, "Contradiction", "Nobody trusts any report, so a false report can no longer deceive anyone."], [I.check, C.accent6, "Verdict", "The maxim defeats itself. Alex has a strict duty not to falsify."]];
  f1.forEach(([img, col, h, d], i) => {
    const x = 0.5 + i * 3.07;
    circ(s, img, x, 2.55, col, 0.65, h + " icon");
    txt(s, h, { x: x + 0.8, y: 2.65, w: 2.0, h: 0.45, fontSize: 17, bold: true, color: C.text2 });
    txt(s, d, { x, y: 3.35, w: 2.8, h: 1.2, fontSize: 15 });
  });
  txt(s, "The point is logical, not about bad outcomes: the rule cannot even be willed for everyone (Kranak, 2019).", { x: 0.5, y: 4.6, w: 8.5, h: 0.45, fontSize: 13, italic: true, color: C.accent4 });
  s.addNotes("Now Alex. Alex's maxim is: when the truth would cost me, I will falsify a work report to get what I want. Universalize it. Every employee in every company falsifies reports whenever the truth is costly. Then no report could be trusted, and a false one would fool no one. The rule needs trust in reports to work, yet it destroys that trust, so it contradicts itself, exactly like the false promise. Notice that Kant is not saying the result would be bad. He is saying the rule cannot be willed for everyone at all. So Alex has a strict duty not to falsify.");

  // 7-8 Formula 2
  s = content("Formulation 2: humanity as an end", "The three formulations");
  circ(s, I.user, 0.6, 1.35, C.accent1, 0.9, "person icon");
  txt(s, "“So act that you use humanity, whether in your own person or in the person of any other, always at the same time as an end, never merely as a means.”", { x: 1.75, y: 1.3, w: 7.6, h: 1.0, italic: true, fontSize: 18, color: C.text2, fontFace: "Cambria" });
  txt(s, "Groundwork 4:429, quoted in Kranak (2019)", { x: 1.75, y: 2.3, w: 7.6, h: 0.3, fontSize: 12, color: C.accent4 });
  card(s, 0.5, 3.0, 4.4, 1.85, "allowed card");
  txt(s, "As a means: allowed", { x: 0.75, y: 3.15, w: 4.0, h: 0.4, bold: true, fontSize: 16, color: C.accent6 });
  txt(s, "Hiring a plumber and paying the agreed price serves both people's ends.", { x: 0.75, y: 3.6, w: 3.95, h: 1.1, fontSize: 15 });
  card(s, 5.1, 3.0, 4.4, 1.85, "forbidden card");
  txt(s, "Merely as a means: forbidden", { x: 5.35, y: 3.15, w: 4.0, h: 0.4, bold: true, fontSize: 16, color: C.accent1 });
  txt(s, "Deceiving people removes their choice. “Any time we deceive someone” we use them as a mere means (Kranak, 2019).", { x: 5.35, y: 3.6, w: 3.95, h: 1.1, fontSize: 15 });
  s.addNotes("The second formulation is about dignity. Things have a price, but people have dignity, because they can reason and choose for themselves. So never treat a person merely as a tool. The word 'merely' matters. When I hire a plumber, I use the plumber as a means, but I also respect them and pay the agreed price, so we both get what we want. What is forbidden is using someone only as a tool, and the textbook says that any time we deceive someone, we treat them this way, because we take away their chance to decide for themselves.");

  s = content("Formulation 2 applied: who is used?", "The three formulations");
  const f2 = [[I.handshake, C.accent2, "The client", "Pays and plans around a service level that was never delivered, and loses the refund it is owed."], [I.land, C.accent3, "The managers", "Make budget and staffing decisions on false data, so their choices serve Alex's goal."], [I.server, C.accent1, "Colleagues", "On-call engineers cannot fix the real cause, because the record hides it."], [I.user, C.accent5, "Alex themself", "Trades their own honesty for a bonus, putting money above their worth as a rational person."]];
  f2.forEach(([img, col, h, d], i) => {
    const x = 0.5 + (i % 2) * 4.6, y = 1.25 + Math.floor(i / 2) * 1.85;
    card(s, x, y, 4.4, 1.7, h + " card");
    circ(s, img, x + 0.2, y + 0.25, col, 0.65, h + " icon");
    txt(s, h, { x: x + 1.05, y: y + 0.2, w: 3.15, h: 0.4, bold: true, fontSize: 17, color: C.text2 });
    txt(s, d, { x: x + 1.05, y: y + 0.6, w: 3.2, h: 1.0, fontSize: 14 });
  });
  s.addNotes("So who does Alex use merely as a means? The client, who pays for service that was never delivered and loses its refund. The managers, whose budget and staffing decisions now serve Alex's goal without their consent. And the on-call colleagues, who cannot fix a cause the record hides. And Kant adds duties to ourselves. By trading their honesty for a bonus, Alex puts money above their own worth as a rational person. Formulation two reaches the same verdict as formulation one: forbidden.");

  // 9-10 Formula 3
  s = content("Formulation 3: the kingdom of ends", "The three formulations");
  circ(s, I.land, 0.6, 1.35, C.accent3, 0.9, "landmark icon");
  txt(s, "“Act in accordance with the maxims of a member giving universal laws for a merely possible kingdom of ends.”", { x: 1.75, y: 1.3, w: 7.6, h: 1.0, italic: true, fontSize: 18, color: C.text2, fontFace: "Cambria" });
  txt(s, "Groundwork 4:439, quoted in Kranak (2019)", { x: 1.75, y: 2.3, w: 7.6, h: 0.3, fontSize: 12, color: C.accent4 });
  card(s, 0.5, 3.0, 9.0, 1.85, "plain meaning card", C.text2);
  txt(s, "In plain words", { x: 0.8, y: 3.15, w: 8.4, h: 0.35, bold: true, fontSize: 16, color: C.accent3 });
  txt(s, "Picture a community where every rational person is both a lawmaker and a subject of the same laws, and everyone treats everyone as an end. Act only on rules that every member could make law. This rests on autonomy: we give the moral law to ourselves (Kranak, 2019).", { x: 0.8, y: 3.55, w: 8.4, h: 1.2, fontSize: 15, color: C.background1 });
  s.addNotes("The third formulation asks us to imagine a kingdom of ends. A kingdom here just means a community under shared laws. In this community every rational person is both a lawmaker and someone who must obey the laws, and everyone treats everyone else as an end. Kant's idea is autonomy, which means self-rule. Moral laws are not forced on us from outside. We make them ourselves through reason, and because reason is the same in everyone, fully rational people would agree on the same laws.");

  s = content("Formulation 3 applied to Alex", "The three formulations");
  card(s, 0.5, 1.25, 4.4, 3.6, "proposed law card");
  txt(s, "Proposed law", { x: 0.75, y: 1.4, w: 3.9, h: 0.35, bold: true, fontSize: 16, color: C.accent1 });
  txt(s, "“Any member may falsify records when it helps them.”", { x: 0.75, y: 1.8, w: 3.9, h: 0.8, italic: true, fontSize: 17, color: C.text2, fontFace: "Cambria" });
  txt(s, [
    { text: "As a lawmaker, Alex would also be its victim the next time someone else lies to them.", options: { bullet: true, breakLine: true } },
    { text: "No member could freely agree to be deceived.", options: { bullet: true } },
  ], { x: 0.75, y: 2.7, w: 3.95, h: 2.0, fontSize: 15, paraSpaceAfter: 8 });
  card(s, 5.1, 1.25, 4.4, 3.6, "law they would make card", C.text2);
  txt(s, "The law they would make", { x: 5.35, y: 1.4, w: 3.9, h: 0.35, bold: true, fontSize: 16, color: C.accent3 });
  txt(s, "“Report every incident truthfully.”", { x: 5.35, y: 1.8, w: 3.9, h: 0.5, italic: true, fontSize: 17, color: C.background1, fontFace: "Cambria" });
  txt(s, [
    { text: "Honest mistake: ", options: { bold: true, color: C.accent3 } }, { text: "a blameless review that fixes the system, so no one fears the truth.", options: { breakLine: true } },
    { text: "Deliberate falsifying: ", options: { bold: true, color: C.accent3 } }, { text: "real consequences, because it wrongs every member.", options: {} },
  ], { x: 5.35, y: 2.45, w: 3.9, h: 2.3, fontSize: 15, color: C.background2, paraSpaceAfter: 10 });
  s.addNotes("Now picture Alex's company as a kingdom of ends, where everyone helps write the rules. Could the members pass a law that says anyone may falsify records when it helps them? No. Alex would be a lawmaker, but also a victim the next time someone lies to them, and no rational member could freely agree to be deceived. A classmate asked how such a community would treat honest mistakes and deliberate lies. I think the members would make two rules. When someone reports an honest mistake, the company runs a blameless review that fixes the system, so nobody has a reason to fear the truth. But when someone falsifies a record on purpose, there are real consequences, because that person has broken a law that every member agreed to. This removes the fear that pushed Alex to lie while keeping people accountable. All three formulations now agree.");

  // 11 Objection
  pres.addSection({ title: "Objection and conclusion" });
  s = content("Objection: “But the lie protects jobs”", "Objection and conclusion");
  const ob = [[I.warn, C.accent1, "Consequences are uncertain", "Kant's murderer-at-the-door case: a lie can still lead to harm, and you share the blame (Kranak, 2019). A hidden outage can return worse."], [I.check, C.accent6, "Motive matters", "Only an act done from duty has full moral worth. Honesty for fear of being caught is not yet good will (Kranak, 2019)."], [I.handshake, C.accent2, "Not just the Golden Rule", "Alex might accept a lie that saves a job, but desires differ, so they are a doubtful basis for a duty that binds everyone (New World Encyclopedia, n.d.)."]];
  ob.forEach(([img, col, h, d], i) => {
    const x = 0.5 + i * 3.07;
    card(s, x, 1.25, 2.86, 3.6, h + " card");
    circ(s, img, x + 0.2, 1.45, col, 0.65, h + " icon");
    txt(s, h, { x: x + 0.2, y: 2.25, w: 2.5, h: 0.65, bold: true, fontSize: 16, color: C.text2 });
    txt(s, d, { x: x + 0.2, y: 2.9, w: 2.5, h: 1.9, fontSize: 14 });
  });
  s.addNotes("A utilitarian might object: the lie protected the team's jobs, so it did more good than harm. Kant has three replies. First, consequences are uncertain. In his famous example, lying to a murderer at your door can still get your friend killed, and then you share the blame. A hidden outage can come back worse. Second, motive matters. An act has full moral worth only when it is done from duty, so being honest just to avoid getting caught is not yet a good will. Third, this is not just the Golden Rule. Alex might not mind a lie that saves a job, but another person would want the truth. The encyclopedia article says desires are a doubtful basis for a categorical imperative. Kant's test rests on reason, which is the same for everyone, so it gives one answer for all.");

  // 12 Honest path (new in revision)
  s = content("The honest path: same goals, no deception", "Objection and conclusion");
  const hp = [
    [I.handshake, C.accent2, "Tell the client, then let them choose", "Alex reports all three hours. If the informed client decides to waive the refund to keep a good partnership, that is now the client's own end, not Alex's end forced on them (Kranak, 2019)."],
    [I.land, C.accent3, "Make an honest case for the team", "Alex can show managers how fast the team recovered and propose a fairer bonus measure. Honest persuasion appeals to their reason, while a false report goes around it."],
  ];
  hp.forEach(([img, col, h, d], i) => {
    const x = 0.5 + i * 4.6;
    card(s, x, 1.25, 4.4, 2.75, h + " card");
    circ(s, img, x + 0.2, 1.45, col, 0.65, h + " icon");
    txt(s, h, { x: x + 1.05, y: 1.45, w: 3.15, h: 0.7, bold: true, fontSize: 16, color: C.text2, valign: "middle" });
    txt(s, d, { x: x + 0.25, y: 2.3, w: 3.9, h: 1.6, fontSize: 14 });
  });
  card(s, 0.5, 4.15, 9.0, 0.75, "duty card", C.text2);
  txt(s, "If the answer is still no, Alex accepts the cost. The duty is to be truthful, not to win the bonus.", { x: 0.8, y: 4.2, w: 8.4, h: 0.65, fontSize: 15, italic: true, color: C.background1, valign: "middle" });
  s.addNotes("My classmates asked: could Alex be honest and still protect the team? Yes, if the means are honest. First, Alex tells the client the full three hours. Suppose the client says, you fixed it quickly, keep the money. The result looks like the lie, but morally it is completely different. The textbook explains that using someone as a mere means is forcing them to take on our ends. Here the client chooses freely, with the full facts, so the client is treated as an end. Second, Alex can make an honest case to management: show how fast the team recovered, and suggest a fairer way to measure the bonus. Persuasion speaks to the managers' reason, while a false report goes around it. And if the answer is still no, Alex accepts the cost. The duty is to tell the truth, not to win the bonus.");

  // 13 Conclusion
  s = pres.addSlide({ masterName: "Title Dark", sectionTitle: "Objection and conclusion" });
  s.addText("Conclusion: all three formulations forbid it", { placeholder: "title" });
  const con = [["Universal law", "The maxim defeats itself when everyone follows it."], ["Humanity", "Clients, managers, and colleagues are used merely as means."], ["Kingdom of ends", "No rational lawmaker could agree to be deceived."]];
  con.forEach(([h, d], i) => {
    const x = 0.6 + i * 2.95;
    txt(s, h, { x, y: 3.0, w: 2.7, h: 0.35, bold: true, fontSize: 16, color: C.accent3 });
    txt(s, d, { x, y: 3.4, w: 2.7, h: 0.9, fontSize: 14, color: C.background2 });
  });
  txt(s, "What Alex should do: report the three hours truthfully, then argue for the team honestly.", { x: 0.6, y: 4.45, w: 8.8, h: 0.5, fontSize: 15, italic: true, color: C.background1 });
  s.addNotes("To sum up, all three formulations give the same answer. Under universal law, the maxim of falsifying reports defeats itself. Under humanity, Alex uses the client, the managers and the colleagues merely as means. And in a kingdom of ends, no rational lawmaker could agree to be deceived. So what should Alex do? Report the full three hours, explain the cause, and then argue for the team honestly. If that fails, Alex accepts the cost, even if it means losing the bonus. For Kant, that is what respect for other people, and for Alex's own dignity, requires. Thank you for watching. I welcome your feedback.");

  // 14 References
  s = content("References", "Objection and conclusion");
  const refs = [
    [["Kranak, J. (2019). Kantian deontology. In G. Matthews & C. Hendricks (Eds.), ", false], ["Introduction to philosophy: Ethics", true], [". Rebus Community. https://press.rebus.community/intro-to-phil-ethics/chapter/kantian-deontology/", false]],
    [["McCombs School of Business. (2018, December 18). ", false], ["Deontology | Ethics defined", true], [" [Video]. YouTube. https://www.youtube.com/watch?v=wWZi-8Wji7M", false]],
    [["New World Encyclopedia. (n.d.). ", false], ["Golden rule", true], [". https://www.newworldencyclopedia.org/entry/Reciprocity", false]],
    [["U.S. Environmental Protection Agency. (2026, June 10). ", false], ["Learn about Volkswagen violations", true], [". https://www.epa.gov/vw/learn-about-volkswagen-violations", false]],
  ];
  const runs = [];
  refs.forEach((r, i) => r.forEach(([tx, it], k) => runs.push({ text: tx, options: Object.assign({ italic: it }, k === r.length - 1 && i < refs.length - 1 ? { breakLine: true } : {}, k === 0 ? { indent: 0 } : {}) })));
  txt(s, runs, { x: 0.5, y: 1.25, w: 9.0, h: 3.7, fontSize: 14, paraSpaceAfter: 12, color: C.text1 });
  s.addNotes("These are my sources, led by the course textbook chapter on Kantian deontology by Joseph Kranak.");

  await pres.writeFile({ fileName: OUT });
  await applyTheme(OUT, THEME);
  console.log("wrote", OUT);
})();
