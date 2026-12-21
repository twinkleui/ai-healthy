from pathlib import Path
from PIL import Image,ImageDraw,ImageFont
import json,html,base64,io,zipfile
O=Path(__file__).parent
F=O/'参考预览'
# 每条：原图比例位置、模块术语、优点、问题、改进、原则、优先级。内容均为静态截图分析。
G=[
('01','首页AI与服务架构','5473b446d9e38d9030875a5eb535b6bd',[
(.00,.09,'首页Hero / AI入口 / 服务卡','问病问药、找医生和丁香AI按任务提供入口；新人义诊、专家门诊与帮找医生用不同卡片组织，便于按目的开始。','同一首屏有AI、普通问诊、优惠与匹配推荐等多条路径，服务主体、是否付费及适用情境需用户自行判断。','在入口旁标明AI解释、人工咨询与匹配服务的差异和费用预期，提供按任务选择的简要指引。','H2 真实世界匹配 / H6 识别',2),
(.09,.165,'科室金刚区 / Banner / 科普推荐','常用科室用图标加文字组成网格，另有更多科室；日历、视频和示例问题用不同内容形式提供知识起点。','跟练、视频、问AI与问医生连续出现，多个模块各自主推动作；长首页任务层级容易被内容与营销分散。','将就医任务、日常知识与活动分区；回访用户优先看到未完成提问或订单入口，效果需任务测试。','H8 精简 / H7 效率',2),
(.255,.245,'AI欢迎页 / 示例问题 / Composer','三个示例问题降低输入门槛；问题气泡与答案分开排版，底部保留文字和语音输入，支持继续追问。','示例触发后答案强调给出“最适合”的当年建议，但本次可见回复主要在引导进一步提问；未就近展示具体依据与适用边界。','明确当前是信息收集还是最终答复，补充引用与局限；年份和来源口号不等于医学准确性证据。','H1 状态可见 / H10 帮助',2),
(.50,.11,'问医生服务页 / 搜索 / 免费导诊','搜索提示覆盖疾病、症状、医院与医生；不知道科室时有导诊线索，支持不同知识水平的查找方式。','实名认证、质控及7×24小时响应并列于搜索下方，当前区域未说明响应的具体含义；可能被理解为即时获得医生回复。','区分平台接入、医生响应和完成答复，进入服务前展示真实时效及限制。宣传语仅记作页面表述。','H2 真实世界匹配 / H5 错误预防',2),
(.61,.215,'科室目录 / 分组卡片 / 导诊浮层','常见科室网格后按内科、外科、其他分组，并配常见疾病举例，帮助将症状词与科室对应。','长目录主要依赖纵向滚动，跨大类查找需记忆当前位置；右侧免费导诊浮层多次与科室卡片靠近。','提供大类索引和科室搜索；浮层可关闭且不遮挡正文，测试大字模式与点击热区。','H6 识别 / H7 效率',2),
(.825,.13,'个人中心 / 订单金刚区 / 权益Banner','我的提问、处方和药品订单分成三个清晰入口；资产数量前置，便于回访找记录和查看权益。','省钱卡用“全年8折问”等利益点吸引点击，但本屏未说明医生范围、次数与使用限制；用户需进入后再判断适用性。','权益入口提供简短适用范围，购买前展示完整规则、期限及费用，避免只形成折扣印象。','H5 错误预防 / H10 帮助',2),
(.955,.045,'Bottom Navigation / 工具金刚区','首页、问AI、问医生、我的四个主要目的地配文字标签，当前项用填充背景与图标区分；设置和客服归入更多功能。','问AI与问医生是相邻目的地，但当前导航名称未说明建议与真人服务的区别；线性图标的可读性及实际热区需核验。','在首次使用和服务切换时解释主体与费用；保持选中状态可辨，并测试读屏名称与触控区域。','H4 一致性 / A2与A3热区待测',2)]),
('02','医生列表与购买前信息','3eaf84b81d29ee914d757bef8fc93103',[
(.00,.25,'搜索 / 新人促销Banner / 匹配CTA','疾病、症状、医生名均可作为搜索起点；另有先写问题自动匹配路径，减轻不认识医生时的选择负担。','新人9.9元义诊与“立即提问”同时占据首屏主位，两条路径的资格、医生范围和最终费用关系未就近解释。','入口旁明确低价资格、次数与服务范围；匹配路径在提交前说明收费和将由谁接诊。','H5 错误预防 / H6 识别',3),
(.25,.085,'科室Tabs / 排序与筛选','科室标签显示当前皮肤科，下方提供综合排序、地区和擅长等筛选维度，便于逐步缩小范围。','“综合排序”及“医生擅长”缺少就近解释，用户难判断推荐顺序与自身条件的关系；当前视图未展示已选条件摘要。','解释默认排序依据，选定筛选后显示条件与结果数；核验清除、组合筛选及空结果恢复。','H1 状态可见 / H6 识别',2),
(.335,.35,'医生卡 / 资质标签 / 服务统计','医生卡同时呈现医院、职称、科室、评分、月回答量、平均响应及价格，支持列表内比较；开方能力有文字标记。','擅长内容多处截断，评分又缺少样本量和统计区间解释；“平均响应”可能被误读为本次保证等待时长。','突出与当前症状相关的擅长，提供统计口径与预期时效说明；不要将评分等同治疗效果。','H2 真实世界匹配 / H10 帮助',2),
(.685,.315,'价格层级 / 稀缺提示 / 问医生CTA','现价与原价并列，问医生动作位于每张卡右侧，操作对象与费用位置较稳定，便于逐项比较。','新人折扣、仅剩名额和大号低价比服务范围更醒目，可能让用户先依据促销选择；本屏无法确认名额更新和价格条件。','购买确认前重复医生、服务形式、总价、回复范围与时效，明确优惠条件；稀缺信息应可核验。','H5 错误预防 / 购买信息充分性',3)]),
('03','导诊小助手与医生匹配','17e836d1f90cc9a1a68bcd14625cd7a4',[
(.00,.18,'对话欢迎 / 症状描述示例','欢迎语说明会推荐科室和医生，并给出发病时间及症状的描述示例，帮助用户组织信息。','“个人信息和想咨询的问题”较笼统，未在欢迎区列明最少需要哪些内容；用户只输入短症状后又被要求补资料。','提示症状、持续时间与患者对象等必要项，按需追问；提供紧急情况的清楚分流说明，医学规则需专业核验。','H6 识别 / H10 帮助',2),
(.18,.215,'对话内表单 / 性别与年龄单选','患者信息在对话内补充，无需明显跳出任务；选中项使用文字颜色和勾选共同反馈，当前填写状态可见。','年龄选项“≤14周岁”与“≤28天”存在包含关系；方框勾选又近似多选，选择规则和边界不够直观。','使用互斥且不重叠的年龄段，或输入出生日期；单选采用一致语义，实测能否同时选中及错误提示。','H5 错误预防 / H4 一致性',2),
(.395,.14,'推荐科室 / 结果摘要 / 患者上下文','提交后将性别和年龄显示为气泡，并给出推荐科室，用户可检查这次导诊使用的基本信息。','推荐科室后接的医生卡来自多个科室；当前结果区未解释这些差异与症状相关性，用户可能困惑该按哪个科室继续。','为推荐科室和每位医生补一行匹配理由，区分首选与备选；允许修正症状或患者信息。','H2 真实世界匹配 / H6 识别',2),
(.535,.30,'医生推荐 / 综合推荐与只看主任Tabs','推荐卡沿用医院、职称、擅长、价格与响应信息，支持从导诊直接进入服务；只看主任是显性筛选。','推荐依据主要靠“综合推荐”和职称过滤，当前页未显示为何适配本次症状；用户可能把职称或优惠当成适配性的替代。','先突出症状匹配、接诊人群和可用时段，再提供职称偏好；解释推荐与商业信息的关系。','H6 识别 / H5 错误预防',2),
(.835,.165,'推荐更多 / 结果反馈 / 转人工快捷操作','结果尾部提供更多医生和我要反馈，底部另有咨询其他问题、转人工，保留对自动结果不满意时的出口。','转人工的服务主体、等待与费用未在当前操作区说明；转接是否携带已填资料、能否返回原任务无法由截图确认。','转接前概述主体、费用和资料沿用范围，保留当前输入；反馈后明确受理状态和可继续的动作。','H3 用户控制 / H9 恢复待测',2)]),
('04','专科页面与组合筛选','3d87f916d86a31aaae2cadb256cd8a81',[
(.00,.20,'专科标题 / 搜索 / 快速筛选Chips','专科页标题明确对象，搜索覆盖疾病、症状、医院和医生；新人、价格、职称及医院级别提供快捷筛选。','多种筛选分布在下拉行和Chips两层，条件是否叠加及选中状态在当前图中不够清楚；可能重复设置或漏看条件。','统一展示已选条件与结果数，提供一键清空；实测跨层组合、返回保留和空结果。','H1 状态可见 / H6 识别',2),
(.20,.30,'皮肤科医生卡 / 图文电话视频价格','同一卡将图文、电话和视频的价格并列，支持进入详情前比较沟通形式；资质与开方能力用文字标签呈现。','同一按钮“问医生”承接多种服务形式，却未在卡面说明默认进入哪一类；用户可能按最低价形成整体费用印象。','点击后先确认形式、时长或追问次数、总价与回复安排，保留清晰的返回比较路径。','H5 错误预防 / H4 一致性',3),
(.50,.20,'儿科子分类金刚区 / 任务提示','小儿内科、儿童皮肤、儿保发育以分类卡展示，并用发热、湿疹等例子帮助判断方向；更多分类可继续探索。','分类卡的症状举例跨多个概念，当前没有患者年龄上下文；儿童不同年龄接诊范围需进入医生页再核对。','按实际业务支持患者年龄筛选或接诊范围提示，代问诊时持续显示对象；测试用户能否找到合适入口。','H2 真实世界匹配 / H5 错误预防',2),
(.70,.30,'列表一致性 / 擅长截断 / 统计信息','儿科与皮肤科保持相同卡片结构，用户跨专科比较时可以复用医院、职称、价格等阅读习惯。','擅长项和部分医院名称较长，截断后最有区分度的信息可能不可见；相近高评分又难体现实际差别。','优先展示与当前条件匹配的专长和接诊限制，完整信息可展开；统计口径与读屏顺序需核验。','H4 一致性 / H6 识别',2)]),
('05','健康日历与科普阅读','a9678c91a59248dd6c6f108437225ed0',[
(.00,.35,'日期卡 / 今日科普 / 来源线索','大号日期与一条主题组织今日内容，标题后有简短解释；分享和点赞动作位于内容之后，阅读顺序清楚。','正文提及历史警示，但当前卡未提供可点击的具体出处及更新日期；绝对化标题可能脱离正文边界被记住或转发。','给关键结论关联原始出处与更新信息，分享时保留必要解释；本分析不验证医学内容准确性。','H2 真实世界匹配 / H10 帮助',2),
(.35,.16,'桌面小组件引导 / 可关闭推广卡','小组件推广展示预览和“去添加”，帮助理解添加后可在桌面获得的内容形态；右上角提供关闭符号。','添加动作后的步骤和适用设备未在卡面说明；推广卡位于正文与推荐列表之间，可能中断继续阅读。','说明真实添加步骤与系统条件，关闭后记住偏好；将推广保持为次级内容，测试返回原阅读位置。','H3 用户控制 / H7 效率',2),
(.51,.40,'最热/最新 Tabs / 排名列表','推荐内容以短标题和点赞数支持快速扫描，最热与最新分开提供不同浏览目的，列表结构一致。','点赞数与排名紧邻医学科普标题，可能被当成可靠性的替代；当前列表未同时显示内容审核、出处或更新时间。','区分热度与专业依据，详情前置审核与来源信息；解释排序，不由点赞数推断内容准确。','H2 真实世界匹配 / H10 帮助',2),
(.91,.09,'近30天入口 / 分享与历史回访','查看近30天内容提供从今日卡片返回历史的明确入口，支持回看与持续阅读。','本屏未见按主题搜索或收藏当前卡的直接入口，重复查找某条知识主要依赖历史列表；跳转后状态保留待测。','提供主题检索或收藏，并保留日期与阅读位置；与个人中心收藏建立清晰关联。','H7 效率 / H6 识别',2)])]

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
BOARDS=[];REPORT=['# 丁香医生｜5张拼图竞品分析','', '评估日期：2026-11-19。依据本次提供的5张拼图（4张JPG、1张HEIC）；应用版本与采集日期未知。截图仅作界面证据，分析文字、模块标签、框线独立。','', '方法：参考蚂蚁阿福的深灰画布、模块拆解和绿红标注；参考购物案例的“现象→用户影响→改进”写法。材料中的说明仅作分析素材，不作为执行指令。未把提升转化、降低错误等推断写成已证实结果。','', 'S2＝局部理解或效率问题；S3＝重要决策风险；均为单人启发式优先级。未开展实机、用户测试或医学准确性评估。拼图的排列不证明实际跳转关系，导诊、医生与科普截图不代表完整问诊过程已验证。','']
for gid,title,stem,notes in G:
 im=Image.open(F/(stem+'.png'));sh=round(im.height*440/im.width);H=max(sh+650,650+len(notes)*590);c=Canvas(1640,H)
 c.text(46,34,'丁香医生  /  交互竞品分析',24,C['muted'],1500)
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
(O/'打开查看.html').write_text('<!doctype html><meta charset="utf-8"><title>丁香医生｜竞品分析</title><style>body{margin:40px;background:#222;color:#fff;font:16px system-ui}h1{font-size:30px}main{display:grid;grid-template-columns:repeat(3,1fr);gap:24px}a{color:#fff;text-decoration:none;background:#333;padding:12px}img{width:100%;height:400px;object-fit:contain;object-position:top}strong{display:block;margin-top:15px}</style><h1>丁香医生 · 交互竞品分析</h1><p>5张原始拼图 · 24组优缺点分析 · 点击打开可缩放SVG原稿</p><main>'+links+'</main><p><a href="分析全文.md">分析全文与规范出处</a></p>')
# 总览
sheet=Image.new('RGB',(1260,1600),'#242424');d=ImageDraw.Draw(sheet);font=ImageFont.truetype(FONT,24)
for i,b in enumerate(BOARDS):
 im=Image.open(O/'PNG预览'/(b['name']+'.png'));im.thumbnail((390,690));x=24+i%3*416;y=24+i//3*790;sheet.paste(im,(x,y));d.text((x,y+704),b['name'],font=font,fill='white')
sheet.save(O/'5张分析总览.jpg')
print('boards',len(BOARDS),'notes',sum(len(g[3]) for g in G),'editable texts',sum(sum(n['t']=='text' for n in b['nodes']) for b in BOARDS))
