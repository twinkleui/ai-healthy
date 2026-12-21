// Complete native Figma prototype wiring for the user's existing course document.
async function run(){
const low=figma.root.children.find(p=>p.name==='01｜低保真原型');const high=figma.root.children.find(p=>p.name==='04｜高保真改版');if(!low||!high)throw Error('请在本次AI问诊课程文件中运行');
await figma.loadFontAsync({family:'PingFang SC',style:'Regular'});await figma.loadFontAsync({family:'PingFang SC',style:'Medium'});
let changes=0,reports=[];
async function to(n,d,timeout){if(!n)throw Error('未找到交互目标');let action=d==='BACK'?{type:'BACK'}:{type:'NODE',destinationId:d.id,navigation:'NAVIGATE',transition:null,resetScrollPosition:false};await n.setReactionsAsync([{trigger:timeout?{type:'AFTER_TIMEOUT',timeout}:{type:'ON_CLICK'},actions:[action]}]);changes++}
function body(f){return f.children.find(n=>n.name==='正文滚动区域').children[0]}
function nav(f){return f.children.find(n=>n.type==='INSTANCE'&&n.name==='TopBar')}
function composer(f){return f.children.find(n=>n.type==='INSTANCE'&&n.name==='State=Empty')}
function allInstances(f,name){return f.findAll(n=>n.type==='INSTANCE'&&n.name===name)}
function setText(n,label,value){let k=Object.keys(n.componentProperties).find(k=>k.split('#')[0]===label);if(k)n.setProperties({[k]:value})}
for(const page of [low,high]){
await figma.setCurrentPageAsync(page);
const get=name=>{const n=page.children.find(n=>n.type==='FRAME'&&n.name===name);if(!n)throw Error('缺少画板 '+name);return n};
const home=get('01｜主界面'),filled=get('01a｜已输入'),sending=get('01b｜正在整理回答'),fail=get('01c｜发送失败'),answer=get('02｜回答－框架'),history=get('04｜历史记录'),results=get('05｜搜索－有结果'),zero=get('06｜搜索－无结果'),empty=get('04a｜首次空列表'),searchfail=get('06a｜搜索失败'),follow=get('追问｜已输入'),done=get('追问｜已追加');
const details=['03a｜已记录的信息','03b｜还可以补充的信息','03c｜如何描述得更清楚'].map(get);
const expanded=['03｜回答－展开','03｜还可以补充的信息－展开','03｜如何描述得更清楚－展开'].map(get);
const samples=[get('01d｜示例填入'),get('01e｜示例填入')];
let sampleA=page.children.find(n=>n.name==='02a｜示例1回答框架')||get('02a｜示例问题回答框架');sampleA.name='02a｜示例1回答框架';let sampleB=page.children.find(n=>n.name==='02b｜示例2回答框架');if(!sampleB){sampleB=sampleA.clone();sampleB.name='02b｜示例2回答框架';sampleB.x=1100;sampleB.y=5400;page.appendChild(sampleB)}
let sampleAnswers=[sampleA,sampleB];for(let i=0;i<2;i++){let q=body(sampleAnswers[i]).children.find(n=>n.name==='用户提问');let t=q.children.filter(n=>n.type==='TEXT').pop();t.characters=i===0?'如何整理我的不适描述？':'提问前可以准备哪些信息？';await to(nav(sampleAnswers[i]).children[0],samples[i]);for(let card of allInstances(sampleAnswers[i],'TopicCard'))await to(card,get('03｜通用信息整理详情'));await to(allInstances(samples[i],'Button')[0],sampleAnswers[i]);}
// Name-based mapping preserves the editable frame and component structure.
const input=allInstances(home,'TextArea')[0];await to(input,filled);const homeButtons=allInstances(home,'Button');await homeButtons[0].setReactionsAsync([]);await to(homeButtons[1],samples[0]);await to(homeButtons[2],samples[1]);
await to(allInstances(filled,'Button')[0],sending);await to(sending,answer,0.8);for(let b of allInstances(sending,'Button'))await b.setReactionsAsync([]);await to(allInstances(fail,'Button')[0],sending);
await to(nav(answer).children[0],filled);
for(let f of [home,filled,sending,fail,answer,...details,...expanded,...samples,...sampleAnswers,follow,done]){let n=nav(f);if(n&&n.children.length>=2&&n.children[n.children.length-1].type==='TEXT'&&n.children[n.children.length-1].characters==='历史记录')await to(n.children[n.children.length-1],history);}
let topics=allInstances(answer,'TopicCard');for(let i=0;i<topics.length;i++)await to(topics[i],details[i]);
for(let i=0;i<3;i++){for(let [f,d]of [[details[i],expanded[i]],[expanded[i],details[i]]]){await to(nav(f).children[0],answer);const sup=allInstances(f,'AnswerSection/Supplement')[0];await to(sup.children[2],d);const returnButton=body(f).children.filter(n=>n.type==='INSTANCE'&&n.name==='Button').pop();await to(returnButton,answer);const co=composer(f);if(co)await to(co.children[0],follow);}}
for(let f of [answer,done,...sampleAnswers]){let co=composer(f);if(co)await to(co.children[0],follow)}
const co=composer(follow);await to(co.children[1],done);await to(nav(follow).children[0],'BACK');await to(nav(done).children[0],answer);await to(body(done).children.filter(n=>n.type==='INSTANCE'&&n.name==='Button').pop(),answer);
for(let f of [history,results,zero,empty,searchfail]){await to(nav(f).children[0],'BACK');let search=allInstances(f,'SearchField')[0];await to(search,f===results?zero:results);if(search.children.length>1)await to(search.children[1],history)}
await to(allInstances(zero,'EmptyState')[0].children[2],history);await to(allInstances(empty,'EmptyState')[0].children[2],home);await to(allInstances(searchfail,'EmptyState')[0].children[2],results);
const titles=['头痛两天，需要补充哪些信息','头痛出现时间的记录','睡眠情况记录','咽喉不适的信息整理','皮肤不适的描述记录','体检报告提问记录'];
for(let f of [history,results]){let cards=allInstances(f,'HistoryCard');for(let i=0;i<cards.length;i++)await to(cards[i],get('历史详情｜'+titles[i]));}
for(let title of titles){let f=get('历史详情｜'+title);await to(nav(f).children[0],'BACK');await to(body(f).children.filter(n=>n.type==='INSTANCE'&&n.name==='Button').pop(),'BACK')}
const generic=get('03｜通用信息整理详情');await to(nav(generic).children[0],'BACK');await to(body(generic).children.filter(n=>n.type==='INSTANCE'&&n.name==='Button').pop(),'BACK');
page.flowStartingPoints=[{nodeId:home.id,name:'01 主流程｜点输入框→发送→主题卡片→展开收起'},{nodeId:history.id,name:'02 历史检索｜点搜索框→头痛→详情→返回'},{nodeId:results.id,name:'03 无结果恢复｜点搜索框→牙齿→清除'},{nodeId:fail.id,name:'04 发送失败｜保留问题→重试'},{nodeId:searchfail.id,name:'05 搜索失败｜保留关键词→重试'},{nodeId:empty.id,name:'06 首次空列表｜开始提问'}];
let frames=page.children.filter(n=>n.type==='FRAME'&&n.width===402&&n.height===874);let reactions=0,invalid=[];for(let f of frames){for(let n of [f,...f.findAll()])if('reactions'in n){for(let r of n.reactions){reactions++;for(let a of r.actions||[])if(a.type==='NODE'&&a.destinationId){let dest=await figma.getNodeByIdAsync(a.destinationId);if(!dest)invalid.push(n.id)}}}}
reports.push({page:page.name,frames:frames.length,reactions,invalid,home:home.id});
}
await figma.setCurrentPageAsync(low);const home=low.children.find(n=>n.name==='01｜主界面');figma.currentPage.selection=[home];figma.viewport.scrollAndZoomIntoView([home]);
figma.showUI('<meta charset="utf-8"><h2>原型交互已完善</h2><p>新增／更新 '+changes+' 个交互目标。点击右上角播放即可体验。输入与搜索为预设状态模拟。</p><textarea style="width:100%;height:230px">'+JSON.stringify(reports,null,2)+'</textarea><button onclick="parent.postMessage({pluginMessage:{type:\'close\'}},\'*\')">关闭并预览</button>',{width:640,height:390});figma.ui.onmessage=m=>{if(m.type==='close')figma.closePlugin()};
}
run().catch(e=>figma.showUI('<p>'+String(e).replace(/</g,'&lt;')+'</p>',{width:700,height:250}));
