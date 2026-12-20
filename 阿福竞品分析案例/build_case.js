const created=[]; const images=[]; const boards=[];
await Promise.all(['Regular','Medium','Bold'].map(style=>figma.loadFontAsync({family:'Noto Sans SC',style})));
const page=figma.currentPage;page.name='阿福 · 页面拆解案例';
const C={bg:'#292929',panel:'#565656',line:'#737373',white:'#FFFFFF',muted:'#B9B9B9',green:'#49F58B',orange:'#FFBB76',purple:'#B9AEFF'};
function rgb(h){return {r:parseInt(h.slice(1,3),16)/255,g:parseInt(h.slice(3,5),16)/255,b:parseInt(h.slice(5,7),16)/255};}
function paint(h,opacity=1){return {type:'SOLID',color:rgb(h),opacity};}
function track(n){created.push(n.id);return n;}
function rect(p,name,x,y,w,h,fill,stroke){const n=track(figma.createRectangle());p.appendChild(n);n.name=name;n.x=x;n.y=y;n.resize(w,h);n.fills=fill?[paint(fill)]:[];if(stroke){n.strokes=[paint(stroke)];n.strokeWeight=1;}return n;}
function txt(p,s,x,y,w,size=20,col=C.white,style='Regular'){const n=track(figma.createText());p.appendChild(n);n.fontName={family:'Noto Sans SC',style};n.characters=s;n.fontSize=size;n.lineHeight={unit:'PERCENT',value:150};n.fills=[paint(col)];n.textAutoResize='HEIGHT';n.resize(w,Math.max(size*1.5,20));n.textAutoResize='HEIGHT';n.x=x;n.y=y;n.name=s.slice(0,35);return n;}
function auto(p,name,x,y,w,gap=12){const n=track(figma.createAutoLayout('VERTICAL'));p.appendChild(n);n.name=name;n.x=x;n.y=y;n.resize(w,10);n.fills=[];n.itemSpacing=gap;n.primaryAxisSizingMode='AUTO';n.counterAxisSizingMode='FIXED';return n;}
function atxt(p,s,w,size=20,col=C.white,style='Regular'){return txt(p,s,0,0,w,size,col,style);}
function frame(p,name,x,y,w,h){const n=track(figma.createFrame());p.appendChild(n);n.name=name;n.resize(w,h);n.x=x;n.y=y;n.fills=[];n.clipsContent=true;return n;}
function line(p,x1,y1,x2,y2,col=C.green){const n=track(figma.createVector());p.appendChild(n);n.name='标注连接线';n.vectorPaths=[{windingRule:'NONE',data:`M ${x1} ${y1} L ${x2} ${y2}`}];n.fills=[];n.strokes=[paint(col)];n.strokeWeight=1.5;return n;}
function board(i,title,sub,h=1450){const n=frame(page,`${String(i).padStart(2,'0')}｜${title}`,200+(i%2)*2120,200+Math.floor(i/2)*3040,1920,h);n.fills=[paint(C.bg)];boards.push({id:n.id,name:n.name,width:n.width,height:n.height});txt(n,`AI HEALTH  /  蚂蚁阿福  /  ${String(i).padStart(2,'0')}`,72,44,1400,16,C.muted,'Medium');txt(n,title,72,88,1680,48,C.white,'Bold');txt(n,sub,72,165,1740,19,C.muted);rect(n,'页眉分隔线',72,224,1776,1,C.line);txt(n,'基于用户提供的截图｜采集日期 2026.11.17｜版本未记录｜仅评价可见界面',72,h-54,1470,14,C.muted);txt(n,`${String(i).padStart(2,'0')} / 09`,1725,h-54,120,14,C.muted);return n;}
function sideTitle(b,name,desc){const a=auto(b,'页面名称与定位',72,470,300,24);atxt(a,name,300,62,C.white,'Bold');atxt(a,desc,280,20,C.muted);}
function shot(b,index,x,y,w=400,start=0,end=2048){const scale=w/943;const v=frame(b,`原始截图${String(index).padStart(2,'0')} · 证据视口`,x,y,w,(end-start)*scale);const r=rect(v,`截图${String(index).padStart(2,'0')} · 原始证据`,0,-start*scale,w,2048*scale,'#DAD5F0');images.push({index,nodeId:r.id});return {x,y,w,h:v.height,scale,viewportId:v.id,imageId:r.id};}
function bands(b,s,arr){for(const [a,z,label] of arr){const y=s.y+a*s.scale,h=(z-a)*s.scale;const box=auto(b,`分区｜${label}`,420,y,250,0);box.resize(250,h-3);box.primaryAxisSizingMode='FIXED';box.primaryAxisAlignItems='CENTER';box.counterAxisAlignItems='CENTER';box.fills=[paint(C.panel)];box.strokes=[paint(C.line)];box.strokeWeight=1;box.paddingLeft=16;box.paddingRight=16;const t=atxt(box,label,218,17,C.white,'Medium');t.textAlignHorizontal='CENTER';}}
function highlight(b,s,x,y,w,h,col=C.green){const r=rect(b,'分析标注框',s.x+x*s.scale,s.y+y*s.scale,w*s.scale,h*s.scale,null,col);r.strokeWeight=2;r.fills=[paint(col,.075)];return r;}
// Reusable note masters: editing any note text preserves its instance structure.
const kit=frame(page,'组件｜分析标注',4440,200,700,700);kit.fills=[paint(C.bg)];
const masters={};
for(const [kind,col] of [['优势观察',C.green],['待改进点',C.orange],['待验证',C.purple]]){const c=track(figma.createComponent());kit.appendChild(c);c.name=`分析标注/${kind}`;c.x=24;c.y=24+Object.keys(masters).length*215;c.layoutMode='VERTICAL';c.resize(580,180);c.primaryAxisSizingMode='AUTO';c.counterAxisSizingMode='FIXED';c.itemSpacing=7;c.fills=[];const a=txt(c,'标注标题',0,0,580,22,col,'Bold');const z=txt(c,'观察内容',0,0,580,18,C.white);const d=txt(c,'影响或建议',0,0,580,16,C.muted);const props=[c.addComponentProperty('标题','TEXT','标注标题'),c.addComponentProperty('观察','TEXT','观察内容'),c.addComponentProperty('影响与建议','TEXT','影响或建议')];[a,z,d].forEach((n,i)=>n.componentPropertyReferences={characters:props[i]});masters[kind]={id:c.id,node:c,props};}
function notes(b,y,items){const stack=auto(b,'分析说明',1160,y,660,32);for(const item of items){const [kind,title,obs,impact]=item;const m=masters[kind];const component=m.node;const ins=track(component.createInstance());stack.appendChild(ins);ins.setProperties({[m.props[0]]:title,[m.props[1]]:obs,[m.props[2]]:impact});}return stack;}
// 00 — Overview.
{
const b=board(0,'蚂蚁阿福 · AI 健康产品界面拆解','沿用参考案例的分区方式：左侧结构标注 / 中间原始界面 / 右侧客观分析',1450);
txt(b,'从提问入口\n到健康管理\n与就医服务',72,310,780,66,C.white,'Bold');txt(b,'15 张截图 · 6 类页面 · 1 个交互弹层',72,690,830,27,C.green,'Medium');
const list=auto(b,'案例目录',1030,310,760,30);for(const s of ['01  AI 助手首页','02  健康管理首页（滚动长图）','03  添加家庭成员弹层','04  设备与数据源管理','05  就医服务首页（滚动长图）','06–07  智能体广场与分类切换','08  个人中心','09  横向观察与后续验证'])atxt(list,s,760,24,C.white,'Medium');
const a=auto(b,'分析范围',72,880,820,18);atxt(a,'分析范围',820,26,C.white,'Bold');atxt(a,'已覆盖：一级栏目、健康指标卡片、成员添加方式、数据源入口、就医服务入口与智能体分类。',800,22);atxt(a,'待补充：注册与建档、实际授权过程、完整 AI 对话、报告上传与解读、核心任务结果。',800,21,C.muted);
const z=auto(b,'标注图例与证据边界',1030,950,760,16);atxt(z,'绿色  优势观察',740,22,C.green,'Bold');atxt(z,'橙色  待改进点',740,22,C.orange,'Bold');atxt(z,'紫色  待验证问题',740,22,C.purple,'Bold');atxt(z,'仅依据截图讨论结构与可见状态，不推断点击率、医疗效果或服务真实性。部分截图带反馈悬浮条，保留采集原貌。',740,18,C.muted);
}
// 01 — Assistant home.
{
const b=board(1,'首页 / AI 助手首页','页面定位：提供 AI 提问入口，同时通过健康场景卡片引导用户开始行动');sideTitle(b,'AI 助手\n首页','一级栏目：阿福\n页面状态：对话前');const s=shot(b,1,700,280);
bands(b,s,[[125,235,'顶部导航与操作区'],[255,425,'活动 Banner 区'],[500,1130,'AI 形象与欢迎内容区'],[1140,1350,'场景功能推荐区'],[1770,1890,'多模态输入区'],[1900,2030,'底部导航区']]);
highlight(b,s,55,1145,835,200);highlight(b,s,26,1775,890,110);highlight(b,s,75,257,795,165,C.orange);
notes(b,300,[['优势观察','场景内容连接具体行动','欢迎内容聚焦经期记录，并提供“去记录”的明确入口。','用户可从阅读说明直接进入记录任务，下一步较清晰。'],['优势观察','多种输入方式集中呈现','底部同时呈现语音、文字、相机及扩展入口。','为不同表达方式提供选择；实际识别与输入体验待验证。'],['待改进点','首页同时承载活动与咨询入口','顶部减重活动占据独立区域，咨询输入区位于底部。','可能分散首次提问时的注意力，可通过任务测试判断主入口是否易被发现。'],['待验证','欢迎内容的推荐依据','截图展示经期场景，但未展示该内容如何被选择。','补充建档前后与不同资料状态，验证推荐内容是否匹配用户需求。']]);
}
// 02 — Stitched health dashboard (cropped viewports, unchanged source pixels).
{
const b=board(2,'健康管理首页 / 健康数据看板','图2—5按滚动顺序组织为长图：顶部概览 → 日常记录 → 活动指标 → 生理指标',2850);sideTitle(b,'健康\n管理','一级栏目：健康\n子栏目：健康');let yy=280;const s=shot(b,2,700,yy,400,0,1860);yy+=s.h;const q=shot(b,3,700,yy,400,370,1550);yy+=q.h;const r=shot(b,4,700,yy,400,370,1560);yy+=r.h;const z=shot(b,5,700,yy,400,635,2048);
bands(b,s,[[135,235,'顶部 Tab 导航区'],[250,345,'成员切换与管理区'],[365,780,'今日健康概览区'],[780,970,'健康建议区'],[985,1245,'活动 Banner 区'],[1260,1860,'健康指标卡片区\n步数 / 饮食']]);
for(const [v,label]of [[q,'健康指标卡片区\n经期 / 体重 / 睡眠 / 运动'],[r,'健康指标卡片区\n活动热量 / 站立 / 锻炼 / 血氧'],[z,'健康指标卡片区\n血糖 / 血压 / 压力 / 心率']]){const end=v===z?v.h-82:v.h;const n=auto(b,'分区｜'+label,420,v.y,250,0);n.resize(250,end-3);n.primaryAxisSizingMode='FIXED';n.primaryAxisAlignItems='CENTER';n.fills=[paint(C.panel)];n.strokes=[paint(C.line)];atxt(n,label,230,17).textAlignHorizontal='CENTER';}
const nav=auto(b,'分区｜底部导航',420,z.y+z.h-80,250,0);nav.resize(250,80);nav.primaryAxisSizingMode='FIXED';nav.primaryAxisAlignItems='CENTER';nav.fills=[paint(C.panel)];atxt(nav,'底部导航区',230,17).textAlignHorizontal='CENTER';
highlight(b,s,80,430,785,330);highlight(b,s,25,1295,890,560);rect(b,'空状态观察框',q.x,q.y+50,q.w,q.h-80,null,C.orange);
notes(b,300,[['优势观察','先展示概览，再展开指标','精力、饮食、活动以圆环汇总，随后提供建议和具体指标。','建立从整体状态到单项记录的浏览顺序。'],['优势观察','成员入口靠近健康数据','“本人”与添加入口位于页面顶部。','有助于识别当前查看对象；切换后数据范围与提示待验证。'],['待改进点','多张空卡片增加浏览距离','经期、体重、睡眠等多项数据尚未记录，仍保留较大的图表区域。','可考虑优先展示已启用指标，或允许折叠、排序与自定义。'],['优势观察','不同数据缺口提供对应行动','卡片分别展示“去记录”“去授权”“连接手环手表”等按钮。','用户能从当前卡片进入补充数据的相关流程。']]);
notes(b,1430,[['待改进点','无数据状态中的图表可能被误读','部分空卡片仍展示浅色柱形或数值参考线。','可进一步区分占位图、目标值与真实记录，避免形成已有数据的印象。'],['待验证','数据来源与更新时间是否可追溯','部分已记录卡片显示更新时间，其他指标尚无有效记录。','继续查看单项详情，确认来源、单位、时间范围和修改方式。'],['待验证','长图为分析性拼接','按现有截图裁去重复固定区域及重叠内容，保留原始卡片内容。','用于观察信息顺序，不代表单次截取的连续长屏；滚动衔接仍可补截验证。']]);
}
// 03 — Family sheet.
{
const b=board(3,'添加家庭成员 / 底部弹层','流程位置：健康管理 → 添加成员 → 选择邀请或手动创建');sideTitle(b,'添加\n家庭成员','交互类型：底部弹层\n当前步骤：选择添加方式');const s=shot(b,6,700,280);
bands(b,s,[[0,1300,'背景遮罩层'],[1305,1440,'标题与关闭区'],[1440,1555,'信息用途说明区'],[1580,1950,'添加方式选择区']]);highlight(b,s,25,1580,890,370);highlight(b,s,40,1440,850,110,C.orange);
notes(b,300,[['优势观察','两种添加方式并列呈现','“邀请家人”对应扫码邀请，“创建家人”对应手动输入。','通过操作方式说明帮助用户区分两个入口。'],['优势观察','保留原页面上下文','底部弹层覆盖在健康数据页面上，背景变暗并保留可见轮廓。','用户能够理解当前操作与健康管理的关系。'],['待改进点','说明文字仍可更加具体','当前说明强调信息真实性及个性化医疗服务，未在此处解释两种方式的资料共享差异。','可在后续步骤说明由谁填写、谁可查看，以及如何取消关联。'],['待验证','后续建档与成员切换体验','截图只覆盖添加方式选择。','补充资料字段、必填项、取消返回与添加成功后的页面变化。']]);
}
// 04 — Devices.
{
const b=board(4,'设备与数据源管理页','页面定位：连接硬件设备、授权健康应用，并查看既有数据同步状态');sideTitle(b,'设备与\n数据源','一级栏目：健康\n子栏目：设备');const s=shot(b,7,700,280);
bands(b,s,[[130,240,'顶部 Tab 导航区'],[255,590,'已接入应用与同步状态区'],[590,685,'应用管理与帮助区'],[820,1430,'硬件设备接入区'],[1440,1855,'健康应用授权入口区'],[1870,2030,'底部导航区']]);highlight(b,s,30,345,885,340);highlight(b,s,30,825,885,600);highlight(b,s,30,1450,885,400,C.orange);
notes(b,300,[['优势观察','同步状态和时间可见','苹果健康卡片展示“已同步”、设备来源及数据更新时间。','用户可以初步判断应用是否已接入，以及数据是否刚刚更新。'],['优势观察','硬件和应用分区明确','体脂秤、手环手表等硬件入口，与健康应用授权入口分组展示。','减少两类接入方式混在一起带来的辨认负担。'],['待改进点','授权入口的说明可更完整','当前列表主要展示应用名与“去授权”。','可在进入授权前说明数据种类与用途，帮助用户判断是否继续。'],['待验证','此页尚未展示实际授权过程','现有截图显示接入入口与已同步状态。','补充授权说明、权限选择、拒绝、成功、撤销与同步失败等状态。']]);
}
// 05 — Medical services.
{
const b=board(5,'就医服务首页 / 医疗服务聚合页','图8—9按滚动顺序组织：医保服务 → 支付与保障 → 看病用药服务',1660);sideTitle(b,'就医\n服务','一级栏目：就医\n子栏目：就医服务');const s=shot(b,8,700,280,400,0,1310);const q=shot(b,9,700,280+s.h,400,865,2048);
bands(b,s,[[125,240,'顶部 Tab 与城市选择区'],[250,340,'就诊人切换区'],[360,850,'医保服务与凭证区'],[850,1045,'凭证安全提示区'],[1050,1180,'医保快捷功能区'],[1180,1310,'商保服务入口区']]);
const a=auto(b,'分区｜看病用药',420,q.y,250,0);a.resize(250,q.h-80);a.primaryAxisSizingMode='FIXED';a.primaryAxisAlignItems='CENTER';a.fills=[paint(C.panel)];atxt(a,'看病用药服务区\n双列服务卡片网格',230,17).textAlignHorizontal='CENTER';const n=auto(b,'分区｜底部导航',420,q.y+q.h-80,250,0);n.resize(250,80);n.primaryAxisSizingMode='FIXED';n.primaryAxisAlignItems='CENTER';n.fills=[paint(C.panel)];atxt(n,'底部导航区',230,17).textAlignHorizontal='CENTER';
highlight(b,s,40,850,860,180);rect(b,'服务入口标注框',q.x,q.y+55,q.w,q.h-145,null,C.green);
notes(b,300,[['优势观察','服务入口配有任务说明','AI挂号、报告解读、极速问诊等名称下方提供补充文案。','有助于用户初步理解各入口的用途；服务表现需进入后验证。'],['优势观察','凭证区域提供分享风险提醒','医保凭证区域显示防诈骗提示与明确确认按钮。','在凭证使用场景中提醒用户注意展示与分享行为。'],['待改进点','医保模块占据较多首屏空间','进入页面后先看到大面积医保凭证区域，其他咨询服务位于下方。','可根据主要使用任务验证模块优先级，或提供更直接的常用服务入口。'],['待验证','服务入口不等于功能完成','当前只看到AI诊室、挂号、找医生与报告解读的入口。','补充至少一条“选择服务 → 提交信息 → 获取结果”的流程。']]);
}
// 06 — Agents main.
{
const b=board(6,'智能体广场 / 分类列表页','页面定位：通过搜索、最近使用和分类浏览，寻找特定健康或医疗智能体');sideTitle(b,'智能体\n广场','一级栏目：就医\n子栏目：智能体');const s=shot(b,10,700,280);
bands(b,s,[[130,240,'顶部 Tab 与城市选择区'],[255,365,'智能体搜索区'],[390,820,'关注与最近使用区'],[840,925,'智能体分类导航区'],[930,1005,'分类筛选区'],[1020,1855,'智能体列表区'],[1870,2030,'底部导航区']]);highlight(b,s,30,255,885,105);highlight(b,s,30,1020,885,475);highlight(b,s,85,725,220,65,C.orange);
notes(b,300,[['优势观察','提供三种寻找路径','用户可以搜索、找回最近使用的对象，或按分类浏览。','兼顾目标明确、重复使用与探索式浏览等不同任务。'],['优势观察','卡片呈现对象身份与能力','医生AI分身卡片展示名称、所属机构、身份标签、擅长方向及咨询入口。','方便用户初步区分服务对象；身份展示不等同于回答准确性验证。'],['待改进点','最近使用的名称被截断','最近使用区域中的“樊嘉院士…”未完整展示。','遇到相似头像或名称时可能影响辨认，可补充机构或完整名称展示方式。'],['待验证','AI分身与真人服务的边界','列表同时呈现医生身份和AI标识。','进入详情与对话，检查是否解释AI回答、真人参与及服务范围。']]);
}
// 07 — Four tab states, four original screenshots.
{
const b=board(7,'智能体广场 / 分类切换对照','图11—14是同一页面的不同分类状态，重点比较卡片信息如何随对象类型变化',1450);
const states=[['医院官方',11,'机构名称 / 医院等级 / 简介 / 距离'],['卫健官方',12,'地区 / 所属机构 / 服务介绍'],['医保官方',13,'地区 / 所属机构 / 政策与办事范围'],['健康生活',14,'能力标签 / 提供方 / 场景介绍']];
for(let i=0;i<states.length;i++){const [name,index,cap]=states[i];const x=96+i*450;txt(b,name,x,272,400,28,C.white,'Bold');const s=shot(b,index,x,335,360);highlight(b,s,25,835,890,95);txt(b,cap,x,1150,390,17,C.muted);}
txt(b,'共同结构：搜索 → 最近使用 → 分类导航 → 对象卡片列表',96,1230,1660,23,C.green,'Medium');txt(b,'可优化：不同类型对象的标签含义、排序依据及适用地区，需要在详情或规则说明中进一步核对。',96,1280,1660,20,C.orange);
}
// 08 — Profile.
{
const b=board(8,'个人中心 / 我的','页面定位：集中管理用户资料、订单、个人健康服务与应用设置');sideTitle(b,'个人\n中心','一级栏目：我的\n页面类型：账户与服务管理');const s=shot(b,15,700,280);
bands(b,s,[[140,235,'页面标题区'],[260,440,'用户信息区'],[475,730,'订单服务区'],[755,1210,'个人健康服务区'],[1240,1355,'设置入口区'],[1380,1730,'工具与支持区'],[1760,1850,'品牌标识区'],[1870,2030,'底部导航区']]);highlight(b,s,30,475,885,255);highlight(b,s,30,755,885,455);
notes(b,300,[['优势观察','订单按服务类型分组','挂号、问诊、买药集中在“我的订单”模块。','用户可以按已使用的服务类型查找相关记录。'],['优势观察','个人健康服务独立成组','健康档案、我的药箱、我的家人、健康行动放在同一组列表中。','将持续管理相关的入口集中呈现。'],['待改进点','部分入口的含义需要进一步区分','页面同时存在“健康档案”“健康行动”“个性化”等入口。','可通过简短说明或进入页标题，帮助用户理解各自管理的内容。'],['待验证','跨入口的数据与成员是否一致','健康栏目与个人中心均包含成员或设备相关入口。','验证从不同入口进入后是否指向同一信息，并保留当前成员。']]);
}
// 09 — Conclusions and next steps, no fabricated test results.
{
const b=board(9,'设计观察 / 对自己项目的启发','结论来自截图观察；以下建议需要结合目标用户与任务验证',1450);
const left=auto(b,'可借鉴设计',96,300,800,25);atxt(left,'可以借鉴的设计',800,34,C.green,'Bold');for(const s of ['01  首页用具体场景连接提问与行动。','02  健康看板先汇总，再展开单项指标。','03  空状态提供对应的数据补充入口。','04  用成员切换支持个人与家庭管理。','05  智能体卡片解释身份、能力与提供方。'])atxt(left,s,790,24);
const right=auto(b,'优先验证问题',1030,300,790,25);atxt(right,'优先验证的问题',790,34,C.orange,'Bold');for(const s of ['01  用户第一次能否迅速找到提问入口？','02  大量无数据卡片是否妨碍浏览？','03  授权前是否理解数据用途与范围？','04  能否分清AI回答与真人医疗服务？','05  得到解释后，是否知道下一步做什么？'])atxt(right,s,780,24);
rect(b,'下半页分隔线',96,850,1728,1,C.line);const bot=auto(b,'补充采集计划',96,900,1720,18);atxt(bot,'下一轮补充截图',1720,29,C.white,'Bold');atxt(bot,'注册 / 隐私说明 → 健康建档 → 权限申请与拒绝 → 输入健康问题 → AI追问与生成状态 → 回答与后续行动 → 历史记录',1710,23);atxt(bot,'报告解读：上传入口 → 选择图片 → 识别确认 → 解读结果 → 错误与重试。',1710,23);atxt(bot,'对比其他产品时，使用同一任务、同一问题与相近资料条件，并记录版本、日期、操作步骤及实际结果。',1710,21,C.muted);
}
images.sort((a,b)=>a.index-b.index);figma.viewport.scrollAndZoomIntoView([page.children.find(n=>n.id===boards[0].id)]);
return {createdNodeIds:created,mutatedNodeIds:[page.id],pageId:page.id,boards,imageTargets:images,font:'Noto Sans SC',noteComponents:Object.values(masters).map(v=>v.id),boardCount:boards.length};
