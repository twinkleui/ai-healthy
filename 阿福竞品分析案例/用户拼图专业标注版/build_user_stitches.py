import sys,json,base64,io,math,html,zipfile
from pathlib import Path
sys.path.insert(0,'/private/tmp/afu_v2/lib')
from PIL import Image,ImageDraw,ImageFont

OUT=Path('/Users/sijiayi/Desktop/作品集一资料/阿福竞品分析案例/用户拼图专业标注版')
META={x['index']:x for x in json.load(open('/Users/sijiayi/Desktop/作品集一资料/阿福竞品分析案例/用户拼图专业标注版/source-map.json'))}
OLD=Path('/Users/sijiayi/Desktop/作品集一资料/阿福竞品分析案例/完整更新版')
FONT='/System/Library/AssetsV2/com_apple_MobileAsset_Font8/86ba2c91f017a3749571a82f2c6d890ac7ffb2fb.asset/AssetData/PingFang.ttc'
BG='#2e2e2e';GREY='#5d5d5d';PILL='#848484';GREEN='#00ff00';WHITE='#ffffff'
# Rectangles and annotation anchors use original screenshot coordinates.
# Each band: start_y,end_y,label. Each note: rect,title,body.
cfg=json.load(open(OUT/'analysis-content.json'))
DATA=[(c['group'],c['title'],c['index'],None,c['bands'],c['notes']) for c in cfg]
ASSETS={};BOARDS=[]
_fonts={}
def wrap(s,size,width):
    import re
    key=round(size)
    if key not in _fonts:_fonts[key]=ImageFont.truetype(FONT,key)
    f=_fonts[key];lines=[]
    for para in s.split('\n'):
        cur=''
        tokens=re.findall(r'[A-Za-z0-9][A-Za-z0-9.×:—–-]*|[ \t]+|[^\x00-\x7F]|.',para)
        for token in tokens:
            if f.getlength(cur+token)>width and cur:
                lines.append(cur.rstrip());cur=token.lstrip()
            else:cur+=token
        lines.append(cur.rstrip())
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


# Appendix separates normative references from interface naming conventions.
es=[];rect(es,'背景',0,0,1678,1900,BG);rect(es,'标题灰色圆角底',130,900,480,215,PILL,radius=107.5);text(es,'页面名称','术语规范',155,952,430,80,WHITE,True,'center')
items=[
('术语：金刚区 / Quick Action Grid','聚合高频功能的快捷入口宫格，属于设计行业惯用称呼，不是WCAG的规范条款。健康数据展示应称Metric Cards。'),
('术语：Bottom Bar 的三种用途','Bottom Tab Bar用于全局导航；Bottom Action Bar用于提交、记录、解读等任务操作；Composer用于消息输入。'),
('R1｜Apple 触控建议','Apple UI Design Dos and Don’ts建议至少44×44pt的触控区域。截图经过缩放与拼接，不能直接据此判断真实热区。'),
('R2｜WCAG 2.2 SC 1.4.3','普通文字对比度参考至少4.5:1，大号文字3:1；条款含例外。此处作为可读性基准，未测量原始颜色，不作合规结论。'),
('R3｜WCAG 2.2 SC 1.4.1','颜色不应成为传递状态或含义的唯一方式，应结合文字、形状、图例或其他可感知线索。'),
('R4｜WCAG 2.2 SC 2.5.8','Web指针目标最低24×24 CSS px，含间距、等效控件等例外。CSS px与iOS pt不可混用；不能把这一数值直接当成本APP判定线。'),
('评价方法：截图观察与启发式初评','问题I01—I09按0—4严重度初评：1为表面问题，2为次要可用性问题。参考状态可见、识别优于记忆、错误预防、一致性等原则；未经用户测试。'),
('证据范围与作业范围','保留用户8张拼图的全部顺序。多页面或切换状态明确分段，不视为一张连续滚动页面；当前是单款产品案例，注册、实际授权等仍待补。')]
y=110
for head,body in items:
 rect(es,'规范条目',760,y,870,160,GREY,'#999999');text(es,'规范标题',head,780,y+14,830,20,GREEN,True);text(es,'规范说明',body,780,y+55,830,18,WHITE);y+=174
text(es,'来源1','Apple: https://developer.apple.com/design/tips/',760,1530,870,13,WHITE)
text(es,'来源2','W3C: https://www.w3.org/WAI/WCAG22/Understanding/contrast-minimum',760,1570,870,13,WHITE)
text(es,'来源3','W3C: https://www.w3.org/WAI/WCAG22/Understanding/use-of-color',760,1610,870,13,WHITE)
text(es,'来源4','W3C: https://www.w3.org/WAI/WCAG22/Understanding/target-size-minimum',760,1650,870,13,WHITE)
text(es,'核对日期','规范核对：2026.11.18｜截图评估，不构成完整无障碍合规审计。',760,1720,870,16,WHITE)
BOARDS.append({'name':'09｜参考附页｜术语与规范','group':'参考附页','title':'术语规范','w':1678,'h':1900,'elements':es,'sourceIndex':None,'merged':None})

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
(OUT/'阿福分析-8张用户拼图-专业标注源稿.svg').write_text(combined)
# Visual checks and a compact contact sheet from the exact same scene geometry.
thumbs=[]
for i,b in enumerate(BOARDS):
    im=render(b);im.thumbnail((550,950));thumbs.append(im)
    if i in [0,1,4,6,8]:render(b).save(OUT/(f'预览-{b["title"]}.png'))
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
(async()=>{const fs=await figma.listAvailableFontsAsync();const family=['PingFang SC','Noto Sans SC','Microsoft YaHei'].find(f=>fs.some(x=>x.fontName.family===f));if(!family)throw Error('需要可用中文字体');const regular=fs.find(x=>x.fontName.family===family&&x.fontName.style==='Regular')?.fontName||fs.find(x=>x.fontName.family===family).fontName;const bold=fs.find(x=>x.fontName.family===family&&/Bold|Semibold|Medium/.test(x.fontName.style))?.fontName||regular;await Promise.all([figma.loadFontAsync(regular),figma.loadFontAsync(bold)]);const page=figma.createPage();page.name='用户8张拼图 · 专业术语与规范标注';await figma.setCurrentPageAsync(page);const hashes={};for(const [k,a]of Object.entries(scene.assets))hashes[k]=figma.createImage(decode(a.base64)).hash;const roots=[];
for(let i=0;i<scene.boards.length;i++){const b=scene.boards[i];const f=figma.createFrame();page.appendChild(f);f.name=b.name;f.resize(b.w,b.h);f.x=scene.positions[i][0]+200;f.y=scene.positions[i][1]+200;f.fills=[];f.clipsContent=true;roots.push(f);
for(const e of b.elements){let n;if(e.type==='text'){n=figma.createText();f.appendChild(n);n.name=e.name;n.fontName=e.bold?bold:regular;n.characters=e.lines.join('\\n');n.fontSize=e.size;n.lineHeight={unit:'PERCENT',value:140};n.fills=[paint(e.color)];n.resize(e.w,Math.max(e.h,1));n.textAutoResize='HEIGHT';n.textAlignHorizontal=e.align==='center'?'CENTER':'LEFT';n.x=e.x;n.y=e.y;}
else if(e.type==='path'){n=figma.createVector();f.appendChild(n);n.name=e.name;const minX=Math.min(...e.points.map(p=>p[0])),minY=Math.min(...e.points.map(p=>p[1]));n.vectorPaths=[{windingRule:'NONE',data:'M '+e.points.map(p=>(p[0]-minX)+' '+(p[1]-minY)).join(' L ')}];n.x=minX;n.y=minY;n.fills=[];n.strokes=[paint(e.color)];n.strokeWeight=1.3;}
else {n=figma.createRectangle();f.appendChild(n);n.name=e.name;n.resize(e.w,e.h);n.x=e.x;n.y=e.y;if(e.type==='image')n.fills=[{type:'IMAGE',imageHash:hashes[e.asset],scaleMode:'FILL'}];else{n.fills=e.fill?[paint(e.fill,e.opacity)]:[];n.cornerRadius=e.radius;if(e.stroke){n.strokes=[paint(e.stroke)];n.strokeWeight=1;}}}}
}figma.viewport.scrollAndZoomIntoView([roots[0]]);figma.closePlugin();})().catch(e=>{figma.closePlugin(String(e));});'''
(OUT/'原生图层导入器'/'code.js').write_text(plugin.replace('SCENE',json.dumps(scene,ensure_ascii=False)))
(OUT/'原生图层导入器'/'manifest.json').write_text(json.dumps({'name':'阿福分析 · 用户拼图专业标注','id':'1784362050982717','api':'1.0.0','main':'code.js','editorType':['figma'],'documentAccess':'dynamic-page','networkAccess':{'allowedDomains':['none']}},ensure_ascii=False,indent=2))

readme="""# 阿福竞品分析｜用户8张拼图专业标注版

依据用户最新8张拼图制作：AI咨询、健康管理、健康详情、设备管理、就医服务、智能体广场、智能体详情、个人中心。原拼图顺序、重复导航和页面切换均完整保留，并在灰色分区中区分不同页面/状态。第9张为术语与规范对照附页。

## 格式与标注

参考购物案例的深灰背景、左侧大标题、灰色分区块、绿色框线与引线，以及绿色标题/白色说明。中英文术语包括Quick Action Grid（金刚区）、Metric Cards、Bottom Tab Bar、Bottom Action Bar、Composer、Modal Bottom Sheet、Category Tabs、Filter Chips等。

优点、问题与待测事项分开标注。I01—I09为基于截图的启发式初评，严重度1为表面问题、2为次要可用性问题，未经用户测试。

## Figma源稿

完整SVG包含全部9张画板，可拖入Figma；SVG源文件文件夹支持逐页导入。SVG文字可能被Figma转为轮廓。

需要真正可修改文字的原生图层时：在Figma桌面端的开发插件菜单导入“原生图层导入器/manifest.json”，运行“阿福分析 · 用户拼图专业标注”。它会在当前文件新增页面，生成真实文字、原始截图、灰色分区与绿色框线，不需要网络连接。

本包不冒充已导出的.fig文件；在线Figma链接和SVG源稿、原生导入器分别说明各自用途。

## 规范来源（2026.11.18核对）

- R1 Apple UI Design Dos and Don’ts：https://developer.apple.com/design/tips/
- R2 WCAG 2.2 SC 1.4.3：https://www.w3.org/WAI/WCAG22/Understanding/contrast-minimum
- R3 WCAG 2.2 SC 1.4.1：https://www.w3.org/WAI/WCAG22/Understanding/use-of-color
- R4 WCAG 2.2 SC 2.5.8：https://www.w3.org/WAI/WCAG22/Understanding/target-size-minimum

Apple的pt建议与Web的CSS px要求分别说明。截图不能核验实际热区、准确对比度、屏幕阅读器语义或动态反馈，因此不作完整无障碍合规结论。此案例属于6—8款竞品作业中的单款产品分析，未采集的注册、实际授权与部分功能结果仍需补充。
"""
(OUT/'使用说明.md').write_text(readme)
with zipfile.ZipFile(OUT/'阿福分析-用户拼图专业标注-源文件包.zip','w',zipfile.ZIP_DEFLATED) as z:
    for p in OUT.rglob('*'):
        if p.is_file() and p.suffix not in ['.zip','.py'] and p.name!='scene.json':z.write(p,p.relative_to(OUT))
print(json.dumps({'boards':len(BOARDS),'complete_svg_bytes':len(combined.encode()),'height':yy,'source_assets':len(ASSETS),'zip':str(OUT/'阿福分析-用户拼图专业标注-源文件包.zip')},ensure_ascii=False))
