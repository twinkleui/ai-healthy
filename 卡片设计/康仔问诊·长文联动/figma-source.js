const page = await figma.getNodeByIdAsync("102:20");
await figma.setCurrentPageAsync(page);
const original = await figma.getNodeByIdAsync("220:1607");
const title = "康仔 · 长文随补充更新";
if (page.children.some((node) => node.name === title)) throw Error("同名交付区已存在");
const W = 440;
const H = 957;
const colors = { purple: "#8076FF", deep: "#5848CD", dark: "#292641", muted: "#625C75",
  line: "#E8E3F8", soft: "#F1EDFF", white: "#FFFFFF", dim: "#B8AFFB", grey: "#F5F4FA", urgent: "#A13D43" };
const paint = (hex, opacity = 1) => ({ type: "SOLID", color: figma.util.rgb(hex), opacity });
const r = (p, name, x, y, width, height, fill, cornerRadius = 0, stroke) => p.append($fig.rectangle({
  name, x, y, width, height, cornerRadius, fills: fill ? [paint(fill)] : [],
  ...(stroke ? { strokes: [paint(stroke)], strokeWeight: 1, strokeAlign: "INSIDE" } : {}),
}));
function t(p, name, characters, x, y, width, fontSize = 15, style = "Regular", color = colors.dark, align = "LEFT", height = Math.ceil(fontSize * 1.5)) {
  const text = $fig.text({ name, characters, x, y, width, fontSize, textAutoResize: "HEIGHT",
    lineHeight: { unit: "PIXELS", value: height }, textAlignHorizontal: align,
    fontName: { family: "Noto Sans SC", style }, fills: [paint(color)] });
  p.append(text);
  return text;
}
function instance(p, component, x, y) {
  p.append($fig.instance(component, { x, y }));
}
const flows = [];
function hit(p, name, destination, x, y, width, height, change = "navigate") {
  const layer = $fig.rectangle({ name: "点击 · " + name, x, y, width, height,
    fills: [paint(colors.white, 0.001)] });
  p.append(layer);
  flows.push({ layer, destination, change });
}
const area = $fig.section({ name: title, x: 19594, y: 27515, width: 2580, height: 4590 });
const assets = $fig.section({ name: "康仔 · 长文与双卡组件", x: 22245, y: 27515, width: 1040, height: 910 });
function component(name, x, y, width, height, children) {
  const item = $fig.component({ name, x, y, width, height, fills: [] }, children);
  assets.append(item);
  return item;
}
const header = component("顶部原稿 · 状态栏、康仔和双卡背板", 36, 63, W, 433);
const left = component("左卡外壳 · 你已提供", 36, 550, 195, 187);
const right = component("右卡外壳 · 追问与已补充", 270, 550, 195, 187);
const card = component("康仔回复 · 卡片标题", 530, 63, 410, 50);
t(card, "康仔回复", "康仔回复", 18, 14, 155, 17, "Bold");
const compose = component("本轮补充 · 原输入框", 530, 170, W, 78);
r(compose, "圆角输入框", 15, 0, 410, 65, colors.white, 32, colors.line);
t(compose, "输入范围", "补充到本轮问诊", 32, 9, 272, 12, "Medium", colors.deep);
r(compose, "发送按钮", 374, 13, 39, 39, colors.dim, 20);
t(compose, "发送图标", "✓", 374, 14, 39, 26, "Bold", colors.white, "CENTER");
const clone = (id, into, x, y, name) => $fig.clone(id, { name, x, y }).moveTo(into);
[
  ["220:1610", 16, 79, "返回箭头"], ["220:1636", 299, 20, "原状态栏右侧"],
  ["220:1637", 20, 24, "原状态栏时间"], ["220:1638", 149, 13, "灵动岛"],
  ["220:1642", 233, 72, "康仔原图"], ["220:1709", 26, 129, "康仔欢迎语"],
  ["220:1710", 26, 170, "康仔说明"], ["220:1643", 9, 226, "原双卡容器"],
].forEach(([id, x, y, name]) => clone(id, header, x, y, name));
[
  ["220:1644", 0, 0, "原浅紫渐变"], ["220:1647", 0, 53, "原白色圆角卡面"],
  ["220:1648", 55, 15, "你已提供"], ["220:1649", 151, 9, "详情箭头"], ["220:1652", 11, 9, "已提供原图标"],
].forEach(([id, x, y, name]) => clone(id, left, x, y, name));
clone("220:1644", right, 0, 0, "原浅紫渐变");
clone("220:1647", right, 0, 53, "原白色圆角卡面");
clone("220:1649", right, 151, 9, "详情箭头");
const originalRight = await figma.getNodeByIdAsync("220:1686");
const iconGroup = originalRight.findAll(x => x.type === "GROUP" && x.width > 34 && x.width < 36 && x.height > 34 && x.height < 36)
  .sort((a,b) => a.absoluteTransform[0][2] - b.absoluteTransform[0][2])[0];
if (iconGroup) clone(iconGroup.id, right, 11, 9, "右卡原图标");
else clone("220:1652", right, 11, 9, "问诊记录图标");

const q = [
  ["哪里疼？", ["上腹","肚脐周围","下腹"], 0],
  ["有多疼？", ["轻微","影响活动","难以忍受"], 0],
  ["现在还疼吗？", ["不疼了","好些了","差不多","更疼了"], 1],
  ["还有哪些不适？", ["发热","呕吐","腹泻","都没有"], 3],
];
const initial = "饭后反复腹痛，还伴有腹胀。先确认疼痛位置和现在的变化。";
const located = "你补充了上腹疼痛。饭后上腹不适和腹胀，有时与消化不良有关，还要结合后续变化。";
const relieved = "疼痛已有所缓解。若腹痛再次出现，可以记下是哪一餐后发作、疼了多久。";
const finished = "上腹疼痛较轻，已经好些了。若腹痛反复出现，建议就诊，并带上本次症状记录。";
const merged = "你补充了晚饭后还打嗝。可以把打嗝和腹痛的出现时间一起记下，便于就诊时说明。";
const worse = "你把当前情况改为「更疼了」。疼痛正在加重，建议尽快就医评估。";
const note = "晚饭后还一直打嗝。";
const states = [
  { key:"intro", name:"初步回复 · 默认缩略", q:0, summary:initial, badge:"初步回复", open:"introFull", next:"loc", details:"initialDetails" },
  { key:"introFull", name:"初步回复 · 原位展开", q:0, summary:initial, badge:"初步回复", full:true, close:"intro", next:"loc", details:"initialDetails" },
  { key:"loc", name:"补充位置 · 左卡与摘要更新", q:1, fact:"疼痛位置 · 上腹", summary:located, badge:"回复已更新", receipt:"已收到 · 疼痛位置：上腹", previous:"intro", next:"degree", open:"degree", details:"initialDetails" },
  { key:"degree", name:"补充程度 · 已更新线索", q:2, fact:"疼痛程度 · 轻微", summary:located, receipt:"已收到 · 疼痛程度：轻微", badge:"回复已更新", full:true, close:"loc", previous:"loc", next:"trend", details:"initialDetails" },
  { key:"trend", name:"回答变化 · 更新接下来做什么", q:3, fact:"当前变化 · 好些了", summary:relieved, receipt:"已收到 · 当前变化：好些了", badge:"回复已更新", full:true, close:"loc", previous:"degree", next:"pick", edit:"draftMid", details:"initialDetails" },
  { key:"pick", name:"多选确认 · 暂未写入", q:3, fact:"当前变化 · 好些了", summary:relieved, badge:"回复已更新", full:true, close:"loc", previous:"trend", picked:true, next:"done", edit:"draftMid", details:"initialDetails" },
  { key:"done", name:"四项完成 · 同一回复综合", q:4, fact:"其他不适 · 都没有", summary:finished, badge:"已综合四项回答", open:"full", edit:"draft", details:"details" },
  { key:"full", name:"完整回复 · 可继续补充", q:4, fact:"其他不适 · 都没有", summary:finished, badge:"已综合四项回答", full:true, close:"done", edit:"draft", details:"details" },
  { key:"draftMid", name:"回答途中 · 直接输入补充", q:3, fact:"当前变化 · 好些了", summary:relieved, badge:"回复已更新", full:true, close:"trend", previous:"trend", draft:true, send:"receivingMid", details:"initialDetails", next:"pick" },
  { key:"receivingMid", name:"已收到 · 正合并到本轮", q:3, fact:"文字补充 · 晚饭后打嗝", summary:relieved, badge:"合并到本轮中…", receipt:"已收到补充 · " + note, full:true, close:"trend", previous:"trend", auto:"mergedMid", next:"mergedPick", details:"initialDetails" },
  { key:"mergedMid", name:"合并完成 · 原位更新段落", q:3, fact:"文字补充 · 晚饭后打嗝", summary:merged, badge:"回复已更新", receipt:"已纳入本轮 · " + note, full:true, close:"trend", previous:"trend", note:true, next:"mergedPick", details:"details" },
  { key:"mergedPick", name:"补充入轮后 · 确认伴随症状", q:3, fact:"文字补充 · 晚饭后打嗝", summary:merged, badge:"回复已更新", full:true, close:"mergedMid", previous:"mergedMid", note:true, picked:true, next:"mergedDone", details:"details" },
  { key:"mergedDone", name:"完成四项 · 补充仍在同一回复", q:4, fact:"其他不适 · 都没有", summary:merged, badge:"已综合四项回答", full:true, close:"done", note:true, edit:"draft", details:"details" },
  { key:"draft", name:"完成后 · 输入框继续补充", q:4, fact:"其他不适 · 都没有", summary:finished, badge:"已综合四项回答", full:true, close:"full", draft:true, send:"receiving", details:"details" },
  { key:"receiving", name:"完成后 · 合并文字补充", q:4, fact:"文字补充 · 晚饭后打嗝", summary:finished, badge:"合并到本轮中…", receipt:"已收到补充 · " + note, full:true, close:"done", auto:"mergedDone", details:"details" },
  { key:"details", name:"详情 · 核对四项回答", q:4, fact:"其他不适 · 都没有", summary:finished, badge:"已综合四项回答", full:true, close:"full", panel:"full", change:"editTrend" },
  { key:"editTrend", name:"详情 · 修改当前变化", q:2, fact:"当前变化 · 好些了", summary:finished, badge:"已综合四项回答", full:true, close:"full", previous:"details", next:"worse", changing:true, details:"details" },
  { key:"worse", name:"更正后 · 就医建议移到摘要", q:4, fact:"当前变化 · 更疼了", summary:worse, badge:"回复已更新", receipt:"已修改 · 当前变化：更疼了", full:true, close:"done", urgent:true, details:"details" },
  { key:"initialDetails", name:"追问途中 · 查看原始描述", q:1, fact:"疼痛位置 · 上腹", summary:located, badge:"回复已更新", full:true, close:"loc", panel:"loc" },
];
const frames = {};
const line = (p, name, x, y, w) => r(p, name, x, y, w, 1, colors.line);
function cardRow(p, text, i, accent) {
  const y = 302 + i * 24;
  r(p, "序号背景", 34, y + 3, 15, 15, colors.dim, 8);
  t(p, "序号", String(i+1), 34, y + 2, 15, 10, "Bold", colors.white, "CENTER", 16);
  if (accent) r(p, "最新记录 · 短时高亮", 52, y + 1, 146, 21, colors.soft, 5);
  t(p, accent ? "最新记录" : "原始观察", text, 56, y, 139, 13, accent ? "Medium" : "Regular", accent ? colors.deep : colors.dark, "LEFT", 21);
}
function question(p, state) {
  const index = state.q;
  const complete = index === 4;
  t(p, "右卡标题", complete ? "已补充" : "可以补充", 282, 252, 92, 17, "Black", colors.white);
  if (state.details) hit(p, "查看补充详情", state.details, 378, 239, 44, 44);
  if (complete) {
    t(p, "完成态", "关键信息已记录", 246, 303, 161, 15, "Medium");
    t(p, "查看四项回答", "查看四项回答 ↗", 246, 337, 159, 13, "Medium", colors.deep);
    if (state.details) hit(p, "查看四项回答", state.details, 242, 328, 160, 41);
    t(p, "打字补充", "打字补充", 246, 389, 90, 13, "Medium", colors.deep);
    if (state.edit) hit(p, "打字补充", state.edit, 239, 375, 100, 42);
    return;
  }
  const [prompt, options, sampleIndex] = q[index];
  t(p, "当前追问", prompt, 245, 302, 165, 15, "Medium");
  const cols = options.length === 4 ? 2 : 3;
  const optionWidth = cols === 2 ? 76 : 51;
  options.forEach((label, i) => {
    const x = 245 + (i % cols) * (optionWidth + 6), y = 330 + Math.floor(i / cols) * 30;
    const isSample = i === (state.changing ? 3 : sampleIndex);
    const picked = state.picked && isSample;
    const active = isSample && state.next;
    r(p, "选项 · " + label, x, y, optionWidth, 26, picked ? "#E5DEFF" : colors.grey, 9, active ? colors.dim : "#DDD8E8");
    t(p, "选项文字", label, x, y + 4, optionWidth, 12, picked || active ? "Medium" : "Regular", active ? colors.deep : colors.muted, "CENTER");
    if (active && !state.picked) hit(p, label, state.next, x, y, optionWidth, 29);
  });
  for (let i=0; i<4; i++) r(p, "追问进度", 314 + i * 10, 405, 5, 5, i === index ? colors.purple : colors.dim, 3);
  if (state.previous) {
    t(p, "上一题", "‹", 242, 391, 32, 19, "Bold", colors.deep, "CENTER");
    hit(p, "上一题", state.previous, 235, 387, 43, 34);
  }
  if (index === 3) {
    t(p, "完成", "完成", 371, 397, 43, 12, "Medium", state.picked ? colors.deep : colors.muted, "CENTER");
    if (state.picked) hit(p, "完成四项回答", state.next, 368, 389, 48, 34);
  }
}
function reply(p, state) {
  const y = 450;
  const full = state.full;
  const receiptH = 41;
  const summaryY = y + 52 + receiptH;
  const expandedY = summaryY + 71;
  const segments = [];
  if (state.note) segments.push(["补充说明", "你补充了晚饭后打嗝，已和这次腹痛一起记录。", true]);
  segments.push(["目前的线索", state.q === 0 ? "目前已知是饭后腹痛并伴腹胀。可以补充疼痛位置、程度和当前变化。" :
    "已记录上腹疼痛。饭后上腹不适和腹胀有时与消化不良有关，还需要结合其他症状。", state.q === 2 && !state.urgent]);
  segments.push(["接下来可以留意", state.urgent ? "疼痛加重时，建议尽快就医评估。就医时可说明上腹疼痛的位置、持续时长和加重时间。" :
    "记录是哪一餐后发作、疼痛持续多久、现在有没有好转，就诊时可以带上这份记录。", state.q === 3 && !state.note]);
  segments.push(["什么时候需要就医", "腹痛反复发作，建议安排就诊。突发剧烈腹痛、呕血或黑色柏油样便，请立即就医。", state.urgent]);
  const toggleY = full ? expandedY + segments.length * 90 + 3 : y + 161;
  r(p, "长文白底 · 同一张卡", 15, y, 410, toggleY - y + 50, colors.white, 28, colors.line);
  instance(p, card, 15, y);
  t(p, "回复状态", state.badge, 236, y + 17, 170, 12, "Medium", colors.deep, "RIGHT");
  if (state.receipt) {
    r(p, "收到补充 · 回执", 33, y + 51, 374, 31, colors.soft, 10);
    t(p, "回执内容", state.receipt, 44, y + 57, 350, 13, "Medium", colors.deep);
  }
  t(p, "摘要 · 先回答用户", state.summary, 33, state.receipt || full ? summaryY : y + 58, 374, 16,
    state.urgent ? "Bold" : "Regular", state.urgent ? colors.urgent : colors.dark, "LEFT", 25);
  if (full) segments.forEach(([label, message, updated], i) => {
    const sy = expandedY + i * 90;
    line(p, "正文分隔线", 33, sy, 374);
    t(p, label, label, 33, sy + 10, 220, 15, "Bold", state.urgent && i === segments.length - 1 ? colors.urgent : colors.dark);
    if (updated) t(p, "段落更新提示", "已更新", 310, sy + 13, 95, 11, "Medium", colors.deep, "RIGHT");
    t(p, "正文 · " + label, message, 33, sy + 35, 374, 14, "Regular", colors.dark, "LEFT", 21);
  });
  t(p, "展开或收起全文", full ? "收起完整回复 ⌃" : "展开完整回复 ⌄", 33, toggleY + 8, 218, 14, "Bold", colors.deep);
  if (full && state.close) hit(p, "收起完整回复", state.close, 27, toggleY, 165, 42);
  if (!full && state.open) hit(p, "展开完整回复", state.open, 27, toggleY, 165, 42);
  if (full && state.close) {
    t(p, "卡片顶部收起", "⌃", 381, y + 47, 24, 15, "Medium", colors.deep, "CENTER");
    hit(p, "收起详细内容", state.close, 368, y + 36, 46, 45);
  }
}
function panel(frame, state) {
  r(frame, "详情遮罩", 0, 0, W, H, "#BDB7D8");
  r(frame, "本轮详情浮层", 14, 505, 412, 438, colors.white, 28, colors.line);
  t(frame, "详情标题", state.change ? "本轮补充详情" : "你已提供的信息", 34, 527, 310, 19, "Bold");
  t(frame, "关闭", "×", 370, 525, 38, 22, "Medium", colors.deep, "CENTER");
  hit(frame, "关闭详情", state.panel, 364, 519, 50, 44);
  t(frame, "原始描述", "午饭后开始腹痛约半小时，晚饭后一小时再次腹痛，还伴有腹胀。", 34, 567, 357, 14);
  const values = state.change ? ["上腹","轻微","好些了","都没有"] : ["上腹","待补充","待补充","待补充"];
  q.forEach(([name], i) => {
    const y = 626 + i*46;
    line(frame, "记录分隔", 34, y, 367);
    t(frame, name, name, 34, y + 10, 188, 14);
    t(frame, "已记录", values[i], 223, y + 10, 97, 14, "Medium");
    if (state.change && i === 2) {
      t(frame, "修改当前变化", "修改", 349, y + 10, 47, 14, "Medium", colors.deep);
      hit(frame, "修改当前变化", state.change, 340, y + 1, 63, 42);
    }
  });
}
for (const [index, state] of states.entries()) {
  const x = 43 + index % 5 * 503;
  const y = 118 + Math.floor(index / 5) * 1090;
  t(area, "画板说明", String(index+1).padStart(2, "0") + " · " + state.name, x, y - 42, W, 16, "Bold");
  const frame = $fig.frame({ name: state.name, x, y, width: W, height: H, fills: original.fills, clipsContent: true });
  frames[state.key] = frame;
  area.append(frame);
  const scroll = $fig.frame({name:"正文 · 可纵向滚动", x:0, y:0, width:W, height:866, fills:[], clipsContent:true, overflowDirection:"VERTICAL"});
  frame.append(scroll);
  instance(scroll, header, 0, 0);
  instance(scroll, left, 15, 236);
  instance(scroll, right, 230, 236);
  if (state.details) hit(scroll, "查看你已提供", state.details, 161, 238, 44, 44);
  const base = ["餐后腹痛、腹胀", "午饭后疼了半小时", "晚饭后一小时再发"];
  (state.fact ? [state.fact, ...base] : base).forEach((value, i) => cardRow(scroll, value, i, Boolean(state.fact && i === 0)));
  question(scroll, state);
  reply(scroll, state);
  instance(frame, compose, 0, 878);
  t(frame, "输入框文字", state.draft ? note : "想到更多情况，可以直接补充", 32, 910, 326, 15,
    state.draft ? "Medium" : "Regular", state.draft ? colors.dark : colors.muted);
  if (state.edit) hit(frame, "补充到本轮", state.edit, 17, 874, 346, 68);
  if (state.send) {
    r(frame, "可发送状态", 374, 891, 39, 39, colors.purple, 20);
    t(frame, "发送", "✓", 374, 892, 39, 26, "Bold", colors.white, "CENTER");
    hit(frame, "发送补充", state.send, 371, 887, 47, 48);
  }
  if (state.panel) panel(frame, state);
  if (state.auto) flows.push({ layer:frame, destination:state.auto, change:"auto" });
}
t(area, "入口说明", "从「初步回复」开始，按紫色选项演示。第 4 题期间可直接点底部输入框，尝试补充信息后继续作答。", 43, 24, 1440, 17, "Regular", colors.muted);
await $fig.done();
const transition = { type:"DISSOLVE", easing:{type:"EASE_OUT"}, duration:0.15 };
await Promise.all(flows.map(({ layer, destination, change }) => layer.node.setReactionsAsync([{
  trigger: change === "auto" ? { type:"AFTER_TIMEOUT", timeout:1.05 } : { type:"ON_CLICK" },
  actions:[{ type:"NODE", destinationId:frames[destination].node.id, navigation:"NAVIGATE", transition, resetScrollPosition:false }],
}])));
const root = area.node;
const ancestors = root.findAll(() => true);
const types = {};
for (const n of ancestors) types[n.type] = (types[n.type] || 0) + 1;
return { section:root.id, assets:assets.node.id, frames:Object.fromEntries(Object.entries(frames).map(([key,node])=>[key,node.node.id])),
  total:ancestors.length, types, interactions:flows.length,
  fonts:[...new Set(ancestors.filter(n=>n.type==="TEXT").map(n=>n.fontName.family))] };
