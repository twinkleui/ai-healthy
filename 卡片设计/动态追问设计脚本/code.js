const TITLE = "问诊双卡 · 老师反馈补充｜动态追问";
const KEY = "kangzai-dynamic-followup-20261207";
const W = 440;
const H = 957;
const palette = {
  ink: "#292641", muted: "#625C75", purple: "#5949CD", accent: "#8076FF",
  soft: "#F0EDFF", line: "#E5DFF6", white: "#FFFFFF", hidden: "#FFFFFF01",
};
const FIRST_NOTE = "晚饭后还一直打嗝。";
const SECOND_NOTE = "晚饭后也有点胀，走动后稍微好一些。";
const oldFacts = ["其他不适 · 都没有", "当前变化 · 好些了", "疼痛程度 · 轻微", "疼痛位置 · 上腹"];

const sequence = [
  { id: "idle", name: "01 · 四项回答后｜暂无追问", note: "点击输入框，补充晚饭后的新情况" },
  { id: "draft", name: "02 · 文字待发送｜暂无追问", note: "点击对勾发送，左卡才记入这条补充", draft: FIRST_NOTE },
  { id: "onset", name: "03 · 发送后｜何时开始打嗝", note: "点选其一，左卡和同一条回复同步更新", sent: 1,
    q: "饭后多久开始打嗝？", next: "ongoing", field: "onset",
    choices: ["刚吃完", "约半小时", "1 小时以上", "记不清"], values: ["刚吃完", "饭后约半小时", "饭后 1 小时以上", "记不清"] },
  { id: "ongoing", name: "04 · 进一步追问｜现在还打嗝吗", note: "根据上一问推进，也可以选择说不清", sent: 2,
    q: "现在还在打嗝吗？", next: "quiet", field: "ongoing",
    choices: ["还在打嗝", "已经停了", "时有时无", "说不清"] },
  { id: "quiet", name: "05 · 回到暂无追问｜可继续补充", note: "当前无待澄清问题，点击输入框继续补充", sent: 3 },
  { id: "draft2", name: "06 · 新情况待发送｜暂无追问", note: "再次发送，让右卡按新线索重新追问", sent: 3, draft: SECOND_NOTE },
  { id: "meal", name: "07 · 再次出现追问｜晚饭情况", note: "新增腹胀后，可补充晚饭口味", sent: 4,
    q: "晚饭偏油还是偏清淡？", next: "walk", field: "meal",
    choices: ["偏油腻", "偏清淡", "和平时一样", "记不清"] },
  { id: "walk", name: "08 · 进一步追问｜走动时间", note: "追问走动多久后觉得舒服一些", sent: 5,
    q: "走动多久后好一些？", next: "end", field: "walk",
    choices: ["不到 5 分钟", "约 5–15 分钟", "超过 15 分钟", "记不清"] },
  { id: "end", name: "09 · 追问收拢｜保留本轮记录", note: "右卡回到暂无追问，点左卡箭头查看完整记录", sent: 6 },
];

const fields = {
  onset: ["打嗝开始", "打嗝开始 · 约半小时"],
  ongoing: ["目前打嗝", "目前打嗝 · 还在打嗝"],
  meal: ["晚饭情况", "晚饭情况 · 偏油腻"],
  walk: ["走动缓解", "走动缓解 · 约 5–15 分钟"],
};
const faces = {
  regular: { family: "Noto Sans SC", style: "Regular" },
  medium: { family: "Noto Sans SC", style: "Medium" },
  bold: { family: "Noto Sans SC", style: "Bold" },
};
const fills = (color) => [figma.util.solidPaint(color)];
const layers = new Map();
const links = [];
const validations = [];
let area;
let variables;
let owner;
let flowBefore;
let canvasNote;

function attach(parent, node, name, x, y) {
  parent.appendChild(node);
  node.name = name;
  node.x = x;
  node.y = y;
  return node;
}
function rect(parent, name, x, y, width, height, color, radius = 0, stroke) {
  const node = attach(parent, figma.createRectangle(), name, x, y);
  node.resize(width, height);
  node.cornerRadius = radius;
  node.fills = fills(color);
  if (stroke) {
    node.strokes = fills(stroke);
    node.strokeWeight = 1;
    node.strokeAlign = "INSIDE";
  }
  return node;
}
function txt(parent, name, value, x, y, width, size, weight = "regular", color = palette.ink, align = "LEFT") {
  const node = attach(parent, figma.createText(), name, x, y);
  node.fontName = faces[weight];
  node.fontSize = size;
  node.lineHeight = { unit: "PIXELS", value: Math.ceil(size * 1.42) };
  node.fills = fills(color);
  node.characters = value;
  node.textAlignHorizontal = align;
  node.textAutoResize = "HEIGHT";
  node.resize(width, node.height);
  return node;
}
function bind(node, variable) {
  node.setBoundVariable("characters", variable);
  return node;
}
function frame(parent, name, x, y, w, h, paint) {
  const node = attach(parent, figma.createFrame(), name, x, y);
  node.resize(w, h);
  node.fills = paint;
  return node;
}
function instance(parent, source, name, x, y) {
  const item = source.clone();
  return attach(parent, item, name, x, y);
}
function target(layer, destination, actions = [], navigation = "NAVIGATE") {
  links.push({ layer, destination, actions, navigation });
}
function hit(parent, name, x, y, w, h) {
  return rect(parent, "点击 · " + name, x, y, w, h, palette.hidden);
}
function set(variable, value) {
  return { type: "SET_VARIABLE", variableId: variable.id, variableValue: { type: "STRING", resolvedType: "STRING", value } };
}
function overlap(a, b) {
  return a.x < b.x + b.width && a.x + a.width > b.x && a.y < b.y + b.height && a.y + a.height > b.y;
}
function availableInside(root, w, h) {
  for (let y = 80; y + h + 40 < root.height; y += 80) {
    for (let x = 64; x + w + 40 < root.width; x += 80) {
      const bounds = { x: x - 24, y: y - 24, width: w + 48, height: h + 48 };
      if (root.children.every((child) => !overlap(bounds, child))) return { x, y };
    }
  }
  return null;
}
async function build() {
  owner = await figma.getNodeByIdAsync("220:794");
  const base = await figma.getNodeByIdAsync("262:4599");
  const pane = await figma.getNodeByIdAsync("262:4600");
  const sourceAdvice = await figma.getNodeByIdAsync("262:4649");
  if (owner?.type !== "SECTION" || owner.name !== "问诊双卡 · 同一对话完整交付" || owner.parent?.type !== "PAGE" ||
      base?.type !== "FRAME" || base.parent?.id !== "262:4067" || pane?.type !== "FRAME" || pane.parent?.id !== base.id || sourceAdvice?.type !== "TEXT" || sourceAdvice.parent?.id !== pane.id) {
    throw Error("找不到原交付或双卡组件参考画板");
  }
  const page = owner.parent;
  await figma.setCurrentPageAsync(page);
  const sources = await Promise.all(["262:5736", "262:5753", "262:5772", "262:5790", "262:5792"].map((id) => figma.getNodeByIdAsync(id)));
  if (sources.some((n, i) => n?.type !== "INSTANCE" || n.parent?.id !== (i === 4 ? base.id : pane.id))) throw Error("原双卡组件位置发生变化");
  const [headerSource, leftSource, rightSource, replySource, composerSource] = sources;
  const duplicate = [...owner.children, ...page.children].find((n) => n.type === "SECTION" && n.getPluginData(KEY) === "ready");
  if (duplicate) {
    figma.viewport.scrollAndZoomIntoView([duplicate]);
    figma.closePlugin("动态追问已在原稿中");
    return;
  }

  await Promise.all(Object.values(faces).map((font) => figma.loadFontAsync(font)));
  const areaW = 2600;
  const areaH = 2330;
  const position = availableInside(owner, areaW, areaH);
  const right = Math.max(owner.x + owner.width, ...page.children
    .filter((node) => node.y < owner.y + areaH + 140 && node.y + node.height > owner.y - 140)
    .map((node) => node.x + node.width));
  area = attach(position ? owner : page, figma.createSection(), TITLE, position?.x ?? right + 200, position?.y ?? owner.y);
  area.resizeWithoutConstraints(areaW, areaH);
  area.fills = fills("#F3F0FC");
  area.setPluginData(KEY, "building");
  txt(area, "交付标题", "同一对话里的动态追问", 54, 33, 1800, 36, "bold", palette.ink);
  txt(area, "演示路径", "先补充打嗝 → 快捷回答 → 暂无追问 → 再补充腹胀与走动情况 → 新追问", 55, 91, 2100, 18, "regular", palette.muted);

  variables = figma.variables.createVariableCollection("康仔问诊｜动态追问演示");
  const stateVariables = {};
  for (const [field, [label]] of Object.entries(fields)) {
    const variable = figma.variables.createVariable(label, variables, "STRING");
    variable.scopes = ["TEXT_CONTENT"];
    variable.setValueForMode(variables.defaultModeId, "");
    stateVariables[field] = variable;
  }
  const addedNote = figma.variables.createVariable("已提交的文字补充", variables, "STRING");
  addedNote.scopes = ["TEXT_CONTENT"];
  addedNote.setValueForMode(variables.defaultModeId, "");
  const secondNote = figma.variables.createVariable("再次提交的文字补充", variables, "STRING");
  secondNote.scopes = ["TEXT_CONTENT"];
  secondNote.setValueForMode(variables.defaultModeId, "");
  const observation = figma.variables.createVariable("下一步观察", variables, "STRING");
  observation.scopes = ["TEXT_CONTENT"];
  const afterOngoing = {
    "还在打嗝": "可以补记打嗝持续了多久，以及是否影响吃饭或说话。",
    "已经停了": "可以补记大约什么时候停下，以及下一餐后有没有再出现。",
    "时有时无": "可以留意每次打嗝持续多久，两次发作之间隔了多久。",
    "说不清": "下次打嗝时，可以顺手记下出现时间和当时在做什么。",
  };
  observation.setValueForMode(variables.defaultModeId, afterOngoing["还在打嗝"]);
  const observationText = {
    idle: "有新的不适或变化时，可以接着补充到这次对话。",
    draft: "有新的不适或变化时，可以接着补充到这次对话。",
    onset: "可以回想打嗝是刚吃完就开始，还是隔了一段时间才开始。",
    ongoing: "可以确认打嗝现在是持续、时有时无，还是已经停止。",
    meal: "可以回想这顿饭和平时的区别，并留意腹胀从什么时候开始。",
    walk: "回想开始走动后多久感觉好一些，记不清也可以选「记不清」。",
    end: "下次可以一起记录饭后打嗝、腹胀和走动前后的变化。",
  };
  const firstFact = "晚饭后一直打嗝";
  const secondFact = "晚饭后腹胀，走动后缓解";
  const status = {
    idle: "你已回答四项问题。还有新情况，可以继续在下方补充。",
    draft: "你已回答四项问题。还有新情况，可以继续在下方补充。",
    onset: "已记下晚饭后一直打嗝。先确认打嗝是在饭后多久开始的。",
    ongoing: "已记录打嗝开始的时间。再确认现在的情况。",
    quiet: "打嗝的时间和当前情况已记入本轮记录。还有新变化，可以继续补充。",
    draft2: "打嗝的时间和当前情况已记入本轮记录。还有新变化，可以继续补充。",
    meal: "已记下饭后腹胀、走动后稍有缓解。再确认晚饭情况。",
    walk: "已记录晚饭情况。再确认走动多久后好一些。",
    end: "已把两次补充和快捷回答汇总到本轮记录里。",
  };

  const option = attach(area, figma.createComponent(), "快捷回答 · 双卡", 2130, 1335);
  option.resize(78, 36);
  option.cornerRadius = 10;
  option.fills = fills(palette.soft);
  option.strokes = fills(palette.line);
  option.strokeAlign = "INSIDE";
  const optionLabel = txt(option, "选项", "记不清", 2, 9, 74, 12, "medium", palette.purple, "CENTER");
  const optionLabelProperty = option.addComponentProperty("选项", "TEXT", "记不清");
  optionLabel.componentPropertyReferences = { characters: optionLabelProperty };

  const detail = frame(area, "浮层 · 本轮记录", 2054, 1485, 390, 520, fills(palette.white));
  detail.cornerRadius = 24;
  detail.clipsContent = true;
  layers.set("detail", detail);
  txt(detail, "浮层标题", "本轮记录", 24, 18, 250, 22, "bold");
  const close = txt(detail, "关闭详情", "关闭", 300, 23, 65, 14, "medium", palette.purple, "RIGHT");
  target(hit(detail, close.name, 290, 10, 85, 44), null, [{ type: "CLOSE" }]);
  txt(detail, "原有回答", "原有四项回答", 24, 77, 300, 15, "bold");
  oldFacts.forEach((fact, i) => txt(detail, "回答", fact, 25, 110 + i * 28, 335, 14, "regular", palette.muted));
  rect(detail, "分隔线", 24, 222, 342, 1, palette.line);
  txt(detail, "同一对话的补充", "本轮补充与追问", 24, 240, 300, 15, "bold");
  bind(txt(detail, "用户文字 · 第一次", FIRST_NOTE, 25, 277, 341, 14, "medium"), addedNote);
  bind(txt(detail, "打嗝开始", fields.onset[1], 25, 306, 341, 14), stateVariables.onset);
  bind(txt(detail, "目前打嗝", fields.ongoing[1], 25, 334, 341, 14), stateVariables.ongoing);
  bind(txt(detail, "用户文字 · 第二次", SECOND_NOTE, 25, 374, 341, 14, "medium"), secondNote);
  bind(txt(detail, "晚饭情况", fields.meal[1], 25, 426, 341, 14), stateVariables.meal);
  bind(txt(detail, "走动缓解", fields.walk[1], 25, 454, 341, 14), stateVariables.walk);

  const firstFields = ["onset", "ongoing", "meal", "walk"];
  for (const [index, scene] of sequence.entries()) {
    const sent = scene.sent || 0;
    const x = 54 + (index % 5) * 509;
    const y = 194 + Math.floor(index / 5) * 1070;
    txt(area, scene.name, scene.name, x, y - 37, W, 17, "bold");
    const phone = frame(area, scene.name, x, y, W, H, base.fills);
    phone.clipsContent = true;
    layers.set(scene.id, phone);
    const body = frame(phone, "同一对话 · 正文", 0, 0, W, 872, []);
    instance(body, headerSource, headerSource.name, 0, 0);
    instance(body, leftSource, leftSource.name, 15, 236);
    const rightCard = instance(body, rightSource, "右卡外壳 · 动态追问", 230, 236);
    const rightArrow = rightCard.children.find((n) => n.name === "详情箭头");
    if (rightArrow) rightArrow.visible = false;
    txt(body, "右卡标题", "进一步追问", 275, 250, 115, 17, "bold", palette.white);
    if (scene.q) {
      rect(body, "有待澄清的问题", 382, 246, 28, 28, palette.purple, 14);
      txt(body, "问号", "?", 382, 249, 28, 16, "bold", palette.white, "CENTER");
      const question = txt(body, "当前追问", scene.q, 242, 301, 171, 14, "bold");
      validations.push([scene.id, question, 25]);
      scene.choices.forEach((label, i) => {
        const chip = option.createInstance();
        attach(body, chip, "快捷选择 · " + label, 244 + (i % 2) * 82, 332 + Math.floor(i / 2) * 40);
        chip.setProperties({ [optionLabelProperty]: label });
        const selection = (scene.values || scene.choices)[i];
        const actions = [set(stateVariables[scene.field], fields[scene.field][0] + " · " + selection)];
        if (scene.field === "ongoing") actions.push(set(observation, afterOngoing[selection]));
        target(chip, scene.next, actions);
      });
    } else {
      txt(body, "无待答问题", "暂无追问", 247, 309, 160, 19, "bold");
      txt(body, "无追问状态说明", "有新情况，可以继续补充。", 247, 347, 162, 12, "regular", palette.muted);
    }
    const confirmed = firstFields.slice(0, Math.min(sent, 3) - 1);
    const rightContext = sent >= 4 ? [secondFact, ...(sent >= 5 ? ["meal"] : []), ...(sent >= 6 ? ["walk"] : []), firstFact] : sent > 0 ? [firstFact, ...confirmed] : [];
    const rows = rightContext.concat(oldFacts).slice(0, 4);
    rows.forEach((line, i) => {
      const yy = 300 + i * 27;
      rect(body, "序号底", 31, yy + 3, 16, 16, i === 0 && sent ? palette.accent : "#B8AFFB", 8);
      txt(body, "序号", String(i + 1), 31, yy + 4, 16, 10, "bold", palette.white, "CENTER");
      if (i === 0 && sent) rect(body, "这次补充", 51, yy, 148, 23, palette.soft, 6);
      const hasBinding = stateVariables[line];
      const row = txt(body, "已提供 · " + (hasBinding ? fields[line][0] : line), hasBinding ? fields[line][1] : line,
        54, yy + 2, 145, 12, i === 0 && sent ? "medium" : "regular", i === 0 && sent ? palette.purple : palette.ink);
      if (hasBinding) bind(row, hasBinding);
      validations.push([scene.id + " · " + line, row, 23]);
    });
    target(hit(body, "查看本轮记录", 164, 238, 43, 43), "detail", [], "OVERLAY");

    if (sent > 0) {
      const message = sent < 4 ? FIRST_NOTE : SECOND_NOTE;
      rect(body, "用户补充 · 对话气泡", 95, 439, 330, 42, palette.soft, 15);
      txt(body, "用户已发送的补充", message, 107, 449, 306, 14, "medium");
    }
    const replyY = sent ? 493 : 445;
    rect(body, "康仔回复 · 同一张回复卡", 15, replyY, 410, 350, palette.white, 24, palette.line);
    instance(body, replySource, replySource.name, 15, replyY);
    txt(body, "摘要 · 先回答用户", status[scene.id], 32, replyY + 48, 374, 15);
    const answered = firstFields.slice(0, sent === 6 ? 4 : sent === 5 ? 3 : sent >= 3 ? 2 : sent === 2 ? 1 : 0);
    const sectionTitle = (label, y) => {
      rect(body, "正文分隔线", 32, y, 376, 1, palette.line);
      txt(body, label, label, 33, y + 8, 240, 14, "bold");
    };
    const cluesY = replyY + 99;
    sectionTitle("目前的线索", cluesY);
    if (answered.length) {
      answered.forEach((field, i) => bind(
        txt(body, "正文 · 目前的线索 · " + fields[field][0], fields[field][1], 33 + (i % 2) * 185,
          cluesY + 32 + Math.floor(i / 2) * 24, 176, 13, "medium", palette.purple),
        stateVariables[field],
      ));
    } else {
      txt(body, "正文 · 目前的线索", sent ? "晚饭后一直打嗝，开始时间待确认。" : "已记录饭后上腹不适和这四项回答。",
        33, cluesY + 32, 370, 14);
    }
    const nextY = replyY + 179;
    sectionTitle("接下来可以留意", nextY);
    const nextParagraph = txt(body, "正文 · 接下来可以留意", observationText[scene.id] || afterOngoing["还在打嗝"],
      33, nextY + 32, 370, 14);
    if (scene.id === "quiet" || scene.id === "draft2") bind(nextParagraph, observation);
    const careY = replyY + 260;
    sectionTitle("什么时候需要就医", careY);
    const care = instance(body, sourceAdvice, "正文 · 什么时候需要就医", 33, careY + 32);
    care.resize(374, care.height);

    const composer = instance(phone, composerSource, "原输入框 · 同一对话补充", 0, 878);
    const address = composer.children.find((n) => n.name === "输入范围" && n.type === "TEXT");
    if (address) address.visible = false;
    const content = scene.draft || "补充到本轮问诊";
    const composerLabel = txt(phone, "输入内容", content, 32, scene.draft ? 901 : 898, 326, scene.draft === SECOND_NOTE ? 13 : 15, scene.draft ? "medium" : "regular", scene.draft ? palette.ink : palette.muted);
    validations.push([scene.id + " · 输入内容", composerLabel, 23]);
    if (scene.draft) {
      rect(phone, "发送按钮 · 可用", 374, 891, 39, 39, palette.accent, 20);
      txt(phone, "发送", "✓", 374, 895, 39, 21, "bold", palette.white, "CENTER");
      const firstPass = scene.id === "draft";
      target(hit(phone, "发送补充", 369, 884, 48, 53), firstPass ? "onset" : "meal",
        [set(firstPass ? addedNote : secondNote, scene.draft)]);
    } else if (scene.id === "idle" || scene.id === "quiet") {
      target(hit(phone, "补充到本轮问诊", 19, 880, 398, 58), scene.id === "idle" ? "draft" : "draft2");
    } else if (scene.id === "end") {
      txt(body, "查看完整记录", "查看本轮记录 ↗", 33, 847, 185, 14, "medium", palette.purple);
      target(hit(body, "查看本轮记录", 28, 837, 195, 34), "detail", [], "OVERLAY");
    }
    txt(area, "操作说明 · " + scene.id, scene.note, x, y + H + 16, W, 14, "regular", palette.muted);
  }
  const starting = layers.get("idle");
  const firstQuestion = layers.get("onset");
  if (!position) {
    const room = owner.height;
    canvasNote = frame(owner, "老师反馈补充 · 动态追问原型入口", 64, room + 24, 650, 58, fills(palette.soft));
    canvasNote.cornerRadius = 14;
    const noteText = txt(canvasNote, "动态追问链接", "老师反馈补充 · 动态追问  ↗", 18, 15, 600, 19, "bold", palette.purple);
    noteText.hyperlink = { type: "NODE", value: area.id };
    target(canvasNote, "idle");
  }
  const trigger = { type: "ON_CLICK" };
  const enabled = [];
  for (const { layer, destination, actions, navigation } of links) {
    const d = destination ? layers.get(destination) : null;
    if (destination && !d) throw Error("找不到原型目标 " + destination);
    const navigationAction = d
      ? { type: "NODE", destinationId: d.id, navigation, transition: null, resetScrollPosition: false }
      : actions[0];
    const reactions = [{ trigger, actions: [navigationAction] }];
    if (d && actions[0]) reactions.unshift({ trigger: { type: "MOUSE_DOWN", delay: 0 }, actions: [actions[0]] });
    if (d && actions[1]) reactions.unshift({ trigger: { type: "MOUSE_UP", delay: 0 }, actions: [actions[1]] });
    await layer.setReactionsAsync(reactions);
    const saved = layer.reactions;
    if (saved.length !== reactions.length || (d && saved.find((item) => item.trigger?.type === "ON_CLICK")?.actions?.[0]?.destinationId !== d.id)) {
      throw Error("未能验证原型事件 " + layer.name);
    }
    enabled.push(layer.id);
  }

  const textIssues = validations.filter(([, node, limit]) => node.height > limit || node.fontName.family !== faces.regular.family);
  if (textIssues.length) throw Error("需要调节文本行高：" + textIssues.map(([name, node]) => name + " " + node.height).join("，"));
  flowBefore = page.flowStartingPoints;
  page.flowStartingPoints = [...flowBefore, { nodeId: starting.id, name: "康仔问诊 · 动态追问" }];
  area.setPluginData(KEY, "ready");
  figma.currentPage.selection = [firstQuestion];
  figma.viewport.scrollAndZoomIntoView([firstQuestion]);
  const reply = "已完成｜9 张可编辑画板 · " + enabled.length + " 条交互｜区域 " + area.id + "｜演示 " + starting.id + "｜发出后 " + firstQuestion.id;
  console.log(reply);
  figma.closePlugin(reply);
}
build().catch((error) => {
  if (flowBefore && owner?.parent?.type === "PAGE") owner.parent.flowStartingPoints = flowBefore;
  if (canvasNote && !canvasNote.removed) canvasNote.remove();
  if (area && !area.removed) area.remove();
  if (variables) variables.remove();
  console.error(error);
  figma.closePlugin("动态追问未写入：" + error.message);
});
