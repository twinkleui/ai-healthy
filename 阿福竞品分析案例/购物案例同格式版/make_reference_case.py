import sys,json,base64,io,math,html,zipfile
from pathlib import Path
sys.path.insert(0,'/private/tmp/afu_v2/lib')
from PIL import Image,ImageDraw,ImageFont

OUT=Path('/Users/sijiayi/Desktop/作品集一资料/阿福竞品分析案例/购物案例同格式版')
META={x['index']:x for x in json.load(open('/private/tmp/afu_v2/manifest.json'))}
OLD=Path('/Users/sijiayi/Desktop/作品集一资料/阿福竞品分析案例/完整更新版')
FONT='/System/Library/AssetsV2/com_apple_MobileAsset_Font8/86ba2c91f017a3749571a82f2c6d890ac7ffb2fb.asset/AssetData/PingFang.ttc'
BG='#2e2e2e';GREY='#5d5d5d';PILL='#848484';GREEN='#00ff00';WHITE='#ffffff'
# Rectangles and annotation anchors use original screenshot coordinates.
# Each band: start_y,end_y,label. Each note: rect,title,body.
DATA=[
('01-阿福','AI咨询',15,None,[(0,460,'顶部导航区\nHeader Navigation'),(460,1800,'场景引导区\nScenario Guidance'),(1800,2800,'问题与回答区\nQuestion & Answer'),(2800,5600,'结构化回答区\nStructured Response'),(5600,8200,'追问表单区\nFollow-up Form'),(8200,10900,'会话菜单状态\nConversation Menu'),(10900,13642,'历史会话侧栏\nConversation History')],[([45,500,1230,1250],'场景引导','用具体睡眠场景引导用户表达问题。'),([55,3350,1210,1650],'结构化信息呈现','标题与表格帮助用户扫描长回答。'),([50,6400,1210,1700],'选项式追问','选项结合自由输入，降低表达负担。'),([925,8350,340,1000],'会话操作聚合','新建、扫码与分享集中在菜单中。'),([35,11100,1120,1600],'历史记录入口','侧栏按时间展示会话，方便再次查找。')]),
('02-健康','健康管理',None,'03-健康管理首页-分类拼接长图.jpg',[(0,470,'顶部导航与成员区\nNavigation & Members'),(470,1350,'健康概览与建议区\nHealth Overview'),(1350,1770,'活动 Banner 区'),(1770,2600,'步数与饮食卡片区\nDaily Metrics'),(2600,4290,'经期与生活记录区\nHealth Records'),(4290,5964,'活动与设备指标区\nActivity Metrics'),(5964,7600,'生理指标卡片区\nHealth Indicators'),(7600,7949,'底部导航区\nBottom Navigation')],[([55,480,1210,850],'概览优先','先汇总健康状态，再展开具体指标。'),([50,2600,1220,820],'记录结果回显','经期和体重卡片展示记录结果。'),([50,3500,1220,760],'空状态可优化','未启用指标占据较多浏览空间。'),([50,6000,1220,1450],'操作与状态对应','记录、授权、连接设备入口分别呈现。')]),
('02-健康','步数详情',18,None,[(120,430,'顶部导航与日期区\nDate Navigation'),(430,930,'当日指标与目标区\nDaily Goal'),(1020,2600,'历史趋势区\nHistorical Trend'),(2600,2830,'底部解读入口\nBottom Action')],[([40,430,1240,500],'目标进度可视化','同时展示当前步数、目标与剩余差距。'),([50,1350,1210,1100],'近期趋势展示','支持查看近期变化与平均水平。'),([1100,1750,210,600],'悬浮入口干扰','活动入口可能影响图表边缘的阅读。')]),
('02-健康','热量消耗',5,None,[(120,430,'顶部导航与日期区\nDate Navigation'),(430,930,'消耗与目标进度区\nCalorie Progress'),(1020,2600,'热量趋势区\nCalorie Trend'),(2600,2830,'底部解读入口\nBottom Action')],[([35,430,1250,500],'目标信息集中','消耗值、完成比例与目标差距同屏。'),([50,1350,1210,1100],'时间维度对比','趋势帮助用户理解近期变化。'),([40,2620,1240,180],'AI解读入口','入口可见，解读结果尚未采集。')]),
('02-健康','饮食管理',9,None,[(120,520,'导航与时间切换区\nDate Navigation'),(520,1030,'当日饮食状态区\nDiet Status'),(1030,1570,'评分明细区\nScore Details'),(1570,2020,'摄入建议区\nIntake Guidance'),(2020,2560,'饮食记录区\nDiet Records'),(2580,2830,'底部记录按钮\nBottom Action')],[([45,1040,1230,500],'评分信息分组','营养、结构与习惯分项呈现。'),([45,1600,1230,380],'建议依据需说明','未记录时仍展示建议值，应说明依据。'),([40,2610,1240,180],'明确行动入口','“记饮食”直接表达下一步操作。')]),
('02-健康','身材管理',27,None,[(120,440,'导航与成员区\nNavigation & Member'),(440,1370,'最近记录与指标区\nLatest Metrics'),(1410,2570,'核心指标与趋势区\nMetric Trend'),(2580,2830,'记录与解读操作区\nBottom Actions')],[([40,520,1240,790],'最近记录突出','数值、单位和记录时间集中展示。'),([40,1430,1240,1100],'多指标切换','体重、BMI等指标共用趋势区域。'),([40,2620,1240,180],'双行动入口','记录与AI解读并列，结果需继续验证。')]),
('02-健康','经期管理',2,None,[(120,430,'导航与预测摘要区\nPrediction Summary'),(430,1800,'周期日历区\nCycle Calendar'),(1800,2020,'日期图例区\nCalendar Legend'),(2020,2280,'状态记录区\nPeriod Record'),(2280,2820,'AI洞察与解读区\nAI Insight')],[([40,430,1240,1340],'日历状态区分','颜色与图例帮助理解不同日期状态。'),([40,2020,1240,260],'记录入口就近','在查看周期时提供状态记录操作。'),([40,2280,1240,500],'预测边界需明确','应持续区分真实记录与预测信息。')]),
('02-健康','添加家人',4,None,[(0,1760,'背景与遮罩区\nBackground Overlay'),(1760,1930,'标题与关闭区\nTitle & Close'),(1930,2110,'信息用途说明区\nInformation Notice'),(2110,2750,'添加方式选择区\nAdd Member Options')],[([35,1760,1250,180],'上下文保留','底部弹层保留原健康页面背景。'),([35,2110,1250,610],'两种添加路径','邀请与手动创建并列，选择清晰。'),([40,1930,1240,170],'权限关系待说明','后续应明确谁可填写和查看资料。')]),
('02-健康','设备管理',13,None,[(120,330,'顶部 Tab 导航区'),(350,820,'同步状态卡片区\nSync Status'),(820,1050,'帮助与应用管理区\nHelp & Management'),(1100,1950,'硬件设备接入区\nDevice Connections'),(1980,2600,'健康应用授权区\nApp Authorization'),(2610,2830,'底部导航区\nBottom Navigation')],[([40,350,1240,470],'同步状态可见','展示已同步状态、来源及更新时间。'),([40,1100,1240,830],'接入对象分组','硬件设备与健康应用分别归类。'),([40,1980,1240,600],'授权说明待补','需继续查看数据用途与实际授权过程。')]),
('02-健康','添加设备',11,None,[(120,450,'顶部导航区\nHeader Navigation'),(460,2620,'分类与接入列表区\nCategories & List'),(2620,2830,'扫码连接按钮\nScan Action')],[([10,480,360,1900],'左侧分类导航','按设备类型缩小接入对象范围。'),([380,470,920,1870],'应用状态差异','已连接应用显示管理入口。'),([40,2650,1240,170],'扫码快捷入口','实际扫码与连接反馈仍待采集。')]),
('02-健康','体脂秤类',14,None,[(120,450,'顶部导航区\nHeader Navigation'),(460,2620,'分类与设备列表区\nCategories & List'),(2620,2830,'扫码连接按钮\nScan Action')],[([10,480,360,1900],'当前分类可见','选中态标识正在浏览体脂秤。'),([380,480,920,550],'支持范围可解释','条目较少，可补充兼容性说明。'),([40,2650,1240,170],'统一连接操作','与应用分类共用扫码入口。')]),
('03-就医','就医服务',None,'10-就医服务首页-分类拼接长图.jpg',[(120,340,'顶部导航与就诊人区\nNavigation & Patient'),(350,1340,'医保服务与凭证区\nInsurance Service'),(1340,1710,'支付与保障入口区\nPayment & Insurance'),(1900,3310,'看病用药服务区\nMedical Services'),(3310,3563,'底部导航区\nBottom Navigation')],[([40,350,1240,1000],'凭证安全提醒','在使用情境中提示谨慎分享凭证。'),([40,1900,1240,1380],'服务任务聚合','挂号、问诊、报告解读等入口集中。'),([40,350,1240,990],'首屏优先级待验证','医保占较大空间，可验证常用任务入口。')]),
('03-就医','智能体广场',23,None,[(120,330,'顶部导航与城市区\nHeader Navigation'),(350,550,'智能体搜索区\nAgent Search'),(550,1150,'关注与最近使用区\nRecent Agents'),(1170,1430,'分类与筛选区\nCategory & Filter'),(1430,2600,'智能体列表区\nAgent List'),(2610,2830,'底部导航区\nBottom Navigation')],[([40,350,1240,780],'多种查找路径','搜索、最近使用与分类浏览并存。'),([40,1450,1240,680],'身份与能力呈现','标签与机构信息辅助识别对象。'),([60,990,330,150],'名称存在截断','相似对象较多时可能影响辨认。')]),
('03-就医','列表下滑',8,None,[(120,330,'顶部导航区\nHeader Navigation'),(350,610,'分类与筛选区\nCategory & Filter'),(620,2600,'智能体列表区\nAgent List'),(2610,2830,'底部导航区\nBottom Navigation')],[([20,350,1280,260],'分类入口保留','滚动后仍可见分类与筛选。'),([40,750,1240,1600],'卡片结构一致','身份、机构、能力与使用情况层级统一。'),([40,650,1240,1800],'滚动样本说明','中间条目未完整采集，与首屏分开展示。')]),
('03-就医','医院官方',7,None,[(120,330,'顶部导航区\nHeader Navigation'),(350,610,'分类与筛选区\nCategory & Filter'),(620,2600,'医院智能体列表区\nHospital Agent List'),(2610,2830,'底部导航区\nBottom Navigation')],[([20,350,1280,260],'分类与筛选联动','医院分类下提供本地医院等筛选。'),([40,650,1240,1500],'机构信息集中','医院名称、等级、简介与距离成组呈现。'),([40,650,1240,700],'服务范围待核对','进入详情确认院区及具体可办服务。')]),
('03-就医','卫健官方',26,None,[(120,330,'顶部导航区\nHeader Navigation'),(350,610,'智能体分类导航区\nCategory Tabs'),(620,2600,'卫健智能体列表区\nHealth Authority Agents'),(2610,2830,'底部导航区\nBottom Navigation')],[([20,350,1280,260],'分类状态清晰','当前选中卫健官方类别。'),([40,650,1240,1500],'地区与机构标识','地区标签与所属机构辅助识别。'),([40,650,1240,700],'适用范围待核对','进一步确认跨地区使用与授权要求。')]),
('03-就医','医保官方',10,None,[(120,330,'顶部导航区\nHeader Navigation'),(350,610,'智能体分类导航区\nCategory Tabs'),(620,2600,'医保智能体列表区\nInsurance Agent List'),(2610,2830,'底部导航区\nBottom Navigation')],[([20,350,1280,260],'按服务类型分类','医保相关对象集中在同一类别。'),([40,650,1240,1500],'能力说明辅助选择','介绍可用于初步判断服务用途。'),([40,650,1240,700],'地域差异待说明','政策与办事能力需核对适用地区。')]),
('03-就医','健康生活',16,None,[(120,330,'顶部导航区\nHeader Navigation'),(350,610,'智能体分类导航区\nCategory Tabs'),(620,2600,'健康生活智能体列表\nLifestyle Agent List'),(2610,2830,'底部导航区\nBottom Navigation')],[([20,350,1280,260],'生活场景归类','运动、心理等能力放入健康生活类。'),([40,650,1240,1500],'能力标签突出','用场景与提供方辅助区分对象。'),([40,650,1240,700],'能力边界待核对','标签不等于效果，需体验具体回答。')]),
('03-就医','医生AI分身',12,None,[(0,1050,'品牌头图与AI形象区\nHero Section'),(1050,1820,'身份与专业介绍区\nProfile & Expertise'),(1820,2210,'欢迎与示例问题区\nWelcome & Prompts'),(2210,2520,'快捷功能入口区\nQuick Actions'),(2520,2830,'问题输入区\nInput Area')],[([40,1050,1240,750],'身份与能力分层','团队、机构与专业介绍集中展示。'),([40,1820,1240,700],'示例帮助开始','问题示例与快捷入口降低起步负担。'),([40,1050,1240,500],'AI服务边界待说明','需确认AI回答与真人参与的区别。')]),
('03-就医','医院智能体',22,None,[(120,600,'导航与角色形象区\nHeader & Avatar'),(600,1160,'医院身份介绍区\nHospital Profile'),(1160,1510,'欢迎语区\nWelcome Message'),(1510,2020,'示例问题区\nSuggested Questions'),(2480,2660,'院内服务入口区\nHospital Services'),(2660,2830,'问题输入区\nInput Area')],[([40,1510,1240,500],'任务场景具体','停车、住院、报告查询示例贴近院内事务。'),([40,2480,1240,180],'服务快捷入口','挂号、缴费等操作与问答并列。'),([40,600,1240,560],'机构简介有截断','可优先突出适用院区和服务范围。')]),
('03-就医','卫健智能体',17,None,[(120,600,'导航与角色形象区\nHeader & Avatar'),(600,1090,'机构身份介绍区\nAuthority Profile'),(1090,1450,'欢迎语区\nWelcome Message'),(1450,2040,'服务授权引导区\nAuthorization Notice'),(2040,2470,'示例问题区\nSuggested Questions'),(2470,2660,'服务快捷入口区\nQuick Actions'),(2660,2830,'问题输入区\nInput Area')],[([40,1450,1240,590],'情境化授权入口','在服务页面内说明需要授权。'),([40,1450,1240,350],'授权信息可细化','应说明数据范围、用途及撤销方式。'),([40,2040,1240,760],'未授权能力待验证','示例与输入同时可见，需核对可用范围。')]),
('04-我的','个人中心',25,None,[(120,600,'用户信息区\nUser Profile'),(650,1050,'订单服务区\nOrder Services'),(1080,1710,'个人健康服务区\nHealth Services'),(1740,1930,'设置入口区\nSettings'),(1960,2470,'工具与支持区\nTools & Support'),(2520,2640,'品牌标识区\nBrand Signature'),(2650,2830,'底部导航区\nBottom Navigation')],[([40,650,1240,390],'订单入口聚合','按挂号、问诊和买药分类查找记录。'),([40,1080,1240,620],'健康服务成组','档案、药箱、家人和健康行动集中。'),([40,1960,1240,500],'工具入口需区分','个性化等名称可通过说明降低理解成本。')]),
('04-我的','我的订单',24,None,[(120,300,'顶部导航区\nHeader Navigation'),(300,480,'订单分类 Tab 区\nOrder Tabs'),(480,2560,'空状态说明区\nEmpty State'),(2560,2830,'页面底部留白区')],[([20,300,1280,180],'多类型统一归档','不同服务记录通过顶部Tab切换。'),([300,1450,720,650],'空状态有解释','说明暂无记录，并提供行动入口。'),([450,2000,500,270],'按钮指向可更明确','“去查看”可进一步说明目标服务。')])
]

ASSETS={};BOARDS=[]
def wrap(s,size,width):
    lines=[]
    for para in s.split('\n'):
        cur='';px=0
        for c in para:
            cw=size*(.55 if ord(c)<128 else 1)
            if px+cw>width and cur:lines.append(cur);cur='';px=0
            cur+=c;px+=cw
        lines.append(cur)
    return lines
def asset(path,key):
    im=Image.open(path).convert('RGB')
    # Two source pixels per displayed pixel keeps screenshot text legible.
    if im.width>660:im=im.resize((660,round(im.height*660/im.width)),Image.Resampling.LANCZOS)
    buf=io.BytesIO();im.save(buf,format='JPEG',quality=93)
    ASSETS[key]={'base64':base64.b64encode(buf.getvalue()).decode(),'w':im.width,'h':im.height}
    return im
def text(es,name,s,x,y,w,size=20,color=WHITE,bold=False,align='left'):
    ls=wrap(s,size,w);es.append({'type':'text','name':name,'text':s,'lines':ls,'x':x,'y':y,'w':w,'h':len(ls)*size*1.4,'size':size,'color':color,'bold':bold,'align':align})
def rect(es,name,x,y,w,h,fill=None,stroke=None,opacity=1,radius=0):es.append({'type':'rect','name':name,'x':x,'y':y,'w':w,'h':h,'fill':fill,'stroke':stroke,'opacity':opacity,'radius':radius})
def path(es,name,pts):es.append({'type':'path','name':name,'points':pts,'color':GREEN})
for n,(group,title,idx,merged,bands,notes) in enumerate(DATA,1):
    p=OLD/merged if merged else Path(META[idx]['path'])
    raw=Image.open(p);sw,sh=raw.size;scale=283/sw;ph=sh*scale
    H=max(1354,math.ceil(ph+240));Y=max(120,(H-ph)/2-40);X=1208
    es=[];rect(es,'背景',0,0,1678,H,BG)
    # Reference uses a large gray capsule and white page title on the left.
    cy=H*.57
    if n not in [1,2,12,13,14]:rect(es,'页面标题灰色圆角底',130,cy-107.5,480,215,PILL,radius=107.5)
    fs=min(80,430/max(len(title),1));text(es,'页面名称',title,155,cy-fs*.7,430,fs,WHITE,True,'center')
    key=f'a{n}';asset(p,key);es.append({'type':'image','name':'原始截图／分类拼接图','asset':key,'x':X,'y':Y,'w':283,'h':ph})
    for a,z,label in bands:
        a=max(0,min(a,sh));z=max(a,min(z,sh));h=(z-a)*scale
        if h<9:continue
        yy=Y+a*scale;rect(es,'分区｜'+label,937,yy,245,max(8,h-4),GREY,'#999999')
        size=20 if h>66 else 15
        if h<55:label=label.split('\n')[0]
        ls=wrap(label,size,225)
        while len(ls)*size*1.4>h-8 and size>9:
            size-=1;ls=wrap(label,size,225)
        th=len(ls)*size*1.4
        text(es,'分区文字',label,947,yy+(h-4-th)/2,225,size,WHITE,False,'center')
    occupied=[]
    for j,(box,head,body) in enumerate(notes):
        rx,ry,rw,rh=box;bx=X+rx*scale;by=Y+ry*scale;bw=rw*scale;bh=rh*scale
        rect(es,'绿色标注框｜'+head,bx,by,bw,bh,GREEN,GREEN,.13)
        # Match the reference: green title, white explanation, thin green leader.
        ny=max(30,min(by+bh*.25,H-160));ny=max(ny,occupied[-1]+150 if occupied else 30);ny=min(ny,H-145)
        occupied.append(ny);path(es,'绿色引线｜'+head,[[bx+bw,by+bh/2],[1503,ny+8]])
        text(es,'标注标题｜'+head,head,1510,ny,153,14,GREEN)
        hlen=len(wrap(head,14,153))*19.6
        text(es,'标注说明',body,1510,ny+hlen+5,153,13,WHITE)
    BOARDS.append({'name':f'{n:02d}｜{group}｜{title}','group':group,'title':title,'w':1678,'h':H,'elements':es,'sourceIndex':idx,'merged':merged})

def svg_board(b,defs=True):
    a=[f'<svg xmlns="http://www.w3.org/2000/svg" xmlns:xlink="http://www.w3.org/1999/xlink" width="{b["w"]}" height="{b["h"]}" viewBox="0 0 {b["w"]} {b["h"]}">']
    for e in b['elements']:
        name=html.escape(e['name'],quote=True)
        if e['type']=='rect':
            a.append(f'<rect id="{name}" x="{e["x"]:.2f}" y="{e["y"]:.2f}" width="{e["w"]:.2f}" height="{e["h"]:.2f}" rx="{e["radius"]}" fill="{e["fill"] or "none"}" fill-opacity="{e["opacity"]}" stroke="{e["stroke"] or "none"}" stroke-width="1"/>')
        elif e['type']=='image':
            im=ASSETS[e['asset']];a.append(f'<image id="{name}" x="{e["x"]}" y="{e["y"]}" width="{e["w"]}" height="{e["h"]}" xlink:href="data:image/jpeg;base64,{im["base64"]}"/>')
        elif e['type']=='text':
            x=e['x']+e['w']/2 if e['align']=='center' else e['x'];anchor='middle' if e['align']=='center' else 'start'
            a.append(f'<text id="{name}" font-family="PingFang SC,Noto Sans SC,sans-serif" font-size="{e["size"]}" font-weight="{700 if e["bold"] else 400}" fill="{e["color"]}" text-anchor="{anchor}">')
            for j,l in enumerate(e['lines']):a.append(f'<tspan x="{x}" y="{e["y"]+e["size"]+j*e["size"]*1.4}">{html.escape(l)}</tspan>')
            a.append('</text>')
        else:
            d='M '+' L '.join(f'{p[0]:.2f} {p[1]:.2f}' for p in e['points']);a.append(f'<path id="{name}" d="{d}" fill="none" stroke="{GREEN}" stroke-width="1.3"/>')
    a.append('</svg>');return ''.join(a)

def render(b,maxw=1678):
    im=Image.new('RGB',(b['w'],b['h']),BG);d=ImageDraw.Draw(im,'RGBA')
    for e in b['elements']:
        if e['type']=='rect':
            box=(e['x'],e['y'],e['x']+e['w'],e['y']+e['h']);fill=e['fill']
            if fill:fill=tuple(int(fill[i:i+2],16) for i in (1,3,5))+(round(e['opacity']*255),)
            d.rounded_rectangle(box,radius=e['radius'],fill=fill,outline=e['stroke'],width=1)
        elif e['type']=='image':
            pic=Image.open(io.BytesIO(base64.b64decode(ASSETS[e['asset']]['base64'])));pic=pic.resize((round(e['w']),round(e['h'])),Image.Resampling.LANCZOS);im.paste(pic,(round(e['x']),round(e['y'])));d=ImageDraw.Draw(im,'RGBA')
        elif e['type']=='path':d.line([tuple(p) for p in e['points']],fill=GREEN,width=2)
        else:
            f=ImageFont.truetype(FONT,round(e['size']))
            for j,l in enumerate(e['lines']):
                x=e['x']+e['w']/2 if e['align']=='center' else e['x'];anchor='mt' if e['align']=='center' else 'lt'
                d.text((x,e['y']+j*e['size']*1.4),l,font=f,fill=e['color'],anchor=anchor,stroke_width=1 if e['bold'] else 0)
    if im.width>maxw:im.resize((maxw,round(im.height*maxw/im.width))).save(OUT/(b['name'].replace('｜','-')+'-预览.png'))
    return im

allsvg=[];positions=[];yy=0;cols=3
for row in range(math.ceil(len(BOARDS)/cols)):
    bs=BOARDS[row*cols:(row+1)*cols];rh=max(b['h'] for b in bs)
    for j,b in enumerate(bs):
        x=j*1878;positions.append((x,yy));s=svg_board(b)
        (OUT/'SVG源文件'/(b['name'].replace('｜','-')+'.svg')).write_text(s)
        inner=s[s.index('>')+1:s.rindex('</svg>')]
        allsvg.append(f'<g id="{html.escape(b["name"],quote=True)}" transform="translate({x},{yy})">{inner}</g>')
    yy+=rh+220
combined=f'<svg xmlns="http://www.w3.org/2000/svg" xmlns:xlink="http://www.w3.org/1999/xlink" width="5434" height="{yy}"><rect width="5434" height="{yy}" fill="{BG}"/>'+''.join(allsvg)+'</svg>'
(OUT/'阿福分析-购物案例同格式-完整源稿.svg').write_text(combined)
# Visual checks and a compact contact sheet from the exact same scene geometry.
thumbs=[]
for i,b in enumerate(BOARDS):
    im=render(b);im.thumbnail((550,950));thumbs.append(im)
    if i in [0,1,21]:render(b).save(OUT/(f'预览-{b["title"]}.png'))
cw=1680;ch=math.ceil(len(thumbs)/3)*1020;contact=Image.new('RGB',(cw,ch),BG);cd=ImageDraw.Draw(contact)
for i,im in enumerate(thumbs):
    x=(i%3)*560;y=(i//3)*1020;contact.paste(im,(x,y+40));cd.text((x+12,y+8),BOARDS[i]['name'],font=ImageFont.truetype(FONT,18),fill='white')
contact.save(OUT/'全部页面总览.jpg',quality=90)
scene={'boards':BOARDS,'assets':ASSETS,'positions':positions}
(OUT/'scene.json').write_text(json.dumps(scene,ensure_ascii=False))

# Native Figma importer retains real TEXT layers, independent of SVG text handling.
plugin='''const scene=SCENE;
function rgb(h){return {r:parseInt(h.slice(1,3),16)/255,g:parseInt(h.slice(3,5),16)/255,b:parseInt(h.slice(5,7),16)/255};}
function paint(h,opacity=1){return {type:'SOLID',color:rgb(h),opacity};}
function decode(s){const chars='ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz0123456789+/';let v=0,bits=0,a=[];for(const c of s){const x=chars.indexOf(c);if(x<0)continue;v=(v<<6)|x;bits+=6;if(bits>=8){bits-=8;a.push((v>>bits)&255);}}return new Uint8Array(a);}
(async()=>{const fs=await figma.listAvailableFontsAsync();const family=['PingFang SC','Noto Sans SC','Microsoft YaHei'].find(f=>fs.some(x=>x.fontName.family===f));if(!family)throw Error('需要可用中文字体');const regular=fs.find(x=>x.fontName.family===family&&x.fontName.style==='Regular')?.fontName||fs.find(x=>x.fontName.family===family).fontName;const bold=fs.find(x=>x.fontName.family===family&&/Bold|Semibold|Medium/.test(x.fontName.style))?.fontName||regular;await Promise.all([figma.loadFontAsync(regular),figma.loadFontAsync(bold)]);const page=figma.createPage();page.name='购物案例同格式 · 四栏目分类';await figma.setCurrentPageAsync(page);const hashes={};for(const [k,a]of Object.entries(scene.assets))hashes[k]=figma.createImage(decode(a.base64)).hash;const roots=[];
for(let i=0;i<scene.boards.length;i++){const b=scene.boards[i];const f=figma.createFrame();page.appendChild(f);f.name=b.name;f.resize(b.w,b.h);f.x=scene.positions[i][0]+200;f.y=scene.positions[i][1]+200;f.fills=[];f.clipsContent=true;roots.push(f);
for(const e of b.elements){let n;if(e.type==='text'){n=figma.createText();f.appendChild(n);n.name=e.name;n.fontName=e.bold?bold:regular;n.characters=e.lines.join('\\n');n.fontSize=e.size;n.lineHeight={unit:'PERCENT',value:140};n.fills=[paint(e.color)];n.resize(e.w,Math.max(e.h,1));n.textAutoResize='HEIGHT';n.textAlignHorizontal=e.align==='center'?'CENTER':'LEFT';n.x=e.x;n.y=e.y;}
else if(e.type==='path'){n=figma.createVector();f.appendChild(n);n.name=e.name;n.vectorPaths=[{windingRule:'NONE',data:'M '+e.points.map(p=>p[0]+' '+p[1]).join(' L ')}];n.fills=[];n.strokes=[paint(e.color)];n.strokeWeight=1.3;}
else {n=figma.createRectangle();f.appendChild(n);n.name=e.name;n.resize(e.w,e.h);n.x=e.x;n.y=e.y;if(e.type==='image')n.fills=[{type:'IMAGE',imageHash:hashes[e.asset],scaleMode:'FILL'}];else{n.fills=e.fill?[paint(e.fill,e.opacity)]:[];n.cornerRadius=e.radius;if(e.stroke){n.strokes=[paint(e.stroke)];n.strokeWeight=1;}}}}
}figma.viewport.scrollAndZoomIntoView([roots[0]]);figma.closePlugin();})().catch(e=>{figma.closePlugin(String(e));});'''
(OUT/'原生图层导入器'/'code.js').write_text(plugin.replace('SCENE',json.dumps(scene,ensure_ascii=False)))
(OUT/'原生图层导入器'/'manifest.json').write_text(json.dumps({'name':'阿福分析 · 购物案例同格式','id':'afu-shopping-format-local','api':'1.0.0','main':'code.js','editorType':['figma'],'documentAccess':'dynamic-page','networkAccess':{'allowedDomains':['none']}},ensure_ascii=False,indent=2))

readme='''# 阿福分析｜购物案例同格式

23张页面画板，按阿福、健康、就医、我的归类，覆盖27张输入素材。

格式参考：深灰背景 #2E2E2E、灰色分区 #5D5D5D、左侧圆角标题底 #848484、荧光绿标注 #00FF00、白色说明文字。没有添加报告页眉、页脚、多色图例或额外装饰。

完整SVG包含所有画板，可以拖入Figma；“SVG源文件”内可逐页导入。SVG导入后的文字可能转为轮廓，取决于Figma的处理方式。

若需要真正可改文字的原生图层：在Figma桌面端的开发插件菜单导入“原生图层导入器/manifest.json”，运行“阿福分析 · 购物案例同格式”。它会在当前文件新增页面，生成真实文字、截图、分区块与绿色框线，保留已有页面。无需网络连接。

第一张已拼AI长图完整保留；健康管理与就医服务按同页截图拼接；其他详情、分类和交互状态分开展示。手机界面保留截图证据，没有重绘为APP组件。

此版本聚焦逐页拆解，未虚构注册、实际系统授权或未采集的任务结果。整份作业仍需补齐6—8款产品。
'''
(OUT/'使用说明.md').write_text(readme)
with zipfile.ZipFile(OUT/'阿福分析-购物案例同格式-源文件包.zip','w',zipfile.ZIP_DEFLATED) as z:
    for p in OUT.rglob('*'):
        if p.is_file() and p.suffix not in ['.zip','.py'] and p.name!='scene.json':z.write(p,p.relative_to(OUT))
print(json.dumps({'boards':len(BOARDS),'complete_svg_bytes':len(combined.encode()),'height':yy,'source_assets':len(ASSETS),'zip':str(OUT/'阿福分析-购物案例同格式-源文件包.zip')},ensure_ascii=False))
