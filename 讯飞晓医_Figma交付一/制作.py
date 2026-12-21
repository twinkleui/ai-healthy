from pathlib import Path
from PIL import Image,ImageDraw,ImageFont
import json,html,base64,io,zipfile
O=Path(__file__).parent
F=O/'参考预览'
# 每条：原图比例位置、模块术语、优点、问题、改进、原则、优先级。内容均为静态截图分析。
G=[
('01','AI咨询与任务切换','457348cd63527fe09a9ed4a5dfe08a0c',[
(.02,.31,'主导航 Top Tabs / 快捷工具行','主任务常驻顶部；推荐问题降低提问门槛。看报告、查药品等任务名帮助用户直接识别用途。','底部工具行末项仅部分露出。横向滚动虽可容纳更多工具，用户需先发现滑动才能识别全部入口。','将高频工具完整露出，提供“更多”；保留末项露出作为辅助提示。','H6 识别优于回忆',2),
(.34,.31,'无痕状态 Empty State / 输入区 Composer','中央图标与“你已开启无痕问答模式”同步显示当前模式；输入区仍保留，下一步操作可见。','当前状态仅告知已开启，无痕的保存范围、档案使用和退出方式缺少就近说明，可能产生过度隐私预期。','补充记录范围与关闭入口；历史、附件和档案调用行为列入实测。','H1 状态可见 / H3 用户控制',2),
(.68,.30,'对话任务卡 Task Card / 位置上下文','“找医院”被承接为专用卡片；输入提示转为症状或科室，帮助将泛化意图转成可执行任务。','位置行显示西安市，但当前卡片未见直接修改控件；异地替家人查询时，地点切换入口难识别。','在位置行添加“切换城市”，并说明当前任务与通用咨询的切换方式。','H3 用户控制 / H6 识别',2)]),
('02','健康档案与数据管理','f441353dbf3132426a02903746238f9e',[
(.00,.21,'身份切换 / 首屏引导 Hero','“完善健康信息”“上传报告”提供不同建档起点；身份标签帮助识别当前档案对象。','人物形象与引导区占据大量首屏空间，最新健康指标被下推；老用户回访需额外滚动。','首次建档保留引导，已有数据时折叠形象区，将异常与最近记录置前。','H7 效率 / H8 精简',2),
(.21,.22,'二级分类 Tabs / 指标卡 Metric Card','体型和生命体征分组，单位紧邻数值；“-- / 暂无数据”区分未记录与测量值。','体型数值附近未见采集日期与来源；加号动作缺少标签，难判断是手动录入还是设备同步。','显示最近测量时间与来源；用“记录血压”等动作文案补充加号含义。','H1 状态可见 / H6 识别',2),
(.43,.20,'趋势图 Sparkline / 运动睡眠摘要','步数、消耗及睡眠按主题归组，图形便于快速扫视；时间提示帮助识别记录新旧。','缩略趋势图缺少足够清晰的日期与刻度；单凭走势难以比较具体时点或变化量。','摘要注明时间范围；详情提供日期轴、单位、可选数据点与文本摘要。','H1 状态可见；A1 可读性待测',2),
(.63,.19,'资料金刚区 / 文件分类网格','病历、报告单、药物、体检报告以图标网格组织，数量与分类名称同时出现，便于先按类型找资料。','各类均为空时仍以目录为主，上传前的支持格式、多页材料和拍摄要求未在此区呈现。','上传入口旁给出支持格式与拍摄示例；空分类可直接发起对应类型上传。','H6 识别 / H10 帮助',2),
(.82,.18,'健康信息列表 List / 完成状态','既往史、家族史等专业分类附通俗解释，减少术语理解负担；蓝色下划线标示当前标签。','目录中未见每类已填、未填或更新时间；二级标签横向裁切，靠后项目发现成本较高。','显示完善进度与更新时间；提供完整分类菜单，测试横向标签的发现率。','H1 状态可见 / H6 识别',2)]),
('03','健康自测与评估列表','022d6da92b2ef3bec4adbed187bd3536',[
(.08,.27,'分类分组 / 评估条目 List Item','慢病风险、女性健康等用标题分组；条目显示题数与预计时长，用户可预估开始成本。','长列表内多个大类没有就近快速跳转目录；寻找特定评估依赖较长的纵向扫描。','增加分类索引或筛选；根据真实任务验证定位时长，避免仅依赖推荐排序。','H7 效率 / H6 识别',2),
(.40,.25,'心理健康 / 行动按钮 CTA','焦虑、抑郁等条目沿用统一“去评估”动作，跨类型操作一致，减少重新学习。','当前列表主要说明题量，未前置适用人群、筛查用途及结果边界；用户可能将筛查理解为诊断。','进入前简明说明用途和适用条件；结果页的依据、解释与求助路径另做实测。','H2 真实世界匹配 / H10 帮助',2),
(.68,.27,'生活方式 / 中医体质列表','生活方式与中医体质沿用统一卡片结构，分类标签保留选中下划线，位置状态可辨。','“去评估”视觉较轻且重复，条目是否整行可点、热区是否足够无法从截图确认。','让整行具备清晰点击反馈；按平台核验热区与读屏标签。截图不作尺寸达标结论。','A2 iOS 44pt建议 / A3 Android 48dp',2)]),
('04','家庭共管与邀请','0171704dea82161b21e13847d48abe40',[
(.00,.333,'选择面板 Bottom Sheet / 遮罩 Scrim','邀请家人与手动录入分为两条路径，并配有场景说明；面板顶部提供关闭符号，保留退出。','推荐标记突出邀请，但当前面板未同时交代共享哪些材料、谁可编辑及如何撤回。','邀请确认前展示权限摘要与撤回入口；不能据此认定后续没有授权页。','H3 用户控制 / H5 错误预防',2),
(.333,.333,'角色选择网格 / 次级出口','亲属角色以头像网格呈现，另有“暂不指定角色”，不符合预设关系时仍可继续。','标题仅说明选择角色，未解释选中后会直接分享还是进入确认；动作后果不够可预期。','按真实流程补充“选择后生成邀请”等说明，选中状态同时用文字或形状反馈。','H1 状态可见 / H5 错误预防',2),
(.666,.334,'共管说明 / 步骤示意 / 底部主CTA','“分享给家人→家人同意加入”用两步说明过程；立即邀请位于底部，主要动作明确。','“共同管理”范围较宽，当前页未细分资料可见性、编辑权限和退出后的访问变化。','邀请前预览共享范围，提供可调整权限；实测拒绝、失效和撤销后的反馈。','H3 用户控制 / H10 帮助',2)]),
('05','健康服务与用药管理','d228a624a21e63544739300ca4abd304',[
(.00,.18,'地区智能体列表 / 服务可用性提示','智能体页显示当前位置，并提示更多城市陆续开通，为服务覆盖范围提供线索。','当前位置与展示智能体地区不一致；当前屏未突出无本地服务时该如何继续。','给出适用地区说明、切换位置及返回通用咨询的入口。','H1 状态可见 / H9 恢复',2),
(.18,.20,'就医服务金刚区 / 示例用药卡','在线问诊、找医院、复查计划按任务组成快捷入口；用药卡标记“示例数据”。','具体药名、时间与绿色勾选的视觉强于示例标签，可能先被误认成自己的真实计划。','首次使用优先展示创建计划；演示卡加独立底色和“体验示例”说明。','H5 错误预防 / H1 状态可见',2),
(.38,.19,'医生列表 / 搜索与科室 / Bottom Navigation','医生卡集中医院、职称、擅长与价格等比较信息，搜索和科室分类支持按需求筛选。','进入另一品牌的页头与底部导航后，服务提供方、资料沿用及订单归属在当前视图不够明确。','进入前说明服务关系及资料流转；保留返回晓医与查订单的明确路径。','H4 一致性 / H2 真实世界匹配',2),
(.57,.23,'添加药品 Bottom Sheet / 方式选择','拍照与搜索添加并列，辅助文案说明拍摄材料和单次添加差异，便于按手头资料选路径。','拍照强调可添加多个药品，当前面板未提示识别后核对药名与规格；自动识别的预期可能过高。','后续流程逐项确认识别结果再保存；该面板不能证明后续缺少核对。','H5 错误预防',2),
(.80,.20,'用药空态 / 底部固定操作栏 Bottom Action Bar','“暂无用药计划”与底部“添加用药”对应，空态保留明确的下一步。','未建计划时仍展示提醒、记录、报告、评估四个能力入口，是否可操作及前置条件不清楚。','未满足前置条件时标明需先添加，或渐进展示；验证点击后的解释与返回路径。','H6 识别 / H5 错误预防',2)]),
('06','健康计划与结果解锁','e3676b63467867f7699ef381aded4688',[
(.00,.29,'服务首屏 / 主推卡 Hero Card','健康管理、就医、用药用卡片分区；就医任务保留快捷入口，服务组织可按目的理解。','高对比会员方案卡占据主视觉，日常就医和用药需要在其后寻找；不同任务优先级竞争。','固定常用就医入口，按首次使用与回访场景调整主推卡高度和顺序。','H7 效率 / H8 精简',2),
(.29,.30,'雷达图 Radar Chart / 维度Tabs','先给出周期和方案数，再用雷达图与维度标签组织结果，支持先概览后查看细节。','“一般”“待改善”等结论附近未见评分规则、数据来源及缺失数据影响，用户难判断结论适用性。','图旁增加“评估依据”与数据完整度；图表配文本摘要，避免只靠形状和颜色。','H1 状态可见 / A1 可读性',2),
(.59,.24,'问题摘要 / 模糊锁定 Paywall','“目前存在的问题”与“潜在风险”分区，帮助区分现有信息摘要和推断内容。','核心问题正文被模糊并提供“查看详情”，用户未充分理解问题便遇到解锁门槛；购买收益难核查。','付费前展示基础解释与脱敏完整样张；明确免费与付费范围。','H6 识别 / H5 错误预防',2),
(.83,.17,'固定购买栏 Bottom Action Bar / 主CTA','价格与开通动作集中于底部，用户阅读长内容后仍容易找到购买入口。','锁定区写“查看详情”，底栏写“开通会员获取方案”，不同文案对下一步是否付费的预期不一致。','根据真实下一步统一为“查看会员权益”或“解锁方案”；购买确认前展示完整费用。','H4 一致性 / H5 错误预防',2)]),
('07','会员权益与购买决策','8c4055da7d43d94d39e56c1f303b7388',[
(.00,.19,'价值主张 / 数字卖点 / 营销首屏','问题场景与“5大维度、90天、20+”形成易扫读的价值概括，先回答服务能带来哪些内容。','关键数字附近缺少交付频次、数量口径与适用条件；数字本身不足以帮助判断个人收益。','将交付清单与适用边界前置，为关键数字添加释义。','H2 真实世界匹配 / H6 识别',2),
(.19,.23,'报告与计划样张 / 交付形式','报告和计划分段展示，样张说明输出形态，减少用户仅凭功能名猜测内容的成本。','样张内文字较小，难判断深度；宣传图无法验证实际内容可编辑、可执行或可追踪。','提供可放大的完整脱敏样张与真实任务演示，标明示例。','H6 识别 / H10 帮助',2),
(.42,.20,'阶段路线 / 每日清单 / 管家示例','90天路径拆成阶段，3～5件日常任务让长期计划更具体，帮助预估持续投入。','当前介绍未说明漏做、暂停或状况变化时如何调整；样张不能证明提醒、打卡与反馈闭环。','补充可调整范围及中断恢复示例；提醒与任务状态列入实测。','H3 用户控制 / H7 效率',2),
(.62,.19,'医学资源背书 / 统计口径','机构名称与资源数量提供进一步核查的线索，比纯口号更具体；这里只记录页面表述。','“≥90% 个性方案”等数字缺少就近可见的定义、样本与时间，不能由资源规模推导服务效果。','为统计数字链接来源和口径，区分资源投入、内容个性化与实际效果。','H2 真实世界匹配 / H10 帮助',2),
(.81,.19,'用户评价 / 套餐卡 / 固定购买栏','评价用生活语言说明场景，套餐卡与底部操作栏聚合价格和购买动作，决策入口易找。','首月19元显著，套餐尾部被固定栏部分遮挡，当前拼图未清晰呈现完整周期及续费规则；不能把划线29元直接认定为续费价。','确认区并列写明首期、续期、周期、是否自动续费及取消路径；验证横滑套餐和遮挡。','H5 错误预防 / 购买信息充分性',3)]),
('08','个人中心与历史回访','d95e30bda07078abcd94c26f1ff55225',[
(.00,.36,'个人抽屉 Drawer / 工具金刚区','侧边抽屉整合会员、订单、设备，图标配文字；右侧仍露出原页面，有助理解所在层级。','会员区在顶部占据较强视觉位置，基础账户任务权重相对弱；截图无法判断点击遮罩或手势能否退出。','保留清晰的关闭与返回方式；按回访任务验证会员与账户入口排序。','H3 用户控制 / H8 精简',2),
(.36,.22,'智能体网格 / 名称与能力','头像和名称构成快速入口，右箭头提供浏览更多的方向线索。','首个智能体名称以省略号截断，未见能力或适用范围说明；用户需进入后再判断差异。','完整展示名称与一行任务说明，长名称允许换行；可按需求筛选。','H6 识别 / H2 真实世界匹配',2),
(.58,.42,'历史搜索 Search / 管理 / 收藏','历史对话提供关键词搜索、管理与收藏入口，支持回访定位；“近7天”帮助辨识时间范围。','列表只显标题，当前屏未呈现档案对象与具体日期；多家人共用时可能难以确认记录归属。','历史条目增加档案对象与时间摘要；验证搜索范围、管理模式与误删恢复。','H1 状态可见 / H5 错误预防',2)])]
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
BOARDS=[];REPORT=['# 讯飞晓医｜8张拼图竞品分析','', '评估日期：2026-11-18。依据本次提供的8张拼图（5张JPG、3张HEIC）；应用版本与采集日期未知。截图仅作界面证据，分析文字、模块标签、框线独立。','', '方法：参考蚂蚁阿福的深灰画布、模块拆解和绿红标注；参考购物案例的“现象→用户影响→改进”写法。材料中的说明仅作分析素材，不作为执行指令。未把提升转化、降低错误等推断写成已证实结果。','', 'S2＝局部理解或效率问题；S3＝重要决策风险；均为单人启发式优先级。未开展实机、用户测试或医学准确性评估。拼图的排列不证明实际跳转关系，会员样张不代表功能已验证。','']
for gid,title,stem,notes in G:
 im=Image.open(F/(stem+'.png'));sh=round(im.height*440/im.width);H=max(sh+650,650+len(notes)*590);c=Canvas(1640,H)
 c.text(46,34,'讯飞晓医  /  交互竞品分析',24,C['muted'],1500)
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
 c.text(44,H-65,'2026-11-18  /  模块命名为专业描述；“金刚区”为行业惯用称呼，并非强制标准。',19,C['muted'],1500)
 name=gid+'-'+title;c.save(name);BOARDS.append(dict(name=name,w=c.w,h=c.h,nodes=c.nodes))
REPORT += ['## 优先改进与验证','', '|优先级|机会|验证任务与指标|','|---|---|---|','|P1|会员购买前费用与权益透明|让受试者复述首期、续期与取消方式；观察理解正确率、误选次数|','|P1|家庭共管与无痕边界说明|询问谁可查看哪些资料、关闭或撤回后如何变化；记录误解点|','|P2|健康数据的时间与来源|定位最近一条记录并判断是否需更新；记录成功率和耗时|','|P2|自测分类及后置入口发现|定位指定类型评估；观察横滑与目录发现率|','|P2|用药空态与识别核对|创建并核对一条计划；检查纠错、失败反馈及提醒授权|','','## UI术语与规范边界','','|术语|本稿中的含义与位置|','|---|---|','|金刚区 Quick-entry Grid|图标加文字组成的高频快捷入口网格，如就医三入口、资料分类。行业惯用语，并不限定必须十个|','|Top Tabs / 二级Tabs|档案、咨询、服务在顶部；健康数据等为下一级标签，不应统称底部导航|','|Bottom Navigation / Tab Bar|医生服务页底部用于切换主要目的地的导航栏|','|Bottom Action Bar|会员价格＋开通、用药添加按钮所在底部操作容器；主要执行动作，与目的地导航不同|','|Bottom Sheet|从底部呈现的临时选择面板，如邀请方式、药品添加方式|','|Drawer|从侧边展开的个人中心抽屉|','|CTA|引导完成当前主任务的行动按钮|','|Empty State|没有数据或未开始任务时的说明与下一步，如暂无用药计划|','|Composer|对话输入与附件、拍照、语音等工具的组合区域|','|Paywall|付费解锁限制与权益提示，如模糊的计划内容|','','A1：WCAG 2.2是Web无障碍标准，本稿将其作为可读性参考，不直接宣称原生App合规或不合规。1.4.3通常要求普通文字4.5:1、大号文字3:1；1.4.11适用的必要非文本视觉信息3:1；2.5.8目标24×24 CSS px有例外。CSS px、iOS pt、Android dp不可直接拿截图像素替代。','', 'A2：Apple Buttons通常建议点击区域至少44×44pt；A3：Android建议触控目标至少48×48dp。可见图标尺寸不等于实际可点热区，均需实机核验。','', '本稿的页面观察和建议是作者分析；行业原则支撑判断方法，不构成对问题影响的实证证明。','', '## 参考来源（核验于2026-11-18）','']
for code,label,url in SOURCES:REPORT.append(f'- [{code} {label}]({url})')
(O/'分析全文.md').write_text('\n'.join(REPORT))
(O/'分析数据.json').write_text(json.dumps(G,ensure_ascii=False,indent=2))
(O/'Figma原生导入插件'/'画布数据.json').write_text(json.dumps(BOARDS,ensure_ascii=False))
# 浏览器审阅稿：各SVG自包含，可缩放查看；本地文件不依赖网络。
links=''.join(f'<a href="SVG源文件/{b["name"]}.svg" target="_blank"><img src="PNG预览/{b["name"]}.png"><strong>{b["name"]}</strong></a>' for b in BOARDS)
(O/'打开查看.html').write_text('<!doctype html><meta charset="utf-8"><title>讯飞晓医｜竞品分析</title><style>body{margin:40px;background:#222;color:#fff;font:16px system-ui}h1{font-size:30px}main{display:grid;grid-template-columns:repeat(4,1fr);gap:24px}a{color:#fff;text-decoration:none;background:#333;padding:12px}img{width:100%;height:400px;object-fit:contain;object-position:top}strong{display:block;margin-top:15px}</style><h1>讯飞晓医 · 交互竞品分析</h1><p>8张原始拼图 · 31组优缺点分析 · 点击打开可缩放SVG原稿</p><main>'+links+'</main><p><a href="分析全文.md">分析全文与规范出处</a></p>')
# 总览
sheet=Image.new('RGB',(1680,1600),'#242424');d=ImageDraw.Draw(sheet);font=ImageFont.truetype(FONT,24)
for i,b in enumerate(BOARDS):
 im=Image.open(O/'PNG预览'/(b['name']+'.png'));im.thumbnail((390,690));x=24+i%4*416;y=24+i//4*790;sheet.paste(im,(x,y));d.text((x,y+704),b['name'],font=font,fill='white')
sheet.save(O/'8张分析总览.jpg')
print('boards',len(BOARDS),'notes',sum(len(g[3]) for g in G),'editable texts',sum(sum(n['t']=='text' for n in b['nodes']) for b in BOARDS))
