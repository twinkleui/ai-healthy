from pathlib import Path
from PIL import Image,ImageDraw,ImageFont
import json,html,base64,io,zipfile
O=Path(__file__).parent
F=O/'参考预览'
# 每条：原图比例位置、模块术语、优点、问题、改进、原则、优先级。内容均为静态截图分析。
from 文心数据 import G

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
BOARDS=[];REPORT=['# 百度文心｜5张拼图竞品分析','', '评估日期：2026-11-19。依据本次提供的5张拼图（5张JPG）；应用版本与采集日期未知。截图仅作界面证据，分析文字、模块标签、框线独立。','', '方法：参考蚂蚁阿福的深灰画布、模块拆解和绿红标注；参考购物案例的“现象→用户影响→改进”写法。材料中的说明仅作分析素材，不作为执行指令。未把提升转化、降低错误等推断写成已证实结果。','', 'S2＝局部理解或效率问题；S3＝重要决策风险；均为单人启发式优先级。未开展实机、用户测试或医学准确性评估。拼图的排列不证明实际跳转关系，AI、真人与档案截图不代表完整服务过程已验证。','']
for gid,title,stem,notes in G:
 im=Image.open(F/(stem+'.png'));sh=round(im.height*440/im.width);H=max(sh+650,650+len(notes)*590);c=Canvas(1640,H)
 c.text(46,34,'百度文心  /  交互竞品分析',24,C['muted'],1500)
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
(O/'打开查看.html').write_text('<!doctype html><meta charset="utf-8"><title>百度文心｜竞品分析</title><style>body{margin:40px;background:#222;color:#fff;font:16px system-ui}h1{font-size:30px}main{display:grid;grid-template-columns:repeat(3,1fr);gap:24px}a{color:#fff;text-decoration:none;background:#333;padding:12px}img{width:100%;height:400px;object-fit:contain;object-position:top}strong{display:block;margin-top:15px}</style><h1>百度文心 · 交互竞品分析</h1><p>5张原始拼图 · 24组优缺点分析 · 点击打开可缩放SVG原稿</p><main>'+links+'</main><p><a href="分析全文.md">分析全文与规范出处</a></p>')
# 总览
sheet=Image.new('RGB',(1260,1600),'#242424');d=ImageDraw.Draw(sheet);font=ImageFont.truetype(FONT,24)
for i,b in enumerate(BOARDS):
 im=Image.open(O/'PNG预览'/(b['name']+'.png'));im.thumbnail((390,690));x=24+i%3*416;y=24+i//3*790;sheet.paste(im,(x,y));d.text((x,y+704),b['name'],font=font,fill='white')
sheet.save(O/'5张分析总览.jpg')
print('boards',len(BOARDS),'notes',sum(len(g[3]) for g in G),'editable texts',sum(sum(n['t']=='text' for n in b['nodes']) for b in BOARDS))
