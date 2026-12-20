from pathlib import Path
import json
p=Path(__file__).parent
data=(p/'画布数据.json').read_text()
code=r'''
function color(hex){return {r:parseInt(hex.slice(1,3),16)/255,g:parseInt(hex.slice(3,5),16)/255,b:parseInt(hex.slice(5,7),16)/255};}
function paint(hex){return [{type:'SOLID',color:color(hex)}];}
function decode(s){var abc='ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz0123456789+/',out=[],v=0,bits=0;for(var i=0;i<s.length;i++){var z=abc.indexOf(s[i]);if(z<0)continue;v=(v<<6)|z;bits+=6;if(bits>=8){bits-=8;out.push((v>>bits)&255);}}return new Uint8Array(out);}
async function run(){
 const fonts=await figma.listAvailableFontsAsync();
 const desired=['Heiti SC','PingFang SC','Noto Sans SC','Noto Sans CJK SC','Arial Unicode MS'];
 let font;
 for(const fam of desired){const f=fonts.find(x=>x.fontName.family===fam);if(f){font=f.fontName;break;}}
 if(!font)throw new Error('未找到中文字体，请安装或启用黑体/苹方后重试');
 await figma.loadFontAsync(font);
 const oldPages=figma.root.children.filter(p=>p.name==='百度文心｜5张分析 · 2026-11-19');
 const page=figma.createPage();page.name='百度文心｜5张分析 · 2026-11-19';
 await figma.setCurrentPageAsync(page);
 for(const p of oldPages)p.remove();
 const frames=[];
 for(let bi=0;bi<DATA.length;bi++){
  const b=DATA[bi],frame=figma.createFrame();frame.name=b.name;frame.resize(b.w,b.h);frame.x=bi*1840;frame.y=0;frame.fills=paint('#2d2d2d');page.appendChild(frame);frames.push(frame);
  for(const n of b.nodes){
   let el;
   if(n.t==='text'){
    el=figma.createText();el.fontName=font;el.fontSize=n.size;el.lineHeight={unit:'PERCENT',value:150};el.characters=n.txt;el.fills=paint(n.col);el.resize(n.w+4,Math.max(1,n.h));el.textAutoResize='HEIGHT';
   }else if(n.t==='rect'){
    el=figma.createRectangle();el.resize(n.w,n.h);el.fills=n.fill?paint(n.fill):[];el.strokes=n.stroke?paint(n.stroke):[];el.strokeWeight=n.sw;
   }else if(n.t==='image'){
    const image=figma.createImage(decode(n.b64));el=figma.createRectangle();el.resize(n.w,n.h);el.fills=[{type:'IMAGE',imageHash:image.hash,scaleMode:'FIT'}];
   }else if(n.t==='line'){
    el=figma.createVector();el.vectorPaths=[{windingRule:'NONE',data:n.pts.map((q,i)=>(i?'L':'M')+' '+q[0]+' '+q[1]).join(' ')}];el.fills=[];el.strokes=paint(n.col);el.strokeWeight=2;el.name=n.name;frame.appendChild(el);continue;
   }
   frame.appendChild(el);el.name=n.name;el.x=n.x;el.y=n.y;
  }
 }
 figma.currentPage.selection=frames;figma.viewport.scrollAndZoomIntoView(frames);
 figma.closePlugin('完成：5张分析板，24组优缺点，原生文字与截图独立分层。');
}
run().catch(e=>{console.error(e);figma.showUI('<p>导入错误：'+String(e.message)+'</p>',{width:600,height:200});figma.notify('导入未完成：'+e.message,{error:true,timeout:10000});});
'''
(p/'code.js').write_text('const DATA='+data+';\n'+code)
(p/'manifest.json').write_text(json.dumps({'name':'百度文心｜5张竞品分析导入','id':'baiduwenxin-competitive-analysis-local-20261119','api':'1.0.0','main':'code.js','editorType':['figma'],'documentAccess':'dynamic-page','networkAccess':{'allowedDomains':['none']}},ensure_ascii=False,indent=2))
print('plugin bytes', (p/'code.js').stat().st_size)
