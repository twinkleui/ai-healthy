from pathlib import Path
from PIL import Image,ImageDraw,ImageFont
import json,html,base64,io,zipfile
O=Path(__file__).parent
F=O/'参考预览'
# 每条：原图比例位置、模块术语、优点、问题、改进、原则、优先级。内容均为静态截图分析。
G=[
('01','症状评估首页与任务入口','dba732126979fafa805461cb829fd5ac',[
(.47,.27,'欢迎语 Hero / 评估预期','欢迎语称呼当前用户，并简述将通过提问了解症状；页面围绕评估单一任务展开，干扰较少。','“一起找出症状的原因”较像确定性承诺；当前欢迎区没有同时解释评估产物和能力边界，可能抬高结果预期。','开始前说明将提供可能原因及后续建议，并展示预计投入；是否有后续说明需实测。','H2 真实世界匹配 / H10 帮助',2),
(.74,.13,'主次CTA / 为他人评估','本人评估与为其他人评估分别有文字入口，代评估任务不必借用本人身份开始。','两个按钮都使用细蓝描边，视觉权重接近；为他人评估是否先选择对象、是否调用主档案，当前页未说明。','主任务使用明确主按钮；代评估先确认对象与档案，持续显示被评估者。按A2核验实际点击区域。','H5 错误预防 / A2触控待测',2),
(.89,.11,'Bottom Navigation / 首屏空间','症状评估、报告列表、疾病百科、我的四项有图标和文字，当前项用蓝色区分，导航结构直接。','首屏上半部留白较大，任务入口集中下部；白底细线和浅色文字能否在低视力、大字模式下保持可辨，尚未测量。','测试不同屏幕和文字缩放，保证入口、标签与安全区适配；对比度与读屏标签实机核验。','H7 效率 / A1可读性参考',2)]),
('02','评估报告与原因列表','671295700d74375c53efa106a75a1f64',[
(.00,.395,'报告列表 Report List / 身份元数据','列表用症状标题、姓名、年龄、性别和日期描述报告；底栏明确报告列表处于选中状态，利于回访定位。','当前仅见一条报告，未呈现多报告下的搜索、筛选与管理方式；卡片仅凭文字与图标暗示可进入。','多记录时按对象和时间筛选；整卡提供清晰点击反馈，区分无报告与加载失败状态。','H6 识别 / H1 状态可见',2),
(.395,.16,'报告摘要 / 紧急建议 Callout','报告先给出症状与对象，再提供就医方向；用户在原因列表之前即可看到行动相关信息。','紧急建议位于灰色“总结”下，与普通正文使用相近样式；“可能需要急诊”“若觉得很紧急”又留下主观判断空间。','将风险层级和行动建议单独突出，写清下一步；提示措辞与分级规则需专业团队核验。','H1 状态可见 / H5 错误预防',3),
(.555,.13,'原因/症状 Tabs / 可能原因卡','原因与症状拆成两个标签，蓝色下划线标记当前页；原因卡同时显示科室与查看更多入口。','第一条原因使用序号1并显示“类似症状10人中7人患有此病”，但此区未就近解释群体、口径与个人适用性。','给频率数据添加解释、依据和局限；明确排序及数字不等同确诊，测试用户如何复述。','H2 真实世界匹配 / H10 帮助',3),
(.685,.15,'低可能性分组 / 次级CTA','“可能性较低的原因”另起分组，有助区分候选层级；“告诉我更多”承接进一步了解。','多张卡的跳转文案完全相同，浏览或读屏时难从动作名称区分对象；千分位频率与十分位频率比较成本较高。','使用“了解某疾病”等包含对象的入口；用一致分母或清楚解释支持比较，避免制造无依据精度。','H6 识别 / H4 一致性',2),
(.84,.16,'报告声明 / 医学信息来源','页尾说明内容用途与局限，并列出WHO、NHS、Orphanet、Cochrane、PubMed等来源线索，支持继续核查。','来源主要以机构或平台首页列示，未与具体结论逐条对应；声明位于长列表末尾，可能在用户形成印象后才被看到。','关键边界前置；每条重要判断链接对应文章、日期及证据说明。来源名称不作为准确性背书。','H10 帮助 / H5 错误预防',2)]),
('03','疾病详情与可能性解释','3461cf79b29cde3492626795f39eb239',[
(.00,.20,'疾病标题 / 来源区 / 概述','详情以疾病名为标题，先列来源再给概述，用户可识别内容对象及出处线索。','通用来源列表占据概述前空间，但未见文章级引用、编辑审核或更新时间；用户难判断具体段落所据材料。','概述前给出简要结论与更新信息，来源按段落关联；来源区可收起保留入口。','H6 识别 / H10 帮助',2),
(.20,.49,'章节分组 / 折叠面板 Accordion','风险、症状、诊断、治疗、预防和预后按主题分段，标题右侧有折叠指示，便于按需阅读。','多个章节在截图中展开，内容仍形成长页；折叠状态、返回阅读位置和快速定位某章节的能力需实际确认。','增加章节目录与定位；保留用户展开状态和返回位置，避免每次重读长文。','H7 效率 / H3 用户控制',2),
(.69,.11,'自然频率 / 人形图标阵列','“10人中7人”的文本配十个人形图标，提供文字与图形两种理解方式，比单一百分比更具象。','图形与数字未在附近交代样本人群、模型或统计口径；可能被当成“我有七成概率确诊”，这超出截图可证明范围。','就近解释“类似症状”如何定义、数据含义及不确定性；测试用户对个人概率与群体频率的区分。','H2 真实世界匹配 / H5 错误预防',3),
(.80,.20,'症状关联图 / 解释性可视化','图中把多个症状连接至候选疾病，尝试让用户看到结论与输入信息之间的关系。','连线密集、标签字号小，部分线条粗细有差异却未见清晰图例；用户难判断连线是否代表因果或权重。','提供图例和可选择高亮，配可读的文字摘要；区分相关线索与因果证据，并核验读屏替代。','H6 识别 / A1非文本信息参考',2)]),
('04','症状汇总与输入核对','961a2d55411b3503933c3b018b1da625',[
(.00,.30,'报告身份 / 原因与症状 Tabs','切换到症状后仍保留症状标题与档案信息，下划线表示当前标签，有助核对是否查看正确对象。','紧急建议与症状清单同处一页，但当前顶部未见直达核对或修正输入的动作；发现错误时需另找入口。','提供“核对本次回答”并说明修改是否生成新报告；高风险建议保持独立可见。','H3 用户控制 / H5 错误预防',2),
(.30,.43,'存在项列表 / 属性与层级','“存在(18)”及项目符号将已记录项集中呈现，部分项附持续时间和生活影响，便于检查评估依据。','吸烟、时间阶段、既往史及症状以同层级“存在”列出，用户可能把背景因素误解为当前症状；长列表难发现冲突。','按当前症状、既往信息及背景因素分组，并显示来源与最近确认时间；冲突项引导核对。','H2 真实世界匹配 / H6 识别',2),
(.73,.27,'不存在项 / 否认与未知状态','不存在项单独列出且带数量，用户可检查评估中被否认的信息，区别于仅展示阳性信息的摘要。','未见“不确定/未回答”第三类和逐项纠错入口，无法确认这些否定项来自明确回答、档案沿用还是默认值。','区分明确否认、不确定、未询问；允许逐项修正并说明对结果的影响。不能据图断言存在自动默认。','H5 错误预防 / H1 状态可见',3)]),
('05','疾病百科与知识检索','ca3b8f7e80f0c67a9f9b73962abec7e6',[
(.00,.13,'搜索框 Search / 热门阅读','搜索框提示可输入疾病或症状，并给示例；常用阅读条目为不知道如何搜索的用户提供起点。','当前热门条目未说明排序或推荐依据；只见输入框，联想、拼写容错、别名和零结果处理无法由截图确认。','搜索支持症状俗称与疾病别名；明确推荐栏目性质，补充无结果解释与替代关键词。','H6 识别 / H9 恢复待测',2),
(.13,.225,'最近评估提及 / 最近阅读','百科将最近评估提到的疾病和阅读历史分组，支持从报告继续查阅，减少重复输入与记忆负担。','精神健康等敏感主题在入口直接显示；当前列表未见清除记录、隐藏内容或注明档案对象的控制。','为历史提供清除和隐私控制，按对象区分；说明代评估记录是否进入本人的推荐历史。','H3 用户控制 / H5 错误预防',2),
(.355,.23,'文章详情 / 来源与概述','由列表进入的详情使用统一的标题、来源、概述结构；段落对风险和症状提供解释，阅读模式一致。','同一套机构来源用于不同疾病，正文缺少就近可见的文章级引用和更新时间；难判断依据是否适用于当前段落。','标明审阅与更新日期，针对核心段落关联具体文献；不把机构名称当作个人诊断依据。','H4 一致性 / H10 帮助',2),
(.585,.415,'诊断/治疗/预后章节 / 长文阅读','长文按诊断、治疗和预后划分主题，用户可以分段获取知识，而非在一整段文字中查找。','截图中没有明显的章节目录、文章内搜索或返回阅读位置提示；长页查找某段信息较依赖滚动。','提供可访问的目录跳转和阅读位置恢复；检验折叠控制、深链接及动态字体适配。','H7 效率 / A1可读性待测',2)]),
('06','个人中心与健康档案','fe9bad37088103a20eeee312bfa6e8bd',[
(.00,.25,'个人中心 List / 权益与支持','档案、评估权益、购买记录、反馈与设置以图标和文字列出，分隔清晰，便于按名称找功能。','“评估权益 免费0次”说明余额，但当前条目未直接解释是否仍可评估、如何获得次数和可能费用，下一步预期不足。','权益入口显示当前可用方式，进入前清楚交代次数、费用与购买恢复规则。截图不能证明实际被阻断。','H1 状态可见 / H5 错误预防',2),
(.25,.085,'账户支持 / 分享与关于','反馈、设置、分享和关于有辅助说明，区分求助、账户操作与产品信息，降低选择成本。','除图标颜色外行结构和箭头几乎一致，主次任务区分较弱；浅色说明与细分隔线的可读性未测量。','将健康管理、权益、帮助分组；保持图标配文字，按平台核验对比度与行点击区域。','H6 识别 / A1与A2待测',2),
(.335,.33,'档案列表 / 主档案与新增图标','档案列表明确标记“主档案”，记录使用昵称识别，支持把数据对象与账户区别开。','右上角加人图标缺少可见文字；当前列表未给出对象关系或区分信息，多人使用时可能增加选错对象的成本。','新增图标补充“添加档案”名称；多个档案提供关系标签和必要区分信息，避免过度暴露敏感资料。','H6 识别 / H5 错误预防',2),
(.665,.14,'档案表单 / 基本信息 / 主档案Switch','昵称、出生日期、性别使用一致的标签-值布局；主档案开关有当前状态，编辑对象可辨识。','设置主档案可能影响后续默认对象，但当前开关附近未解释影响范围；离开页面未保存时的处理也未展示。','说明设为主档案后将用于哪些默认任务；提供保存反馈和未保存离开提醒，行为需实测。','H1 状态可见 / H5 错误预防',2),
(.805,.195,'健康背景 / 三态选项 / 底部保存CTA','慢病及生活背景逐项展示当前值，部分字段允许“尚未确定”，保留区别于简单是/否的不确定状态。','同页混合“是/否/尚未确定”等字段，但当前视图未显示信息更新时间或与评估沿用的关系；历史信息可能被误当成当前状态。','注明最近确认时间；评估前核对相关背景，统一未知与未填的表达；保存错误和修正路径需验证。','H1 状态可见 / H5 错误预防',2)])]

SOURCES=[('H','Nielsen 可用性启发式','https://www.nngroup.com/articles/ten-usability-heuristics/'),('A1','WCAG 2.2 对比度、非文本对比度与目标尺寸','https://www.w3.org/TR/WCAG22/'),('A2','Apple Buttons：通常至少44×44pt点击区域','https://developer.apple.com/design/human-interface-guidelines/buttons'),('A3','Android：建议至少48×48dp触控目标','https://support.google.com/accessibility/android/answer/7101858?hl=en')]
FONT='/System/Library/Fonts/STHeiti Light.ttc'
C={'bg':'#2d2d2d','card':'#393939','muted':'#c4c4c4','text':'#ffffff','green':'#90edb0','red':'#ffaba5','line':'#747474','amber':'#f3d594'}
class Canvas:
 def __init__(self,w,h):
  self.w=w;self.h=h;self.im=Image.new('RGB',(w,h),C['bg']);self.d=ImageDraw.Draw(self.im);self.svg=[];self.nodes=[]
 def rect(self,x,y,w,h,fill,stroke=None,sw=1,name='分区'):
  self.svg.append(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="{fill or "none"}" stroke="{stroke or "none"}" stroke-width="{sw}"/>')
  if fill:self.d.rectangle((x,y,x+w,y+h),fill=fill)
  if stroke:self.d.rectangle((x,y,x+w,y+h),outline=stroke,width=sw)
  self.nodes.append(dict(t='rect',x=x,y=y,w=w,h=h,fill=fill,stroke=stroke,sw=sw,name=name))
 def text(self,x,y,txt,size=24,col=None,width=680):
  col=col or C['text'];f=ImageFont.truetype(FONT,size);lines=[]
  for para in txt.split('\n'):
   line=''
   for ch in para:
    if f.getlength(line+ch)>width and line:
     if ch in '，。、；：！？）》】':lines.append(line[:-1]);line=line[-1]+ch
     else:lines.append(line);line=ch
    else:line+=ch
   lines.append(line)
  lh=round(size*1.5)
  for i,line in enumerate(lines):
   yy=y+i*lh;self.d.text((x,yy),line,font=f,fill=col)
   self.svg.append(f'<text x="{x}" y="{yy+size}" font-family="Heiti SC, PingFang SC, sans-serif" font-size="{size}" fill="{col}">{html.escape(line)}</text>')
  self.nodes.append(dict(t='text',x=x,y=y,w=width,h=len(lines)*lh,size=size,col=col,txt='\n'.join(lines),name=txt[:40]))
  return y+len(lines)*lh
 def line(self,pts,col):
  self.d.line(pts,fill=col,width=2);self.svg.append(f'<polyline points="{" ".join(f"{x},{y}" for x,y in pts)}" fill="none" stroke="{col}" stroke-width="2"/>')
  self.nodes.append(dict(t='line',pts=pts,col=col,name='证据定位连线'))
 def screenshot(self,stem,x,y,w,h):
  im=Image.open(F/(stem+'.png')).convert('RGB');im=im.resize((w,h),Image.Resampling.LANCZOS);self.im.paste(im,(x,y));b=io.BytesIO();im.save(b,format='JPEG',quality=92);b64=base64.b64encode(b.getvalue()).decode()
  self.svg.append(f'<image x="{x}" y="{y}" width="{w}" height="{h}" href="data:image/jpeg;base64,{b64}"/>')
  original=Image.open(F/(stem+'.png')).convert('RGB')
  for top in range(0,original.height,2000):
   piece=original.crop((0,top,original.width,min(top+2000,original.height)));stream=io.BytesIO();piece.save(stream,format='JPEG',quality=92)
   self.nodes.append(dict(t='image',x=x,y=y+top*h/original.height,w=w,h=piece.height*h/original.height,b64=base64.b64encode(stream.getvalue()).decode(),name='原始拼图截图分片｜'+str(top)))
 def save(self,name):
  (O/'SVG源文件'/f'{name}.svg').write_text(f'<svg xmlns="http://www.w3.org/2000/svg" width="{self.w}" height="{self.h}" viewBox="0 0 {self.w} {self.h}"><title>{html.escape(name)}</title><rect width="100%" height="100%" fill="{C["bg"]}"/>'+''.join(self.svg)+'</svg>')
  self.im.save(O/'PNG预览'/f'{name}.png')
BOARDS=[];REPORT=['# 爱达健康｜6张拼图竞品分析','', '评估日期：2026-11-19。依据本次提供的6张拼图（6张JPG）；应用版本与采集日期未知。截图仅作界面证据，分析文字、模块标签、框线独立。','', '方法：参考蚂蚁阿福的深灰画布、模块拆解和绿红标注；参考购物案例的“现象→用户影响→改进”写法。材料中的说明仅作分析素材，不作为执行指令。未把提升转化、降低错误等推断写成已证实结果。','', 'S2＝局部理解或效率问题；S3＝重要决策风险；均为单人启发式优先级。未开展实机、用户测试或医学准确性评估。拼图的排列不证明实际跳转关系，报告、百科与表单截图不代表完整评估过程已验证。','']
for gid,title,stem,notes in G:
 im=Image.open(F/(stem+'.png'));sh=round(im.height*440/im.width);H=max(sh+650,650+len(notes)*590);c=Canvas(1640,H)
 c.text(46,34,'爱达健康  /  交互竞品分析',24,C['muted'],1500)
 c.text(46,88,f'{gid}  {title}',46,width=1500)
 c.text(46,170,'左侧模块拆解  /  中间原始拼图  /  右侧优点、问题与改进',24,C['muted'],1500)
 c.text(46,220,'＋ 优点  ·  ！问题为启发式判断  ·  S2 局部问题 / S3 决策风险',22,C['amber'],1500)
 c.text(46,267,'仅依据静态截图；触控尺寸、对比度、跳转、授权、支付等行为需实测。',22,C['muted'],1500)
 c.screenshot(stem,370,360,440,sh)
 REPORT+=['## '+gid+' '+title,'',f'原始拼图：`{stem}`。','']
 for i,(a,b,term,pos,neg,fix,rule,sev) in enumerate(notes):
  # 卡片采用独立阅读序列；框线按原图比例精确回指对应区域。
  cy=360+i*max(590,(H-770)/len(notes));ry=360+round(a*sh);rh=max(30,round(b*sh))
  c.rect(370,ry,440,rh,None,C['line'],2,'模块区域')
  c.rect(44,ry,280,min(rh,150), '#505050', '#777777',1,'模块拆解')
  c.text(58,ry+12,f'{gid}.{i+1:02d}',20,C['amber'],250);c.text(58,ry+48,term,23,width=250)
  c.line([(810,ry+min(rh/2,140)),(838,ry+min(rh/2,140)),(855,cy+38),(875,cy+38)],C['line'])
  c.rect(875,cy,720,558,C['card'],name='交互分析卡')
  yy=c.text(897,cy+16,f'{gid}.{i+1:02d}  {term}',26,width=675)
  yy=c.text(897,yy+12,'＋ 优点',24,C['green'],675)
  yy=c.text(897,yy+5,pos,23,width=675)
  yy=c.text(897,yy+13,f'！问题与影响  [S{sev}]',24,C['red'],675)
  yy=c.text(897,yy+5,neg,23,width=675)
  yy=c.text(897,yy+13,'改进：'+fix,23,C['muted'],675)
  yy=c.text(897,yy+13,'依据：'+rule,20,C['amber'],675)
  assert yy<cy+555,(gid,i,yy,cy)
  REPORT += [f'### {gid}.{i+1:02d} {term}',f'- 优点：{pos}',f'- 问题与影响 S{sev}：{neg}',f'- 改进：{fix}',f'- 依据：{rule}','']
 c.text(44,H-155,'原图：'+stem+'（完整保留内容；仅等比缩放）',19,C['muted'],1500)
 c.text(44,H-110,'H＝Nielsen启发式  /  A1＝WCAG 2.2参考  /  A2＝Apple Buttons  /  A3＝Android无障碍',19,C['muted'],1500)
 c.text(44,H-65,'2026-11-19  /  模块命名为专业描述；“金刚区”为行业惯用称呼，并非强制标准。',19,C['muted'],1500)
 name=gid+'-'+title;c.save(name);BOARDS.append(dict(name=name,w=c.w,h=c.h,nodes=c.nodes))
REPORT += (O/'规范与总结.md').read_text().splitlines()
for code,label,url in SOURCES:REPORT.append(f'- [{code} {label}]({url})')
(O/'分析全文.md').write_text('\n'.join(REPORT))
(O/'分析数据.json').write_text(json.dumps(G,ensure_ascii=False,indent=2))
(O/'Figma原生导入插件'/'画布数据.json').write_text(json.dumps(BOARDS,ensure_ascii=False))
# 浏览器审阅稿：各SVG自包含，可缩放查看；本地文件不依赖网络。
links=''.join(f'<a href="SVG源文件/{b["name"]}.svg" target="_blank"><img src="PNG预览/{b["name"]}.png"><strong>{b["name"]}</strong></a>' for b in BOARDS)
(O/'打开查看.html').write_text('<!doctype html><meta charset="utf-8"><title>爱达健康｜竞品分析</title><style>body{margin:40px;background:#222;color:#fff;font:16px system-ui}h1{font-size:30px}main{display:grid;grid-template-columns:repeat(3,1fr);gap:24px}a{color:#fff;text-decoration:none;background:#333;padding:12px}img{width:100%;height:400px;object-fit:contain;object-position:top}strong{display:block;margin-top:15px}</style><h1>爱达健康 · 交互竞品分析</h1><p>6张原始拼图 · 24组优缺点分析 · 点击打开可缩放SVG原稿</p><main>'+links+'</main><p><a href="分析全文.md">分析全文与规范出处</a></p>')
# 总览
sheet=Image.new('RGB',(1260,1600),'#242424');d=ImageDraw.Draw(sheet);font=ImageFont.truetype(FONT,24)
for i,b in enumerate(BOARDS):
 im=Image.open(O/'PNG预览'/(b['name']+'.png'));im.thumbnail((390,690));x=24+i%3*416;y=24+i//3*790;sheet.paste(im,(x,y));d.text((x,y+704),b['name'],font=font,fill='white')
sheet.save(O/'6张分析总览.jpg')
print('boards',len(BOARDS),'notes',sum(len(g[3]) for g in G),'editable texts',sum(sum(n['t']=='text' for n in b['nodes']) for b in BOARDS))
