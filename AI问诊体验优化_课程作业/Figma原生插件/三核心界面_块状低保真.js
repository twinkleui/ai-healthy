// Authored native Figma plugin. No network, no raster UI, adds an independent revision page.
async function run(){
await figma.loadFontAsync({family:'PingFang SC',style:'Regular'});
await figma.loadFontAsync({family:'PingFang SC',style:'Medium'});
if(!figma.root.children.some(p=>p.name==='01｜低保真原型'))throw Error('请在 AI问诊体验优化｜课程作业 中运行。');
const pageName='05｜三核心界面·块状低保真';
if(figma.root.children.some(p=>p.name===pageName))throw Error('本页已存在，为避免覆盖，已停止。');
const p=figma.createPage();p.name=pageName;await figma.setCurrentPageAsync(p);
const rgb=h=>({r:parseInt(h.slice(1,3),16)/255,g:parseInt(h.slice(3,5),16)/255,b:parseInt(h.slice(5,7),16)/255});
const col=figma.variables.createVariableCollection('块状低保真｜灰度参数');
const mode=col.modes[0].modeId,vars={};
for(const[k,h]of Object.entries({paper:'#FFFFFF',canvas:'#F4F4F4',block:'#DEDEDE',bar:'#BDBDBD',ink:'#292929',muted:'#5C5C5C',line:'#A8A8A8'})){let v=figma.variables.createVariable(k,col,'COLOR');v.setValueForMode(mode,rgb(h));vars[k]=v;}
function paint(k){return figma.variables.setBoundVariableForPaint({type:'SOLID',color:rgb('#000000')},'color',vars[k]);}
function rect(parent,name,x,y,w,h,color='block'){let r=figma.createRectangle();r.name=name;r.resize(w,h);r.x=x;r.y=y;r.fills=[paint(color)];parent.appendChild(r);return r;}
function text(parent,s,x,y,w,size=16,bold=false,color='ink'){let n=figma.createText();n.name=s.split('\n')[0];n.fontName={family:'PingFang SC',style:bold?'Medium':'Regular'};n.fontSize=size;n.lineHeight={unit:'PERCENT',value:150};n.characters=s;n.fills=[paint(color)];n.resize(w,1);n.textAutoResize='HEIGHT';parent.appendChild(n);n.x=x;n.y=y;return n;}
function frame(parent,name,x,y,w,h,color='paper'){let f=figma.createFrame();f.name=name;f.resize(w,h);f.fills=[paint(color)];f.clipsContent=true;parent.appendChild(f);f.x=x;f.y=y;return f;}
const board=figma.createSection();board.name='三核心界面｜块状布局与功能标注';p.appendChild(board);board.resizeWithoutConstraints(2640,1320);board.fills=[paint('canvas')];
text(board,'AI问诊体验优化',48,36,1800,36,true);
text(board,'讯飞晓医 · 三个核心界面的块状低保真',48,94,1800,24);
text(board,'灰块表示功能区域；短标签帮助辨认；右侧编号说明位置、用途与操作。当前为结构设计草案，待用户验证。',48,140,2480,18,false,'muted');
// Repeated blocks are instances of one editable, text-property component.
const lib=frame(p,'本页复用组件｜灰块',0,1460,1240,360,'canvas');
text(lib,'共享灰块组件 / Label、Caption 可替换；实例可调整高度',24,16,1150,20,true);
const block=figma.createComponent();block.name='WireBlock';lib.appendChild(block);block.x=24;block.y=68;block.resize(370,112);block.layoutMode='VERTICAL';block.primaryAxisSizingMode='FIXED';block.counterAxisSizingMode='FIXED';block.primaryAxisAlignItems='CENTER';block.paddingLeft=16;block.paddingRight=16;block.paddingTop=12;block.paddingBottom=12;block.itemSpacing=8;block.fills=[paint('block')];
let label=text(block,'区域名称',0,0,338,18,true);label.layoutSizingHorizontal='FILL';
let caption=text(block,'只放简短的结构标签',0,0,338,14,false,'muted');caption.layoutSizingHorizontal='FILL';
const lkey=block.addComponentProperty('Label','TEXT',label.characters),ckey=block.addComponentProperty('Caption','TEXT',caption.characters);label.componentPropertyReferences={characters:lkey};caption.componentPropertyReferences={characters:ckey};
block.description='用于本页功能占位块；共享灰度变量。Label与Caption是文字属性。宽度可调，中文自动换行。';
function box(parent,id,title,cap,y,h,w=370,x=16){let i=block.createInstance();parent.appendChild(i);i.name=id+'｜'+title;i.setProperties({[lkey]:id+'  '+title,[ckey]:cap});i.resize(w,h);i.x=x;i.y=y;return i;}
function line(parent,x1,y1,x2,y2){let v=figma.createVector();v.name='标注引线';v.vectorPaths=[{windingRule:'NONE',data:`M ${x1} ${y1} L ${x2} ${y2}`}];v.strokes=[paint('line')];v.strokeWeight=1;v.fills=[];parent.appendChild(v);return v;}
function note(base,id,title,body,y,cy){line(board,base+402,240+cy,base+438,240+cy);rect(board,'标注端点',base+399,240+cy-3,6,6,'ink');text(board,id+'｜'+title,base+450,y,320,18,true);text(board,body,base+450,y+30,320,16,false,'muted');}
function phone(x,name,title){text(board,name, x,198,700,22,true);let f=frame(board,name,x,240,402,874);f.strokes=[paint('line')];f.strokeWeight=1;rect(f,'系统状态区',0,0,402,24);rect(f,'底部安全区',0,850,402,24);let nav=box(f,'',title,'',24,56);nav.name='顶部导航';return {f,nav};}
const A=phone(48,'01｜AI主界面','AI问诊'),B=phone(912,'02｜AI回答界面','本次问诊'),C=phone(1776,'03｜历史记录界面','历史记录');
// Navigation labels stay short, are intentionally distinct from annotation text.
for(const o of[A,B,C]){o.nav.setProperties({[lkey]:o===A?'AI问诊':o===B?'返回     本次问诊':'返回     历史记录',[ckey]:''});o.nav.findAll(n=>n.type==='TEXT'&&n.name==='只放简短的结构标签').forEach(n=>n.visible=false);}
const ah=text(A.f,'历史记录',292,40,94,14,true);ah.resize(94,28);
const bh=text(B.f,'历史记录',292,40,94,14,true);bh.resize(94,28);
box(A.f,'A2','提问引导区','描述不适 · 持续时间 · 想了解的问题',104,112);
const input=box(A.f,'A3','问题输入区','多行输入 / 点击演示已输入状态',232,176);
const examples=box(A.f,'A4','示例问题区','示例 1          示例 2',424,120);
const send=box(A.f,'A5','发送问题','提交后进入回答界面',560,56);send.findAll(n=>n.type==='TEXT'&&n.characters==='提交后进入回答界面').forEach(n=>n.visible=false);
box(A.f,'A6','使用提示区','AI内容仅供参考，不能替代医生诊疗。',640,72);
text(A.f,'页面内容以灰块表示，非最终视觉稿',16,790,370,14,false,'muted');
note(48,'A1','顶部导航','位置：页面顶端。\n用途：明确当前页面，右侧进入历史。',258,52);
note(48,'A2','提问引导','位置：导航下方。\n用途：提示用户可以如何描述问题。',366,160);
note(48,'A3','问题输入','位置：页面中部的最大输入块。\n用途：填写问题；原型使用预设输入。',526,320);
note(48,'A4','示例问题','位置：输入区下方。\n用途：选择示例，填入后仍需点击发送。',690,484);
note(48,'A5','主要操作','位置：示例区下方。\n用途：发送问题，进入第 02 页。',794,588);
note(48,'A6','辅助说明','位置：发送按钮下方。\n用途：持续提示 AI 内容的参考性质。',882,676);
const question=box(B.f,'B2','用户问题区','展示本次提问，区别于 AI 回答',104,88);
box(B.f,'B3','重点摘要区','先浏览 2—3 条重点，再选择主题',208,96);
const topic1=box(B.f,'B4','主题卡片 1','已记录的信息 / 标题＋简要概述',320,108);
const topic2=box(B.f,'B4','主题卡片 2','还可以补充的信息 / 标题＋简要概述',440,108);
const topic3=box(B.f,'B4','主题卡片 3','如何描述得更清楚 / 标题＋简要概述',560,108);
text(B.f,'信息整理示例，不提供诊断或用药建议。',16,690,370,14,false,'muted');
const composer=box(B.f,'B5','继续补充或追问','固定输入区                         发送',742,80);
note(912,'B1','回答页导航','位置：页面顶端。\n用途：返回主界面，或进入历史记录。',258,52);
note(912,'B2','用户问题','位置：回答内容之前。\n用途：帮助确认当前回答对应的问题。',354,148);
note(912,'B3','回答摘要','位置：主题卡片之前。\n用途：先看到重点，减少阅读负担。',462,256);
note(912,'B4','主题卡片组','位置：摘要下方的三个独立块。\n用途：先呈现内容框架；点击卡片后\n再查看该主题详情，避免连续大段文字。',666,494);
note(912,'B5','固定追问区','位置：页面底部。\n用途：继续补充问题；正文在其上滚动。',988,782);
const search=box(C.f,'C2','搜索历史问诊','按标题、摘要查找已有回答',104,64);
text(C.f,'C3  全部记录 / 按时间从新到旧',16,190,370,14,false,'muted');
const h1=box(C.f,'C4','头痛两天的信息整理','11月20日    主题摘要占位    查看回答',224,148);
const h2=box(C.f,'C4','头痛出现时间的记录','11月18日    主题摘要占位    查看回答',388,148);
const h3=box(C.f,'C4','睡眠情况记录','11月15日    主题摘要占位    查看回答',552,148);
const more=box(C.f,'C5','更多历史记录','列表向下滚动；保留搜索与阅读位置',716,88);
note(1776,'C1','历史页导航','位置：页面顶端。\n用途：返回来时的主界面或回答页。',258,52);
note(1776,'C2','搜索入口','位置：标题下方。\n用途：用关键词找到历史记录。',342,136);
note(1776,'C3','结果与顺序','位置：搜索框下方。\n用途：显示数量；按时间从新到旧排列。',426,200);
note(1776,'C4','历史记录卡片','位置：列表主体，每条记录一个块。\n用途：通过主题、日期和摘要辨认记录；\n整卡点击后直接查看已有回答。',640,462);
note(1776,'C5','列表延伸区','位置：页面下部，继续向下滚动。\n用途：容纳更多记录；返回时保留位置。',966,760);
rect(board,'分隔线',48,1150,2544,1,'line');
text(board,'交互主线',48,1180,180,18,true);
text(board,'主界面 → 输入 / 选示例 → 发送 → 回答框架 → 点主题看详情     ｜     历史记录 → 搜索 → 点记录查看已有回答',220,1180,2320,18);
text(board,'制作范围：三个核心界面＋少量演示状态。短标签不是完整文案；输入与搜索采用预设状态。只完成原型流程自查，不代表用户验证。',48,1230,2544,16,false,'muted');
// Supporting prototype states remain outside the three-screen presentation.
const states=figma.createSection();states.name='交互演示补充状态｜非核心展示页';p.appendChild(states);states.x=0;states.y=1910;states.resizeWithoutConstraints(2280,1080);states.fills=[paint('canvas')];
text(states,'交互演示补充状态（不计入三个核心界面）',32,24,2000,24,true);
const filled=A.f.clone();states.appendChild(filled);filled.x=32;filled.y=90;filled.name='演示｜已输入问题';
filled.findOne(n=>n.name==='A3｜问题输入区').setProperties({[lkey]:'A3  已输入问题',[ckey]:'最近两天有头痛的感觉，想先整理需要补充的信息。'});
const detail=frame(states,'演示｜主题详情',470,90,402,874);box(detail,'','返回回答框架','',24,56);box(detail,'','主题详情标题','已记录的信息',104,96);box(detail,'','内容段落区','详细内容在这里展开，正文可继续向下延伸。',224,240);box(detail,'','补充说明区','次要说明 / 点击展开或收起',480,140);const close=box(detail,'','返回主题卡片','保留当前提问与阅读上下文',716,72);
const result=C.f.clone();states.appendChild(result);result.x=908;result.y=90;result.name='演示｜搜索头痛·两条结果';result.findOne(n=>n.name==='C2｜搜索历史问诊').setProperties({[lkey]:'头痛',[ckey]:'清除搜索 / 恢复全部记录'});result.findOne(n=>n.type==='TEXT'&&n.characters.startsWith('C3')).characters='C3  找到 2 条相关记录';result.findOne(n=>n.name==='C4｜睡眠情况记录').visible=false;result.findOne(n=>n.name==='C5｜更多历史记录').visible=false;
const old=frame(states,'演示｜历史回答详情',1346,90,402,874);box(old,'','返回历史记录','',24,56);const oldtitle=box(old,'','头痛两天的信息整理','11月20日 / 已有回答',104,112);box(old,'','已有回答框架','摘要、主题标题与对应概述',232,208);const oldback=box(old,'','返回历史记录','保留搜索条件',716,72);
const old2=old.clone();states.appendChild(old2);old2.x=1784;old2.name='演示｜第二条历史详情';old2.findOne(n=>n.name==='｜头痛两天的信息整理').setProperties({[lkey]:'头痛出现时间的记录',[ckey]:'11月18日 / 对应这条记录的已有回答'});
async function go(n,d,back=false){await n.setReactionsAsync([{trigger:{type:'ON_CLICK'},actions:[back?{type:'BACK'}:{type:'NODE',destinationId:d.id,navigation:'NAVIGATE',transition:null,resetScrollPosition:false}]}]);}
await go(input,filled);await go(examples,filled);await go(send,filled);await go(filled.findOne(n=>n.name==='A5｜发送问题'),B.f);await go(ah,C.f);await go(bh,C.f);await go(B.nav,A.f);await go(C.nav,A.f);await go(search,result);await go(result.findOne(n=>n.name==='C2｜搜索历史问诊'),C.f);await go(topic1,detail);const d2=detail.clone();states.appendChild(d2);d2.name='演示｜补充信息详情';d2.x=32;d2.y=1050;d2.findOne(n=>n.name==='｜主题详情标题').setProperties({[lkey]:'主题详情',[ckey]:'还可以补充的信息'});const d3=detail.clone();states.appendChild(d3);d3.name='演示｜描述方式详情';d3.x=470;d3.y=1050;d3.findOne(n=>n.name==='｜主题详情标题').setProperties({[lkey]:'主题详情',[ckey]:'如何描述得更清楚'});await go(topic2,d2);await go(topic3,d3);for(const dd of[d2,d3])for(const n of dd.children.filter(n=>n.type==='INSTANCE'&&n.name.startsWith('｜返回')))await go(n,B.f);states.resizeWithoutConstraints(2280,1960);await go(close,B.f);await go(detail.children.find(n=>n.name==='｜返回回答框架'),B.f);await go(h1,old);await go(h2,old2);await go(result.findOne(n=>n.name==='C4｜头痛两天的信息整理'),old);await go(result.findOne(n=>n.name==='C4｜头痛出现时间的记录'),old2);await go(oldback,null,true);await go(old.children.find(n=>n.name==='｜返回历史记录'),null,true);await go(old2.children.find(n=>n.name==='｜返回历史记录'),null,true);await go(old2.children.find(n=>n.name==='｜返回历史记录'&&n.y===716),null,true);
// The topic detail is explicitly a schematic state, not a medical response.
p.flowStartingPoints=[{nodeId:A.f.id,name:'三核心界面｜点击输入块→发送→主题；或历史检索'}];
p.selection=[board];figma.viewport.scrollAndZoomIntoView([board]);
const all=board.findAll(),types={};for(const n of all)types[n.type]=(types[n.type]||0)+1;
const report={page:p.id,board:board.id,home:A.f.id,answer:B.f.id,history:C.f.id,counts:types,images:all.filter(n=>'fills'in n&&Array.isArray(n.fills)&&n.fills.some(f=>f.type==='IMAGE')).length,fonts:[...new Set(all.filter(n=>n.type==='TEXT').map(n=>n.fontName.family))]};
p.setPluginData('blockWireframeReport',JSON.stringify(report));
figma.showUI('<meta charset="utf-8"><h2>三核心界面已生成</h2><p>独立新页：灰块布局、编号、画板外功能标注；保留原稿。</p><textarea style="width:100%;height:180px">'+JSON.stringify(report,null,2)+'</textarea><button onclick="parent.postMessage({pluginMessage:{type:\'close\'}},\'*\')">关闭，查看画布</button>',{width:680,height:350});figma.ui.onmessage=m=>{if(m.type==='close')figma.closePlugin()};
}
run().catch(e=>figma.showUI('<meta charset="utf-8"><p>'+String(e).replace(/</g,'&lt;')+'</p>',{width:700,height:250}));
