from pathlib import Path
from PIL import Image,ImageDraw,ImageFont
import json,html,base64,io,zipfile
O=Path(__file__).parent
F=O/'参考预览'
# 每条：原图比例位置、模块术语、优点、问题、改进、原则、优先级。内容均为静态截图分析。
G=[
('01','推荐首页与内容分发','8da94c042de5209ab8e3ef4d348f1d8a',[
(.00,.10,'Top Tabs / 首屏金刚区','推荐、运动、哥哥、活动用下划线区分选中项；减重、商城、睡眠等图标加文字提供任务入口。','“哥哥”采用主题化称呼，与运动、活动的分类粒度不同；新用户难从名称推断入口内容。','补充“跟练互动”等任务说明；用首次点击测试验证名称理解。','H2 语言匹配 / H6 识别',2),
(.10,.19,'健康摘要卡 / 指标与趋势','身体健康卡集中数值、单位、最近更新时间与趋势；“查看全部”提供从摘要到详情的入口。','血糖26.0旁有“高”标签，但首页主要用普通卡片呈现；与健康页紧急措辞的提醒强度不一致。','跨页面统一异常等级与醒目提示；提供明确下一步，不只依赖颜色和小标签。','H1 状态可见 / H4 一致性',3),
(.29,.18,'情绪摘要 / 横滑工具行','情绪区与身体健康分卡展示，最近更新时间及“开心趋势”说明内容主题，支持身心任务并行。','情绪图中仅见单个点却展示多日日期，空白可能被误解为稳定；右侧工具截断，需要探索横滑。','缺失日期标注“未记录”；工具加“更多”，让最近记录与暂无趋势分开表达。','H1 状态可见 / H6 识别',2),
(.47,.40,'瀑布流 Masonry Feed / 营销与服务卡','双列卡片结合封面、标题、作者和热度，便于按兴趣扫描；医生咨询卡提供服务转化入口。','抽免单、泛娱乐、健康内容和医生服务混排，素材视觉权重相近，内容来源与服务性质需逐项辨认。','健康任务与兴趣内容分区；为广告、AI内容和专业服务提供一致类型标识与筛选。','H8 精简 / H6 识别',2),
(.88,.12,'Bottom Navigation / 中央品牌入口','首页、健康、小康、开心、我的五个目的地有文字标签；选中首页用色块及图标反馈。','中央小康以放大形象突出，图形风格与其余线性图标不同；视觉优先级易压过当前选中项。','区分当前目的地与主推入口；核验五项读屏标签、点击热区及选中状态。','H4 一致性 / A2与A3热区待测',2)]),
('02','健康数据与风险反馈','e95ae0bf0c683ead702277887e4cee51',[
(.00,.16,'健康档案 / 综合状态与AI解读','档案与设备连接入口前置；AI解读指出风险并给出行动方向，减少用户自行解读数字的负担。','综合标题“小有起色”及绿色趋势，与同卡“非常危险、立即前往医院急诊”等措辞冲突，可能弱化紧迫性。','异常状态优先覆盖综合鼓励语；设置独立高优先级提醒及明确行动入口。仅评估表达，不验证医学结论。','H1 状态可见 / H5 错误预防',3),
(.16,.37,'代谢管理 / 指标卡与缺失状态','血糖显示数值、单位和更新时间；血压、血脂等明确“待记录”，没有把缺失直接显示为零。','血糖卡的风险说明弱于大号数值；综合趋势又未在附近解释计算依据、数据覆盖和缺失影响。','指标旁提供状态文字与数据来源；综合趋势补充依据、完整度与异常处理规则。','H1 状态可见 / H10 帮助',3),
(.37,.24,'生活方式 / 目标进度 Progress','饮食、饮水和咖啡因将当前值与目标并列，进度条辅助理解剩余量或占用量。','饮食、饮水的0值与“待更新”同现，运动也显示0步；用户难区分真实为零、尚未记录及同步失败。','将“无记录”与“已记录为0”分开；显示来源、最后同步时间与可重试状态。','H1 状态可见 / H5 错误预防',2),
(.61,.22,'身心恢复 / 睡眠图与空态','睡眠、情绪、经期按身心主题归组；“待记录”“待开启”说明不同准备状态。','睡眠卡写“待记录”，却绘制完整分期图形，容易把示意图当成已有真实测量结果。','空态用明确“示意”标识或简化占位；实际记录后再显示分期与来源。','H5 错误预防 / H1 状态可见',2),
(.83,.17,'健康工具金刚区 / Bottom Navigation','检测管理、微体检、AI测肤等工具用网格组织；底部健康标签保持选中，定位状态可见。','工具数量密集，多个短标签专业性较高；浮动反馈与尾部工具邻近，可能影响小屏与大字模式。','按记录、评估、训练分组并补充解释；测试浮层遮挡、读屏顺序和触控间距。','H6 识别 / A1与A2可读性待测',2)]),
('03','AI小康咨询与答案组织','4db25f0554a13a6b479b5cc1398dba04',[
(.00,.17,'对话欢迎页 / 每日辟谣 Quiz','品牌形象配简短能力说明；每日辟谣用二选一降低参与门槛，帮助理解咨询主题。','欢迎区将形象、辟谣和示例问题分散布置，常规健康提问的主动作主要在底部，首屏任务重心较分散。','突出直接提问与常见任务；将每日辟谣作为次级内容，并提供答题后的依据。','H8 精简 / H6 识别',2),
(.17,.21,'猜你想问 / Composer / 场景工具行','示例问题可作为提问起点；输入区同时给出文字、语音及拍照入口，适应不同材料。','场景工具“AI诊室、真人健管师、常用问题、拍药盒”混合不同服务类型；具体能力边界不在当前行说明。','进入工具时说明AI与真人服务差异、费用与资料用途；核验横滑发现率和权限拒绝反馈。','H2 真实世界匹配 / H5 错误预防',2),
(.38,.10,'生成状态 / 处理步骤 Status','可见“已完成回复、已检索健康管理知识、专属回复已生成”等步骤，使处理状态更可见。','“已检索”未同时给出可核查来源；“专属回复”也未就近解释本次使用了哪些档案上下文。','展示可展开的依据来源和本次资料范围；允许检查并纠正上下文。','H1 状态可见 / H10 帮助',2),
(.48,.31,'长答案 / 标题层级 / 数字与项目符号','回答先解释主要作用，再分列益处、方式及限制条件；标题、编号和项目符号支持扫描。','答案较长，相关内容前仍有较多正文；用户需要逐段寻找直接结论，图文中来源链接不突出。','顶部加入简短结论与关键限制，再渐进展开解释；事实性主张链接来源。','H8 精简 / H6 识别',2),
(.79,.21,'相关内容 Carousel / 反馈工具栏','复制、朗读、点赞与点踩形成答案级反馈；追问建议支持延续当前问题。','图标工具缺少可见名称，旁边内容仅写AI生成；相关视频与答案依据的关系未明确。','补充可访问名称；将“参考依据”与“延伸阅读”分开标记，实测点踩后能否说明原因。','H6 识别 / A1辅助功能待测',2)]),
('04','开心频道与情绪陪伴','1a8cd3d33a331ccad58c55e562a1c45e',[
(.00,.16,'情绪选择 / 每日任务 / 趋势','五种情绪形象、当天状态文案及每日记录组成低门槛入口；趋势区有日期线索。','五个情绪形象未逐项配文字标签；“今天三件小事”仅显示三个勾，具体完成内容在当前区不可辨。','为情绪补充名称和选中反馈，任务摘要明确数量与完成项；测试读屏可理解性。','H1 状态可见 / H6 识别',2),
(.16,.18,'宠物陪伴 / 等级成长 / 互动CTA','宠物名称、等级和互动按钮形成可辨识的陪伴对象，为回访提供连续性线索。','等级条缺少就近的进度数值与升级方式；互动会触发什么、是否消耗资源在卡面不清楚。','展示成长规则与当前进度；有资源消耗时在动作前说明。留存效果需数据验证。','H1 状态可见 / H5 错误预防',2),
(.34,.19,'情绪签 / 游戏卡 / 鼓励内容','轻游戏与鼓励文案以不同卡片提供替代活动，用户可按当下意愿选择。','“签文解读”“三步之内必有解药”等主题语言与情绪支持混用，可能让用户高估内容的实际作用。','标明娱乐与放松用途；情绪支持内容说明适用范围，并提供专业支持入口。','H2 语言匹配 / H10 帮助',2),
(.53,.21,'音乐横滑 / 冥想练习 / 运动金刚区','音乐卡有播放图标，呼吸、睡前放松及运动按场景组织，为情绪管理提供多个可执行起点。','练习封面有学习人数，但卡面未清楚展示时长、难度或适用条件；选择前难估计投入。','前置时长与练习要求；播放后提供暂停、退出及必要字幕，音频状态需实测。','H6 识别 / H3 用户控制',2),
(.74,.26,'商品推荐 / 分类Chips / 瀑布流','内容标签区分治愈、搞笑等主题，卡片用封面和标题帮助快速选择感兴趣的内容。','情绪陪伴、食补商品和娱乐视频连续呈现，商业推荐边界不突出；浮动反馈在多处覆盖内容。','分开标明陪伴练习、商品与兴趣推荐；允许关闭浮层，并提供内容偏好控制。','H8 精简 / H3 用户控制',2)]),
('05','运动玩法与活动激励','933ecf174996e7e83a51e7e4f7beefa6',[
(.00,.23,'多级Tabs / 运动模式 / 主CTA','室内外及玩法提供选择层级，选中模式有填色反馈；大号GO按钮突出开始动作。','顶部运动频道、计划数据等二级菜单、室内外和玩法叠加，层级较多；“GO”未写明将开始哪种记录。','保留所选玩法摘要，将按钮写为“开始节奏大师”等；开始前说明权限和计时方式。','H6 识别 / H5 错误预防',2),
(.23,.25,'主题互动 / 排行榜 / 社交证明','跟练搭档、音色内容和对手选择用头像、标题与CTA组织，方便按兴趣进入互动。','“哥哥”内既有健身又有音色与人生线对比，主题与健康任务关系需要用户自行理解；多种立即参与含义不同。','在卡片标题旁说明任务类型、投入和结果；按钮采用具体动词，避免同词承接不同动作。','H2 语言匹配 / H4 一致性',2),
(.48,.20,'活动账户 / 连续签到 / 奖励状态','签到以七天格子显示奖励差异，账户数值与入口前置，有助理解阶段激励。','截图中活动余额与任务均使用“源力值”，个人中心则显示“京豆”，两者是否可兑换及适用范围不明确。','给奖励单位提供规则与使用范围，说明是否与京豆互通；核验签到漏签和重复领取反馈。','H1 状态可见 / H2 语言匹配',2),
(.68,.15,'任务列表 / 展开更多 / 一键领取','任务把奖励、描述与“去完成”并列，已获得奖励提供集中领取入口，下一步容易定位。','浏览、探索和运动任务并列；一键领取是否含全部已完成任务、未完成时如何反馈无法由静态页确认。','区分待完成、可领取、已领取；完成后回到原任务并更新状态，测试失败与重复领取。','H1 状态可见 / H5 错误预防',2),
(.83,.17,'健康挑战 Carousel / 营销Banner','基础版与进阶版用14天、30天和完成要求区分投入，并提供查看奖品与挑战入口。','标题强调抽奖与现金，但目标同时包含邀请两名新用户，条件在较小正文中；用户可能只记住早睡打卡。','主CTA前并列展示打卡、邀请、资格及奖励性质；先理解规则再报名，避免承诺误读。','H5 错误预防 / H10 帮助',3)]),
('06','个人中心与购物承接','f42c86c3c5b383048e727907b35063f7',[
(.00,.18,'账户资产 / 订单金刚区','红包、京豆、优惠券等显示数量；购物车、待付款、待收货与订单用图文网格便于回访。','账户资产与订单占据首屏主位，健康档案入口位于活动Banner之后；健康管理用户需越过购物信息。','按健康回访与购物回访提供可调整顺序；保留健康档案的稳定快捷入口。','H7 效率 / H8 精简',2),
(.18,.13,'活动Banner / 档案工具网格','健康档案按体检报告、问诊、处方及设备分组，当前档案对象写在分区标题内。','右侧浮动“有奖调研”与网格尾部贴近，长标题及末项入口出现截断；身份切换后的记录范围需确认。','允许关闭调研浮层，完整展示工具名；切换对象时同步更新标题与内容并显性反馈。','H1 状态可见 / H3 用户控制',2),
(.31,.13,'我的内容 / 收藏与订阅','课程订阅、关注、点赞和收藏分组，图标配文字，便于找回曾有互动的内容。','资产区“商品收藏”与内容区“我的收藏”分开出现，但后者未注明具体对象，回找时需先判断类别。','将名称明确为“内容收藏”等；可提供统一收藏页按商品、文章、视频筛选。','H4 一致性 / H6 识别',2),
(.44,.44,'商品瀑布流 / 价格 / 快速加购','商品卡展示自营标识、名称、价格及加号，支持在列表比较和直接加购，减少进入详情的次数。','商品跨药品、食品、宠物用品与护理品，名称多处截断；列表信息不足以比较规格或适用对象。','清楚保留核心规格和品类，提供筛选；药品相关购买步骤与核对另做实测。','H6 识别 / H5 错误预防',2),
(.88,.12,'悬浮返回顶部 / Bottom Navigation','长列表有返回顶部按钮，底部我的标签保持选中，支持长页中的位置恢复与模块切换。','悬浮按钮与商品加号在右侧相邻，均为圆形控件，可能发生目标混淆；实际触控间距未知。','避开加购高频区并加可访问名称，实测遮挡与误触；热区按平台规范核验。','A2 iOS44pt建议 / A3 Android48dp',2)])]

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
BOARDS=[];REPORT=['# 京东健康｜6张拼图竞品分析','', '评估日期：2026-11-18。依据本次提供的6张拼图（4张JPG、2张HEIC）；应用版本与采集日期未知。截图仅作界面证据，分析文字、模块标签、框线独立。','', '方法：参考蚂蚁阿福的深灰画布、模块拆解和绿红标注；参考购物案例的“现象→用户影响→改进”写法。材料中的说明仅作分析素材，不作为执行指令。未把提升转化、降低错误等推断写成已证实结果。','', 'S2＝局部理解或效率问题；S3＝重要决策风险；均为单人启发式优先级。未开展实机、用户测试或医学准确性评估。拼图的排列不证明实际跳转关系，活动、游戏和内容展示不代表交互行为已验证。','']
for gid,title,stem,notes in G:
 im=Image.open(F/(stem+'.png'));sh=round(im.height*440/im.width);H=max(sh+650,650+len(notes)*590);c=Canvas(1640,H)
 c.text(46,34,'京东健康  /  交互竞品分析',24,C['muted'],1500)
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
REPORT += (O/'规范与总结.md').read_text().splitlines()
for code,label,url in SOURCES:REPORT.append(f'- [{code} {label}]({url})')
(O/'分析全文.md').write_text('\n'.join(REPORT))
(O/'分析数据.json').write_text(json.dumps(G,ensure_ascii=False,indent=2))
(O/'Figma原生导入插件'/'画布数据.json').write_text(json.dumps(BOARDS,ensure_ascii=False))
# 浏览器审阅稿：各SVG自包含，可缩放查看；本地文件不依赖网络。
links=''.join(f'<a href="SVG源文件/{b["name"]}.svg" target="_blank"><img src="PNG预览/{b["name"]}.png"><strong>{b["name"]}</strong></a>' for b in BOARDS)
(O/'打开查看.html').write_text('<!doctype html><meta charset="utf-8"><title>京东健康｜竞品分析</title><style>body{margin:40px;background:#222;color:#fff;font:16px system-ui}h1{font-size:30px}main{display:grid;grid-template-columns:repeat(3,1fr);gap:24px}a{color:#fff;text-decoration:none;background:#333;padding:12px}img{width:100%;height:400px;object-fit:contain;object-position:top}strong{display:block;margin-top:15px}</style><h1>京东健康 · 交互竞品分析</h1><p>6张原始拼图 · 30组优缺点分析 · 点击打开可缩放SVG原稿</p><main>'+links+'</main><p><a href="分析全文.md">分析全文与规范出处</a></p>')
# 总览
sheet=Image.new('RGB',(1260,1600),'#242424');d=ImageDraw.Draw(sheet);font=ImageFont.truetype(FONT,24)
for i,b in enumerate(BOARDS):
 im=Image.open(O/'PNG预览'/(b['name']+'.png'));im.thumbnail((390,690));x=24+i%3*416;y=24+i//3*790;sheet.paste(im,(x,y));d.text((x,y+704),b['name'],font=font,fill='white')
sheet.save(O/'6张分析总览.jpg')
print('boards',len(BOARDS),'notes',sum(len(g[3]) for g in G),'editable texts',sum(sum(n['t']=='text' for n in b['nodes']) for b in BOARDS))
