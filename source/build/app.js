'use strict';
const $=(s,r=document)=>r.querySelector(s),$$=(s,r=document)=>[...r.querySelectorAll(s)];
const store={get(k,d){try{const v=localStorage.getItem('rev:'+k);return v===null?d:JSON.parse(v)}catch(e){return d}},raw(k,v){try{localStorage.setItem('rev:'+k,JSON.stringify(v))}catch(e){}},set(k,v){if(!LOCAL.has(k)&&!UNION.has(k)){const t=store.get('times',{}),a=split(k,store.get(k,null)),b=split(k,v);for(const e of new Set([...Object.keys(a),...Object.keys(b)]))if(JSON.stringify(a[e])!==JSON.stringify(b[e]))t[k+'/'+e]=Date.now();store.raw('times',t)}store.raw(k,v);if(!LOCAL.has(k))later()}};
// these stay on this device, everything else can be synced
const LOCAL=new Set(['theme','fs','link','last','times','marks','out','saved']),UNION=new Set(['pts','log']);
// each tick, moved day or typed time has its own change time, so devices that are open together never undo each other
const SETS=/^(fin|\w+:done)$/,MAPS=new Set(['when','mins','from','wrong','best','expect','aim','days','notes']);
const split=(k,v)=>SETS.test(k)?Object.fromEntries((v??[]).map(x=>[x,1])):MAPS.has(k)?v??{}:{'':v},join=(k,o)=>SETS.test(k)?Object.keys(o):MAPS.has(k)?o:o['']??null;
const COURSE=document.body.dataset.course;
// wide formulas: split at top-level \quad so the parts wrap on a phone
function parts(x){const o=[];let d=0,b='';for(let i=0;i<x.length;i++){const q=!d&&/^\\q?quad(?![a-zA-Z])/.exec(x.slice(i,i+7));if(q){if(b.trim())o.push(b);b='';i+=q[0].length-1;continue}const w=/^\\(begin|left|end|right)(?![a-zA-Z])/.exec(x.slice(i,i+7));if(w)d+=w[1]==='begin'||w[1]==='left'?1:-1;if(x[i]==='{')d++;if(x[i]==='}')d--;b+=x[i]}if(b.trim())o.push(b);return o}
function math(root){for(const m of $$('.m:not([data-r])',root)){m.dataset.r=1;const d=m.classList.contains('d'),p=d?parts(m.textContent):[m.textContent];m.textContent='';for(const x of p){const e=p.length>1?m.appendChild(document.createElement('span')):m;if(e!==m)e.className='pt1';try{katex.render(x,e,{displayMode:d,throwOnError:false,strict:false})}catch(q){e.textContent=x}}}}
function shuffle(a){a=[...a];for(let i=a.length-1;i>0;i--){const j=Math.floor(Math.random()*(i+1));[a[i],a[j]]=[a[j],a[i]]}return a}
// theme: stored as plain text because the head script reads it before this file loads
for(const b of $$('[data-theme-btn]'))b.onclick=()=>{const r=document.documentElement,d=r.dataset.theme||(matchMedia('(prefers-color-scheme:dark)').matches?'dark':'light');r.dataset.theme=d==='dark'?'light':'dark';try{localStorage.setItem('rev:theme',r.dataset.theme)}catch(e){}};
// search over all subjects
const PLAN=window.PLAN,VER=document.currentScript?.src.split('?')[1]??'';
const NAMES={cv:'Computer Vision',discrete:'Discrete Maths',energy:'Energy Conversion',mobile:'Mobile Communication'},GN={start:'Roadmap',lectures:'Lectures',sheets:'Sheets',exam:'Exam revision',rules:'Revision sheet'};
const dlg=$('#search'),sq=$('#sq');
function openSearch(){dlg.showModal();sq.focus();if(!window.IDX&&!$('#idx')){const s=document.createElement('script');s.id='idx';s.src='assets/search.js?'+VER;s.onload=runSearch;s.onerror=()=>$('#sn').textContent='The search list did not load. Check your connection and open Search again.';document.body.append(s)}}
function runSearch(){const q=sq.value.toLowerCase().trim().split(/\s+/).filter(Boolean),ul=$('#sr');ul.textContent='';$('#sn').textContent='';if(!q.length||!window.IDX)return;
 const hit=[];for(const r of IDX){const t=r[2].toLowerCase(),a=(t+' '+r[3]+' '+NAMES[r[0]]).toLowerCase();if(q.every(w=>a.includes(w)))hit.push([(r[0]===COURSE?0:4)+(q.every(w=>t.includes(w))?0:2)+(t.startsWith(q[0])?0:1),r])}
 hit.sort((a,b)=>a[0]-b[0]);$('#sn').textContent=hit.length?`${hit.length} result${hit.length>1?'s':''}`+(hit.length>40?', showing 40':''):'Nothing found. Try one shorter word.';
 for(const[,r]of hit.slice(0,40)){const li=document.createElement('li'),a=document.createElement('a'),s=document.createElement('small');li.className=r[0];a.href=(r[0]===COURSE?'':r[0]+'.html')+'#'+r[1];a.textContent=r[2];s.textContent=[NAMES[r[0]],GN[r[4]],r[3]].filter(Boolean).join(', ');a.append(s);a.onclick=()=>dlg.close();li.append(a);ul.append(li)}}
if(dlg){for(const b of $$('[data-search]'))b.onclick=openSearch;sq.oninput=runSearch;addEventListener('keydown',e=>{if(e.key==='/'&&!/INPUT|TEXTAREA|SELECT/.test(document.activeElement.tagName)&&!$('dialog[open]')){e.preventDefault();openSearch()}})}
for(const d of $$('dialog'))d.addEventListener('click',e=>{if(e.target===d)d.close()});
// small helpers
const DAY=(x=new Date())=>`${x.getFullYear()}-${String(x.getMonth()+1).padStart(2,'0')}-${String(x.getDate()).padStart(2,'0')}`,NOON=d=>new Date(d+'T12:00');
const SHORT={cv:'Vision',discrete:'Discrete',energy:'Energy',mobile:'Mobile'},ORDER=Object.keys(PLAN.exams).sort((a,b)=>PLAN.exams[a]<PLAN.exams[b]?-1:1);
const left=d=>Math.round((NOON(d)-NOON(DAY()))/864e5),inDays=n=>n<0?'finished':n===0?'today':n===1?'tomorrow':`in ${n} days`;
const at=t=>new Date(t).toLocaleTimeString('en-US',{hour:'numeric',minute:'2-digit'}).toLowerCase(),hm=m=>{m=Math.round(m);const h=Math.floor(m/60);return [h&&h+' h',(m%60||!h)&&m%60+' min'].filter(Boolean).join(' ')};
const dayName=(d,o={weekday:'long',day:'numeric',month:'long'})=>NOON(d).toLocaleDateString('en-GB',o);
/** Builds an element. Text is always set as text, so nothing stored can turn into markup. */
function h(tag,p={},...kids){const e=document.createElement(tag);for(const[k,v]of Object.entries(p)){if(v===undefined||v===null||v===false)continue;k.startsWith('on')?e[k]=v:k==='class'?e.className=v:e.setAttribute(k,v===true?'':v)}e.append(...kids.flat().filter(x=>x!==null&&x!==undefined&&x!==false));return e}
let toastT;function toast(text,undo){let t=$('.toast');if(!t){t=h('div',{class:'toast',role:'status'});document.body.append(t)}t.replaceChildren(h('span',{},text),undo?h('button',{type:'button',onclick:()=>{undo();t.classList.remove('on')}},'Undo'):'');t.classList.add('on');clearTimeout(toastT);toastT=setTimeout(()=>t.classList.remove('on'),undo?7000:3200)}
function modal(cls,...kids){const d=h('dialog',{class:'mod '+cls},...kids);d.addEventListener('close',()=>d.remove());d.addEventListener('click',e=>{if(e.target===d)d.close()});document.body.append(d);d.showModal();return d}
const changed=()=>document.dispatchEvent(new Event('rev'));
// ---------------------------------------------------------------- points
const levelOf=p=>{let l=1;while(p>=50*l*(l+1))l++;return{l,from:50*l*(l-1),to:50*l*(l+1)}},total=()=>store.get('pts',[]).reduce((n,x)=>n+x[1],0);
/** why is what the points are for. The same thing counts once: once ever for a page, once a day for the rest. */
function points(n,c,why,say=true){const p=store.get('pts',[]),t=Math.max(Date.now(),(p.at(-1)?.[0]??0)+1);
 if(n<=0||why&&p.some(x=>x[3]===why&&(why.startsWith('page:')||DAY(new Date(x[0]))===DAY())))return 0;
 const was=levelOf(total()).l;p.push([t,n,c,why||'']);store.set('pts',p);const l=levelOf(total()).l;
 if(l>was)toast(`Level ${l}! ${total()} points`);else if(say)toast(`+${n} points`);chip();return n}
/** Days in a row with study or practice, up to today. */
function streak(){const d=new Set([...store.get('log',[]).map(x=>DAY(new Date(x[1]))),...store.get('pts',[]).map(x=>DAY(new Date(x[0])))]),x=new Date();x.setHours(12);if(!d.has(DAY(x)))x.setDate(x.getDate()-1);let n=0;while(d.has(DAY(x))){n++;x.setDate(x.getDate()-1)}return n}
// ---------------------------------------------------------------- the plan: which session is on which day
const SES=PLAN.s,DATES=PLAN.days.map(d=>d[0]),INFO=Object.fromEntries(PLAN.days.map(d=>[d[0],d]));
// a new plan: days, start times and lengths moved in the old one no longer fit it, so they are cleared once on each device
function newPlan(){const was=store.get('planv',null);if(was!==PLAN.v){if(was!==null||store.get('days',null)||Object.keys(store.get('when',{})).length){store.set('days',null);store.set('when',{});store.set('mins',{});addEventListener('DOMContentLoaded',()=>toast('Your study plan is new. Days and times you moved in the old plan were cleared.'))}store.set('planv',PLAN.v)}}
/** Where a session stands in its subject, in plan order: 3 of 16. */
const ORD=(()=>{const n={},o={};for(const[,,ids]of PLAN.days)for(const i of ids){const c=SES[i][0];n[c]=(n[c]||0)+1;o[i]=n[c]}return{o,n}})();
function days(){const mine=store.get('days',null),seen=new Set(),o=Object.fromEntries(DATES.map(d=>[d,[]]));
 if(mine)for(const d of DATES)for(const i of mine[d]??[])if(SES[i]&&!seen.has(i)){seen.add(i);o[d].push(i)}
 for(const[d,,ids]of PLAN.days)for(const i of ids)if(!seen.has(i))o[d].push(i);return o}
const fin=()=>new Set(store.get('fin',[]));
const spent=id=>store.get('log',[]).reduce((n,x)=>n+(x[5]===id?x[2]:0),0),len=id=>store.get('mins',{})[id]??SES[id][2],need=id=>Math.max(10,len(id)-spent(id));
const dateOf=(id,o=days())=>DATES.find(d=>o[d].includes(id));
function move(id,date,before=null,quiet=false){const e=PLAN.exams[SES[id][0]];
 if(date<DAY()){toast('That day is over. Pick today or later.');return false}
 if(date>=e){toast(`The ${NAMES[SES[id][0]]} exam is on ${dayName(e)}. Pick a day before it.`);return false}
 const o=days(),old=store.get('days',null),from=dateOf(id,o);for(const d of DATES)o[d]=o[d].filter(x=>x!==id);
 const i=before?o[date].indexOf(before):-1;o[date].splice(i<0?o[date].length:i,0,id);store.set('days',{...old,[from]:o[from],[date]:o[date]});if(from!==date)own('when',id,null);changed();
 if(!quiet&&from!==date)toast(`Moved to ${dayName(date)}`,()=>{store.set('days',old);changed()});return true}
function tick(id,on){const f=fin();on?f.add(id):f.delete(id);store.set('fin',[...f]);if(on)points(10,SES[id][0],'ses:'+id);changed()}
/** Puts every missed session on a day before its exam: the first day with room, or else the emptiest one. */
const CAP={full:390,short:240,light:120,exam:150};
function repair(){const old=store.get('days',null),f=fin();let n=0;
 for(const id of late()){const o=days(),load=d=>o[d].reduce((x,i)=>x+(f.has(i)?0:need(i)),0),can=DATES.filter(d=>d>=DAY()&&d<PLAN.exams[SES[id][0]]);if(!can.length)continue;
  const d=can.find(d=>load(d)+need(id)<=CAP[INFO[d][1]]+30)??can.reduce((a,b)=>load(b)/CAP[INFO[b][1]]<load(a)/CAP[INFO[a][1]]?b:a);if(move(id,d,null,true))n++}
 toast(n?`${n} session${n>1?'s':''} moved to a day with room`:'Nothing to move',n?()=>{store.set('days',old);changed()}:undefined)}
const late=()=>{const o=days(),f=fin(),t=DAY();return DATES.filter(d=>d<t).flatMap(d=>o[d]).filter(i=>!f.has(i)&&PLAN.exams[SES[i][0]]>t)};
/** Keeps one thing you typed yourself, or forgets it: `when` a session starts, its `mins`, or when a day starts (`from`). */
function own(k,id,v){const o=store.get(k,{});v===null||v===''?delete o[id]:o[id]=v;store.set(k,o)}
const hhmm=t=>new Date(t).toTimeString().slice(0,5),clockOf=(d,t)=>+new Date(d+'T'+t),FROM={full:'10:00',short:'17:00',light:'11:00',exam:'17:00'};
/** The times of a day's sessions. Today starts now, other days at their own time. A time you typed stays as it is. Breaks and 10 minutes between sessions are counted. */
function times(ids,date=DAY()){const today=date===DAY(),mine=store.get('from',{})[date],when=store.get('when',{}),set=mine||!today?clockOf(date,mine??FROM[INFO[date][1]]):0;return plot(ids,today?Math.max(Date.now(),set):set,id=>{const w=when[id]&&clockOf(date,when[id]);return today&&w<Date.now()?0:w})}
function plot(ids,from,fixed){const f=fin(),r=store.get('run',null),s=focusSet(),out={};let t=from;const wallFor=m=>wall(m,s);
 if(r){const e=endOf(r);if(r.id)out[r.id]=[r.s,e];t=e+6e5}
 for(const i of ids){if(f.has(i)||i===r?.id)continue;const w=fixed(i);if(w)t=w;const e=t+wallFor(need(i))*6e4;out[i]=[t,e];t=e+6e5}
 out.end=Math.max(0,...Object.values(out).map(x=>x[1]));return out}
// ---------------------------------------------------------------- the clock: worked out from times, so it goes on when the page is closed
const focusSet=()=>({f:50,b:10,...store.get('focus',{})});
function phase(r){const w=r.acc+(r.on?Date.now()-r.on:0),f=r.f*6e4,b=r.b*6e4;if(!f)return{ms:r.base+w,rest:false,left:null};const k=Math.floor(w/(f+b)),x=w-k*(f+b);return{ms:r.base+k*f+Math.min(x,f),rest:x>=f,left:x<f?f-x:f+b-x}}
const minutes=r=>phase(r).ms/6e4;
/** Minutes of study with the breaks between them, and when a running session ends. */
const wall=(m,s)=>s.f&&m>0?m+Math.max(0,Math.floor((m-.01)/s.f))*s.b:m,endOf=r=>{const d=minutes(r);return Date.now()+(wall(Math.max(r.m,d),r)-wall(d,r))*6e4};
const dig=ms=>{const s=Math.floor(ms/1000),p=n=>String(n).padStart(2,'0');return (s>=3600?Math.floor(s/3600)+':':'')+p(Math.floor(s/60)%60)+':'+p(s%60)};
function start(id,c,title,mins,href){if(store.get('run',null)){finish('Finish this one first, then start the next.');return}
 const s=focusSet(),n=Date.now();store.set('run',{id,c,t:title,m:mins,s:n,on:n,acc:0,base:0,f:s.f,b:s.b,href});ac();clock();changed();toast(`Started at ${at(n)}. About ${hm(mins)}.`)}
const startSession=id=>{const x=SES[id];start(id,x[0],x[1],need(id),x[0]+'.html#'+x[3][0])};
function startPage(c,p,title){const f=fin(),o=days(),t=DAY(),ids=[...o[t]??[],...DATES.filter(d=>d!==t).flatMap(d=>o[d])],id=ids.find(i=>!f.has(i)&&SES[i][0]===c&&SES[i][3].includes(p));id?startSession(id):start(null,c,title,45,c+'.html#'+p)}
function pause(){const r=store.get('run',null);if(!r)return;if(r.on){r.acc+=Date.now()-r.on;r.on=0}else r.on=Date.now();store.set('run',r);clock();changed()}
function setFocus(f,b){store.set('focus',{f,b});const r=store.get('run',null);if(r){r.base=phase(r).ms;r.acc=0;if(r.on)r.on=Date.now();r.f=f;r.b=b;store.set('run',r)}clock();changed()}
function finish(note){const r=store.get('run',null);if(!r)return;const real=Math.round(minutes(r)),long=real>Math.max(180,2*(r.m||60)),i=h('input',{type:'number',min:0,max:600,inputmode:'numeric',id:'fm',value:Math.min(600,long?r.m:real)}),end=Date.now();
 const save=done=>{const m=Math.min(600,Math.max(0,Math.round(+i.value||0)));store.set('run',null);
  if(m>0){const l=store.get('log',[]);l.push([r.s,end,m,r.c,r.t,r.id||'']);store.set('log',l);const o=store.get('out',[]);o.push({c:r.c,title:r.t,started:r.s,minutes:m});store.raw('out',o);points(Math.max(1,Math.floor(m/5)),r.c,'',false)}
  d.close();if(done&&r.id)tick(r.id,true);else changed();clock();toast(m>0?`Saved: ${hm(m)} of ${SHORT[r.c]}, ${at(r.s)} to ${at(end)}`:'Closed without saving time');later(1)};
 const d=modal('fin',h('h2',{},r.t),note?h('p',{class:'warnp'},note):'',h('p',{},`Started ${at(r.s)}, now ${at(end)}.`),long?h('p',{class:'warnp'},`The clock ran for ${hm(real)}. Write how long you really studied.`):'',h('label',{class:'fld',for:'fm'},'Minutes of study',i),
  h('div',{class:'row'},r.id?h('button',{type:'button',class:'big',onclick:()=>save(true)},'Done with it'):'',h('button',{type:'button',class:r.id?'ghost':'big',onclick:()=>save(false)},r.id?'Save time, finish later':'Save time'),h('button',{type:'button',class:'link',onclick:()=>d.close()},'Keep studying')))}
let ctx;const ac=()=>{try{ctx??=new AudioContext();ctx.resume()}catch(e){}};
function beep(n){if(!ctx)return;for(let k=0;k<n;k++){const o=ctx.createOscillator(),g=ctx.createGain(),t=ctx.currentTime+k*.35;o.frequency.value=n>1?660:880;g.gain.setValueAtTime(.15,t);g.gain.exponentialRampToValueAtTime(.001,t+.3);o.connect(g).connect(ctx.destination);o.start(t);o.stop(t+.3)}}
const ICO={play:'M8 5l11 7-11 7z',pause:'M8 5v14M16 5v14',stop:'M6 6h12v12H6z',grip:'M9 6h.01M15 6h.01M9 12h.01M15 12h.01M9 18h.01M15 18h.01'};
const ico=k=>{const s=document.createElementNS('http://www.w3.org/2000/svg','svg');s.setAttribute('viewBox','0 0 24 24');s.setAttribute('class','ic i-'+k);s.setAttribute('aria-hidden','true');const p=document.createElementNS('http://www.w3.org/2000/svg','path');p.setAttribute('d',ICO[k]);s.append(p);return s};
let tickT,wasRest=null;
function clock(){let bar=$('.clock');const r=store.get('run',null);clearInterval(tickT);document.body.classList.toggle('running',!!r);
 if(!r){bar?.remove();$('.mod.focus')?.close();wasRest=null;return}
 if(!bar){bar=h('section',{class:'clock','aria-label':'Study clock'});document.body.append(bar)}
 bar.className='clock '+r.c+(r.on?'':' off');
 bar.replaceChildren(h('button',{type:'button',class:'ct',onclick:focusView,'aria-label':'Open the big clock'},h('b',{'data-t':true}),h('span',{},h('i',{},r.t),h('small',{'data-ph':true}))),h('button',{type:'button',class:'cb',onclick:pause,'aria-label':r.on?'Pause':'Go on'},ico(r.on?'pause':'play')),h('button',{type:'button',class:'cb go',onclick:()=>finish()},'Finish'));
 const paint=()=>{const p=phase(r),t=dig(p.ms),end=endOf(r),ph=!r.on?'Paused':p.rest?`Break, back in ${dig(p.left)}`:p.left===null?`Ends about ${at(end)}`:`Break in ${dig(p.left)}`;
  for(const e of $$('[data-t]'))e.textContent=t;for(const e of $$('[data-ph]'))e.textContent=ph;
  const f=$('.mod.focus');if(f){f.classList.toggle('rest',p.rest);$('.ring .v',f)?.setAttribute('stroke-dashoffset',String(100-100*Math.min(1,p.ms/(r.m*6e4||1))));$('.fe',f).textContent=`Started ${at(r.s)}. ${p.ms>=r.m*6e4?'Planned time is over.':`You finish about ${at(end)}.`}`}
  if(wasRest!==null&&wasRest!==p.rest&&r.on){beep(p.rest?3:1);toast(p.rest?`Break time: ${r.b} minutes. Stand up and drink water.`:'Break is over. Back to it.')}wasRest=p.rest};
 paint();if(r.on)tickT=setInterval(paint,1000)}
const MODES=[[25,5,'25 and 5'],[50,10,'50 and 10'],[0,0,'No breaks']];
function focusPick(){const s=focusSet();return h('fieldset',{class:'seg'},h('legend',{},'Focus and break, in minutes'),MODES.map(([f,b,n])=>h('label',{},h('input',{type:'radio',name:'fc',checked:s.f===f,onchange:()=>setFocus(f,b)}),h('span',{},n))))}
function focusView(){const r=store.get('run',null);if(!r)return;const ring=document.createElement('div');ring.className='ring';ring.innerHTML='<svg viewBox="0 0 36 36" aria-hidden="true"><circle cx="18" cy="18" r="15.9"/><circle class="v" cx="18" cy="18" r="15.9" pathLength="100" stroke-dasharray="100" stroke-dashoffset="100"/></svg>';ring.append(h('b',{'data-t':true}),h('span',{'data-ph':true}));
 modal('focus '+r.c,h('p',{class:'fs'},NAMES[r.c]),h('h2',{},r.t),ring,h('p',{class:'fe'}),h('div',{class:'row'},h('a',{class:'big',href:r.href,onclick:()=>$('.mod.focus')?.close()},'Open the page'),h('button',{type:'button',class:'ghost',onclick:()=>finish()},'Finish'),h('button',{type:'button',class:'link',onclick:()=>$('.mod.focus').close()},'Close')),focusPick());clock()}
// ---------------------------------------------------------------- the private dashboard link: marks in, study time out, progress on every device
let pushT;
function later(ms=1200){if(!store.get('link',null))return;clearTimeout(pushT);pushT=setTimeout(()=>sync(false),ms)}
async function api(path,method='GET',body){const l=store.get('link',null),r=await fetch(l.u+'/revise/'+path,{method,headers:{authorization:'Bearer '+l.k,...(body?{'content-type':'application/json'}:{})},body:body?JSON.stringify(body):undefined});if(!r.ok)throw Object.assign(new Error('HTTP '+r.status),{status:r.status});return r.json()}
/** Everything that is saved for all devices, with the time of each change. */
function snapshot(){const k={},t=store.get('times',{});
 for(let i=0;i<localStorage.length;i++){const n=localStorage.key(i).replace(/^rev:/,'');if(!localStorage.key(i).startsWith('rev:')||LOCAL.has(n))continue;k[n]=store.get(n,null);
  if(!UNION.has(n))for(const e of Object.keys(split(n,k[n])))t[n+'/'+e]??=1}
 return{k,t}}
/** Takes what is newer from the other devices, one change at a time. Points and study time are added together. */
function merge(st){if(!st||typeof st!=='object'||!st.k)return false;const t=snapshot().t,mine={};let got=false;
 for(const k of UNION){const v=st.k[k];if(!Array.isArray(v))continue;const m=new Map(v.map(x=>[JSON.stringify(x),x])),l=store.get(k,[]);for(const x of l)m.set(JSON.stringify(x),x);if(m.size>l.length){store.raw(k,[...m.values()].sort((a,b)=>a[0]-b[0]));got=true}}
 for(const[key,when]of Object.entries(st.t??{})){if(when<=(t[key]??0))continue;const i=key.indexOf('/'),k=key.slice(0,i),e=key.slice(i+1);if(i<1||LOCAL.has(k)||UNION.has(k))continue;
  mine[k]??={...split(k,store.get(k,null))};const v=split(k,st.k[k])[e];if(v===undefined||v===null)delete mine[k][e];else mine[k][e]=v;t[key]=when;got=true}
 for(const[k,o]of Object.entries(mine))store.raw(k,join(k,o));
 store.raw('times',t);return got}
const flat=o=>JSON.stringify(Object.entries(o??{}).sort((a,b)=>a[0]<b[0]?-1:1));
let busy=false,again=false,syncState='';
/** full also reads the marks. Without it only the progress of the other devices is read, which is quick. */
async function sync(full=true){if(!store.get('link',null))return;if(busy){again=true;return}busy=true;const was=syncState;let got=false;
 try{for(let o=store.get('out',[]);o.length;o=store.get('out',[])){try{await api('focus','POST',o[0])}catch(e){if(e.status!==400)throw e}store.raw('out',store.get('out',[]).slice(1))}
  const d=await api(full?'data':'state');if(full)store.raw('marks',{at:Date.now(),list:d.marks});got=merge(d.state);const s=snapshot();
  if(flat(d.state?.k)!==flat(s.k)||flat(d.state?.t)!==flat(s.t))await api('state','PUT',s);
  syncState='';store.raw('saved',Date.now());if(got){clock();chip()}}
 catch(e){syncState=e.status===401?'The dashboard no longer accepts this device. Link it again.':'No answer from your dashboard. Your progress is safe on this device and is sent as soon as it answers.'}
 busy=false;if(got||full||was!==syncState)changed();else for(const x of $$('[data-saved]'))x.textContent=savedText();if(again){again=false;later(300)}}
const savedText=()=>!store.get('link',null)?'':syncState||(store.get('saved',0)?`Saved on every device at ${at(store.get('saved',0))}.`:'Saving.');
// other open devices show a change within about 20 seconds
setInterval(()=>{if(document.visibilityState==='visible')sync(false)},20000);addEventListener('online',()=>sync());
document.addEventListener('visibilitychange',()=>{const v=document.visibilityState==='visible';sync(v);if(v)clock()});
// ---------------------------------------------------------------- header chip, clock and answers on every page
function chip(){const c=$('[data-next]');if(c){const show=PLAN.exams[COURSE]&&left(PLAN.exams[COURSE])>=0?COURSE:ORDER.find(x=>left(PLAN.exams[x])>=0);c.hidden=!show;if(show){c.className='next '+show;c.replaceChildren(SHORT[show]+' exam ',h('b',{},inDays(left(PLAN.exams[show]))))}}
 for(const e of $$('[data-lv]'))e.textContent=levelOf(total()).l}
/** A press on an answer: shows what was right and why. */
function answer(e){
  const o=e.target.closest('.mcq .opts button');
  if(o){const q=o.closest('.mcq');for(const b of $$('.opts button',q)){b.disabled=true;if('ok'in b.dataset)b.classList.add('good')}if(!('ok'in o.dataset))o.classList.add('wrong');$('.why',q).hidden=false;q.dispatchEvent(new CustomEvent('answered',{bubbles:true,detail:'ok'in o.dataset}))}}
document.addEventListener('answered',e=>{const q=e.target.dataset?.q;if(!q)return;const w=store.get('wrong',{});
 if(!e.detail)w[q]=0;else{if(q in w&&++w[q]>=2)delete w[q];points(2,e.target.dataset.c,'q:'+q,false)}store.set('wrong',w)});
addEventListener('storage',e=>{if(e.key==='rev:run')clock();if(e.key?.startsWith('rev:'))changed()});
for(const b of $$('[data-subs]'))b.onclick=()=>$('#subs').showModal();
newPlan();chip();clock();addEventListener('load',()=>sync());
// ---------------------------------------------------------------- text size, videos, shortcuts, back to top
const SIZES=['','112.5%','125%'];
for(const b of $$('[data-size-btn]'))b.onclick=()=>{const r=document.documentElement,i=(SIZES.indexOf(r.style.fontSize)+1)%SIZES.length;r.style.fontSize=SIZES[i];try{localStorage.setItem('rev:fs',SIZES[i])}catch(e){}toast(['Normal text','Bigger text','Biggest text'][i])};
const seenV=()=>new Set(store.get('vids:done',[]));
function markV(id,on){const s=seenV();on?s.add(id):s.delete(id);store.set('vids:done',[...s]);paintV();changed()}
function paintV(){const s=seenV();for(const a of $$('[data-yt]'))a.classList.toggle('seen',s.has(a.dataset.yt))}
/** Plays a video in the page. youtube-nocookie keeps YouTube from saving cookies until it plays. */
function playVid(id,title,by){const on=seenV().has(id),f=h('iframe',{src:`https://www.youtube-nocookie.com/embed/${id}?autoplay=1&rel=0`,title:title||'Video',allow:'autoplay; encrypted-media; picture-in-picture; fullscreen',allowfullscreen:true});
 const d=modal('vplay',h('div',{class:'vf'},f),h('h2',{},title||'Video'),h('p',{class:'hint'},(by?by+'. ':'')+'If it does not play here, press Open on YouTube.'),h('div',{class:'row'},h('button',{type:'button',class:on?'ghost':'big',onclick:()=>{markV(id,!on);d.close();toast(on?'Marked as not watched':'Marked as watched')}},on?'Not watched yet':'I watched it'),h('a',{class:'ghost',href:'https://www.youtube.com/watch?v='+id,target:'_blank',rel:'noopener'},'Open on YouTube'),h('button',{type:'button',class:'link',onclick:()=>d.close()},'Close')))}
document.addEventListener('click',e=>{const a=e.target.closest('a[data-yt]');if(!a||e.ctrlKey||e.metaKey||e.shiftKey||e.button)return;e.preventDefault();const c=a.closest('.vid');playVid(a.dataset.yt,c?$('b',c).textContent:a.title||a.textContent,c?$('small',c).textContent:a.dataset.by||a.nextElementSibling?.textContent)});
document.addEventListener('rev',paintV);paintV();
addEventListener('keydown',e=>{const el=document.activeElement;if(e.ctrlKey||e.metaKey||e.altKey||/INPUT|TEXTAREA|SELECT/.test(el.tagName)||el.closest?.('.tw,pre,.cal')||$('dialog[open]'))return;
 if(e.key==='?'){e.preventDefault();const d=modal('keys',h('h2',{},'Keyboard shortcuts'),h('ul',{class:'keys'},[['/','Search'],['← →','Page before, next page'],['T','Light or dark'],['?','This list']].map(([k,v])=>h('li',{},h('kbd',{},k),h('span',{},v)))),h('div',{class:'row'},h('button',{type:'button',class:'big',onclick:()=>d.close()},'Close')));return}
 if(e.key==='t'||e.key==='T'){$('[data-theme-btn]')?.click();return}
 if(COURSE&&(e.key==='ArrowLeft'||e.key==='ArrowRight')){const a=$(`main>article:not([hidden]) .pn a.${e.key==='ArrowLeft'?'prev':'next'}`);if(a){e.preventDefault();location.hash=a.hash}}});
{const t=h('button',{type:'button',class:'totop','aria-label':'Back to top',hidden:true,onclick:()=>{scrollTo({top:0});$('main')?.focus({preventScroll:true})}},'↑ Top'),bar=COURSE?h('div',{class:'readbar','aria-hidden':'true'}):null;document.body.append(t);if(bar)document.body.append(bar);let raf=0;
 addEventListener('scroll',()=>{if(raf)return;raf=requestAnimationFrame(()=>{raf=0;t.hidden=scrollY<900;if(bar){const H=document.documentElement.scrollHeight-innerHeight;bar.style.transform=`scaleX(${H>0?Math.min(1,scrollY/H):0})`}})},{passive:true})}
// continue where you stopped
{const l=store.get('last',null),a=$('[data-resume]');if(a&&l&&NAMES[l[0]]){a.hidden=false;a.href=l[0]+'.html#'+l[1];a.textContent='Continue: '+l[2]}}
// course pages
if(COURSE){
 const drawer=$('#drawer'),done=new Set(store.get(COURSE+':done',[]));
 const paint=()=>{const n=$$('input[data-done]').length;$('.prog progress').value=done.size;$('.prog span').textContent=`${done.size} of ${n} pages done`;for(const a of $$('.side a'))a.classList.toggle('fin',done.has(a.hash.slice(1)));for(const l of $$('.road>li'))l.classList.toggle('ok',l.dataset.p.split(' ').every(p=>done.has(p)))};
 for(const c of $$('input[data-done]')){c.checked=done.has(c.dataset.done);c.onchange=()=>{c.checked?done.add(c.dataset.done):done.delete(c.dataset.done);store.set(COURSE+':done',[...done]);if(c.checked)points(5,COURSE,'page:'+COURSE+':'+c.dataset.done);paint()}}
 for(const b of $$('[data-start]'))b.onclick=()=>startPage(COURSE,b.dataset.start,b.dataset.title);
 for(const b of $$('[data-must]'))b.onclick=()=>{const on=b.closest('article').classList.toggle('only');b.setAttribute('aria-pressed',on);b.textContent=on?'Show every part':'Show only the Must parts'};
 let first=true;
 function route(){
  let h=decodeURIComponent(location.hash.slice(1))||$('.side a').hash.slice(1);
  let[id,part]=h.split('.');let art=document.getElementById('v-'+id);
  if(window.PRACTICE&&(id==='practice'||PRACTICE.has(id))){art=$('#v-practice');PRACTICE.render(id,art)}
  if(!art){id=$('.side a').hash.slice(1);art=document.getElementById('v-'+id);part=null}
  for(const a of $$('main>article'))a.hidden=a!==art;
  math(art);
  const g=art.dataset.g;for(const a of $$('.side a')){const on=a.hash==='#'+id;on?a.setAttribute('aria-current','page'):a.removeAttribute('aria-current');if(on&&innerWidth>960)a.scrollIntoView({block:'nearest'})}
  for(const b of $$('.tabs button')){b.dataset.tab===g?b.setAttribute('aria-current','true'):b.removeAttribute('aria-current')}
  if(id!=='roadmap')store.set('last',[COURSE,id,$('h1',art).textContent.trim().slice(0,48)]);
  document.title=$('h1',art).textContent.trim()+', '+document.body.dataset.name;
  if(drawer.open)drawer.close();
  const t=part&&document.getElementById(id+'.'+part);
  if(t&&art.classList.contains('only'))$('[data-must]',art).click();
  if(t){t.scrollIntoView({behavior:'instant'});t.focus({preventScroll:true})}else{scrollTo({top:0,behavior:'instant'});if(!first)$('h1',art).focus({preventScroll:true})}
  first=false}
 for(const b of $$('.tabs button'))b.onclick=()=>{const s=$(`.side section[data-g="${b.dataset.tab}"]`),l=$$('a',s);if(l.length===1){location.hash=l[0].hash;return}$('.db').innerHTML=s.innerHTML;$('.dh strong').textContent=b.textContent;drawer.showModal();drawer.scrollTop=0};
 $('[data-close]').onclick=()=>drawer.close();
 $('.db').onclick=e=>{const a=e.target.closest('a');if(a&&a.hash===location.hash)drawer.close()};
 document.addEventListener('click',answer);
 document.addEventListener('click',e=>{
  const s=e.target.closest('[data-sols]');if(s){const on=s.getAttribute('aria-pressed')!=='true';s.setAttribute('aria-pressed',on);s.textContent=on?'Close all solutions':'Open all solutions';for(const d of $$('.sol',s.closest('article')))d.open=on}
 });
 addEventListener('hashchange',route);
 addEventListener('DOMContentLoaded',()=>{for(const m of $$('.side .m'))math(m.parentNode);
  for(const a of $$('main>article')){const nx=$('.pn a.next',a),cb=$('input[data-done]',a);if(nx&&cb)$('.pn',a).before(h('p',{class:'dnx'},h('button',{type:'button',class:'big',onclick:()=>{if(!cb.checked){cb.checked=true;cb.dispatchEvent(new Event('change'))}location.hash=nx.hash}},'Done, next page')))}
  paint();route()});
}
