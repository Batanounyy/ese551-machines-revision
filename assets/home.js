'use strict';
// home: today's plan, the calendar strip, drag and drop, subjects
let shown=DATES.find(d=>d>=DAY())??DATES.at(-1),drag=null;
const root=$('.planner'),span=(a,b)=>{const x=at(a),y=at(b);return `${x.slice(-2)===y.slice(-2)?x.slice(0,-3):x} to ${y}`};
function sesRow(id,o,f,T,date){
 const[c,title,,pages,names]=SES[id],on=f.has(id),run=store.get('run',null)?.id===id,t=T?.[id],past=date<DAY();
 const cb=h('input',{type:'checkbox',id:'c'+id,checked:on,'aria-label':'Done: '+title,onchange:e=>tick(id,e.target.checked)});
 const log=store.get('log',[]).filter(x=>x[5]===id),when=on&&log.length?`${span(log[0][0],log.at(-1)[1])}, ${hm(spent(id))}`:t?span(...t):hm(need(id))+(spent(id)?' left':'');
 return h('li',{class:`ses ${c}${on?' on':''}${run?' run':''}`,'data-id':id},cb,
  h('div',{class:'sb'},h('label',{for:'c'+id},title),h('small',{},h('b',{},SHORT[c]),' ',when),h('span',{class:'lk'},pages.map((p,i)=>h('a',{href:`${c}.html#${p}`},names[i])))),
  on?'':run?h('button',{type:'button',class:'go',onclick:focusView},'Clock'):h('button',{type:'button',class:'go',onclick:()=>startSession(id),'aria-label':'Start '+title},ico('play'),'Start'),
  on?'':h('button',{type:'button',class:'grip','aria-label':`Move ${title}. Drag it, press it to pick a day, or use the arrow keys`,onpointerdown:e=>grab(e,id),onclick:()=>pick(id),onkeydown:e=>{const k={ArrowUp:-1,ArrowDown:1}[e.key];if(!k)return;e.preventDefault();const l=o[date],i=l.indexOf(id),j=i+k;if(j<0||j>=l.length)return;move(id,date,k<0?l[j]:l[j+1]??null,true);$(`[data-id="${id}"] .grip`)?.focus()}},ico('grip')))}
function render(){
 if(drag)return;const o=days(),f=fin(),today=DAY(),ids=o[shown]??[],isNow=shown===today,T=isNow?times(o[today]):null,r=store.get('run',null),L=late();
 // calendar
 const strip=h('ol',{class:'cal','aria-label':'Days'},DATES.map((d,i)=>{const ex=ORDER.find(c=>PLAN.exams[c]===d),open=o[d].filter(x=>!f.has(x)),n=NOON(d);
  return h('li',{style:i?null:`--col:${(n.getDay()+1)%7+1}`,class:d<today?'past':null},h('button',{type:'button',class:`dy${d===today?' now':''}${ex?' ex '+ex:''}`,'data-date':d,'aria-pressed':String(d===shown),'aria-label':`${dayName(d)}, ${open.length} sessions left${ex?', '+NAMES[ex]+' exam':''}`,onclick:()=>{shown=d;render();$(`.dy[data-date="${d}"]`).focus()}},
   h('small',{},n.toLocaleDateString('en-GB',{weekday:'short'})),h('b',{},String(n.getDate())),ex?h('em',{},'Exam'):h('span',{class:'dots'},o[d].map(x=>h('i',{class:SES[x][0]+(f.has(x)?' f':'')})))))}));
 // the day
 const open=ids.filter(i=>!f.has(i)),ex=ORDER.find(c=>PLAN.exams[c]===shown),mins=open.reduce((n,i)=>n+need(i),0);
 const sum=shown<today?`${ids.length-open.length} of ${ids.length} done`:!ids.length?'Nothing planned':!open.length?'All done. Well done!':isNow?`${ids.length-open.length} of ${ids.length} done. Start now and you finish at about ${at(T.end)}.`:`${open.length} session${open.length>1?'s':''}, ${hm(mins)}`;
 const tooLate=isNow&&open.length&&DAY(new Date(T.end))!==today;
 const list=h('ul',{class:'list'},ids.map(i=>sesRow(i,o,f,T,shown)));
 const day=h('div',{class:'dayv'},h('header',{},h('h2',{},isNow?'Today':dayName(shown)),h('p',{role:'status'},sum),tooLate?h('p',{class:'warnp'},'This goes past midnight. Move a session to another day.'):''),
  ex?h('p',{class:'exam '+ex},h('b',{},NAMES[ex]+' final exam'),' 8:45 to 11:45 am. Read only the ',h('a',{href:ex+'.html#rules'},'revision sheet'),' in the morning.'):'',list,
  INFO[shown]?.[3]&&shown>=today?h('p',{class:'arl',dir:'rtl',lang:'ar'},INFO[shown][3]):'',h('p',{class:'hint'},'Drag the dots to another day or place, or press them to pick a day.'));
 // next thing
 const nx=(o[today]??[]).find(i=>!f.has(i))??DATES.filter(d=>d>today).flatMap(d=>o[d]).find(i=>!f.has(i));
 const next=r?h('section',{class:'nextup '+r.c},h('div',{},h('p',{},'You are studying'),h('h1',{},r.t)),h('button',{type:'button',class:'big',onclick:focusView},'Open the clock')):nx?h('section',{class:'nextup '+SES[nx][0]},h('div',{},h('p',{},`Next, ${NAMES[SES[nx][0]]}`),h('h1',{},SES[nx][1]),h('p',{},`About ${hm(need(nx))}. The clock starts when you press Start.`)),h('button',{type:'button',class:'big',onclick:()=>startSession(nx)},ico('play'),'Start')):h('section',{class:'nextup'},h('div',{},h('h1',{},ORDER.every(c=>left(PLAN.exams[c])<0)?'All four exams are finished. Well done!':'The whole plan is done. Play a game or solve a final again.')));
 const missed=L.length?h('section',{class:'late'},h('div',{},h('h2',{},`${L.length} session${L.length>1?'s':''} left from earlier days`),h('p',{},L.slice(0,3).map(i=>SES[i][1]).join(', ')+(L.length>3?' and more':''))),h('button',{type:'button',class:'big',onclick:repair},'Fix my plan')):'';
 const st=streak(),p=total(),lv=levelOf(p),stat=h('ul',{class:'stats'},[[hm(store.get('log',[]).filter(x=>DAY(new Date(x[1]))===today).reduce((n,x)=>n+x[2],0)),'studied today'],[`${st} day${st===1?'':'s'}`,'in a row'],[`Level ${lv.l}`,`${p} points`]].map(([a,b])=>h('li',{},h('b',{},a),h('span',{},b))));
 const y=$('.cal',root)?.scrollLeft;root.replaceChildren(next,stat,missed,h('div',{class:'board'},h('section',{class:'calw','aria-label':'Calendar'},strip),day));
 if(y===undefined){const n=$('.dy[aria-pressed=true]');strip.scrollLeft=n.parentNode.offsetLeft-strip.offsetLeft-60}else strip.scrollLeft=y;
 for(const s of $$('.subject')){const c=s.dataset.c,n=store.get(c+':done',[]).length,all=Object.keys(SES).filter(i=>SES[i][0]===c),dn=all.filter(i=>f.has(i)).length;$('progress',s).value=dn/all.length;$('.pt',s).textContent=`${dn} of ${all.length} sessions, ${n} of ${s.dataset.n} pages`;$('.dn',s).textContent=left(PLAN.exams[c])<0?'Finished':`Exam ${inDays(left(PLAN.exams[c]))}`}}
// drag with a finger or a mouse: drop on a day, or between two sessions
function grab(e,id){if(e.button)return;const g=e.currentTarget,row=g.closest('.ses'),x0=e.clientX,y0=e.clientY;let ghost=null,to=null;g.setPointerCapture(e.pointerId);
 const mv=v=>{if(!ghost){if(Math.hypot(v.clientX-x0,v.clientY-y0)<8)return;drag=id;ghost=h('div',{class:'ghostrow '+SES[id][0]},SES[id][1]);document.body.append(ghost);row.classList.add('lift')}
  ghost.style.transform=`translate(${v.clientX}px,${v.clientY}px)`;const s=$('.cal'),q=s.getBoundingClientRect();if(v.clientY>q.top-20&&v.clientY<q.bottom+20){if(v.clientX>innerWidth-50)s.scrollLeft+=14;if(v.clientX<50)s.scrollLeft-=14}
  $$('.over').forEach(x=>x.classList.remove('over'));to=null;const el=document.elementFromPoint(v.clientX,v.clientY),d=el?.closest('.dy'),l=el?.closest('.ses');
  if(!el?.closest('.calw')){if(v.clientY<120&&v.clientY<y0)scrollBy(0,-12);else if(v.clientY>innerHeight-130&&v.clientY>y0)scrollBy(0,12)}
  if(d){d.classList.add('over');to=[d.dataset.date,null]}else if(l&&l!==row){const b=l.getBoundingClientRect(),after=v.clientY>b.top+b.height/2,n=after?l.nextElementSibling:l;l.classList.add('over');l.classList.toggle('af',after);to=[shown,n?.dataset.id??null]}};
 const end=v=>{g.removeEventListener('pointermove',mv);g.removeEventListener('pointerup',end);g.removeEventListener('pointercancel',end);if(!ghost)return;ghost.remove();drag=null;g.onclick=null;setTimeout(render);if(v.type==='pointerup'&&to&&to[1]!==id)move(id,to[0],to[1])};
 g.addEventListener('pointermove',mv);g.addEventListener('pointerup',end);g.addEventListener('pointercancel',end)}
function pick(id){const o=days(),cur=dateOf(id,o),f=fin(),can=DATES.filter(d=>d>=DAY()&&d<PLAN.exams[SES[id][0]]);
 const d=modal('pick',h('h2',{},'Move to which day?'),h('p',{},SES[id][1]),can.length?h('div',{class:'plist'},can.map(x=>h('button',{type:'button',disabled:x===cur,onclick:()=>{d.close();move(id,x)}},h('b',{},x===DAY()?'Today':dayName(x,{weekday:'short',day:'numeric',month:'short'})),h('small',{},x===cur?'It is here now':hm(o[x].reduce((n,i)=>n+(f.has(i)?0:need(i)),0))+' planned')))):h('p',{},'There is no day left before this exam.'),h('button',{type:'button',class:'link',onclick:()=>d.close()},'Cancel'))}
document.addEventListener('rev',render);setInterval(()=>{if(!$('dialog[open]')&&!root.contains(document.activeElement))render()},60000);render();
