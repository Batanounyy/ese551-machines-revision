'use strict';
const $=(s,r=document)=>r.querySelector(s),$$=(s,r=document)=>[...r.querySelectorAll(s)];
const store={get(k,d){try{const v=localStorage.getItem('rev:'+k);return v===null?d:JSON.parse(v)}catch(e){return d}},set(k,v){try{localStorage.setItem('rev:'+k,JSON.stringify(v))}catch(e){}}};
const COURSE=document.body.dataset.course;
// wide formulas: split at top-level \quad so the parts wrap on a phone
function parts(x){if(x.includes('\\begin')||x.includes('\\left'))return[x];const o=[];let d=0,b='';for(let i=0;i<x.length;i++){const q=!d&&/^\\q?quad(?![a-zA-Z])/.exec(x.slice(i,i+7));if(q){if(b.trim())o.push(b);b='';i+=q[0].length-1;continue}if(x[i]==='{')d++;if(x[i]==='}')d--;b+=x[i]}if(b.trim())o.push(b);return o}
function math(root){for(const m of $$('.m:not([data-r])',root)){m.dataset.r=1;const d=m.classList.contains('d'),p=d?parts(m.textContent):[m.textContent];m.textContent='';for(const x of p){const e=p.length>1?m.appendChild(document.createElement('span')):m;if(e!==m)e.className='pt1';try{katex.render(x,e,{displayMode:d,throwOnError:false,strict:false})}catch(q){e.textContent=x}}}}
function shuffle(a){a=[...a];for(let i=a.length-1;i>0;i--){const j=Math.floor(Math.random()*(i+1));[a[i],a[j]]=[a[j],a[i]]}return a}
// theme: stored as plain text because the head script reads it before this file loads
for(const b of $$('[data-theme-btn]'))b.onclick=()=>{const r=document.documentElement,d=r.dataset.theme||(matchMedia('(prefers-color-scheme:dark)').matches?'dark':'light');r.dataset.theme=d==='dark'?'light':'dark';try{localStorage.setItem('rev:theme',r.dataset.theme)}catch(e){}};
// search over all subjects
const NAMES={cv:'Computer Vision',discrete:'Discrete Maths',energy:'Energy Conversion',mobile:'Mobile Communication'},GN={start:'Roadmap',lectures:'Lectures',sheets:'Sheets',exam:'Exam revision',rules:'Rules'};
const dlg=$('#search'),sq=$('#sq');
function openSearch(){dlg.showModal();sq.focus();if(!window.IDX&&!$('#idx')){const s=document.createElement('script');s.id='idx';s.src='assets/search.js';s.onload=runSearch;s.onerror=()=>$('#sn').textContent='The search list did not load. Check your connection and open Search again.';document.body.append(s)}}
function runSearch(){const q=sq.value.toLowerCase().trim().split(/\s+/).filter(Boolean),ul=$('#sr');ul.textContent='';$('#sn').textContent='';if(!q.length||!window.IDX)return;
 const hit=[];for(const r of IDX){const t=r[2].toLowerCase(),a=(t+' '+r[3]+' '+NAMES[r[0]]).toLowerCase();if(q.every(w=>a.includes(w)))hit.push([(r[0]===COURSE?0:4)+(q.every(w=>t.includes(w))?0:2)+(t.startsWith(q[0])?0:1),r])}
 hit.sort((a,b)=>a[0]-b[0]);$('#sn').textContent=hit.length?`${hit.length} result${hit.length>1?'s':''}`+(hit.length>40?', showing 40':''):'Nothing found. Try one shorter word.';
 for(const[,r]of hit.slice(0,40)){const li=document.createElement('li'),a=document.createElement('a'),s=document.createElement('small');li.className=r[0];a.href=(r[0]===COURSE?'':r[0]+'.html')+'#'+r[1];a.textContent=r[2];s.textContent=[NAMES[r[0]],GN[r[4]],r[3]].filter(Boolean).join(', ');a.append(s);a.onclick=()=>dlg.close();li.append(a);ul.append(li)}}
if(dlg){for(const b of $$('[data-search]'))b.onclick=openSearch;sq.oninput=runSearch;addEventListener('keydown',e=>{if(e.key==='/'&&!/INPUT|TEXTAREA|SELECT/.test(document.activeElement.tagName)&&!$('dialog[open]')){e.preventDefault();openSearch()}})}
for(const d of $$('dialog'))d.addEventListener('click',e=>{if(e.target===d)d.close()});
// home progress
for(const s of $$('.sheet[data-c]')){const n=store.get(s.dataset.c+':done',[]).length;$('progress',s).value=n;if(n)$('.pt',s).textContent=`${n} of ${s.dataset.n} pages done`}
// dates: exams, today and the day plan
const DAY=(x=new Date())=>`${x.getFullYear()}-${String(x.getMonth()+1).padStart(2,'0')}-${String(x.getDate()).padStart(2,'0')}`,TODAY=DAY();
const left=d=>Math.round((new Date(d+'T12:00')-new Date(TODAY+'T12:00'))/864e5),inDays=n=>n<0?'finished':n===0?'today':n===1?'tomorrow':`in ${n} days`;
const ticks=()=>new Set(store.get('plan',[]));
if(window.PLAN){
 const up=Object.entries(PLAN.exams).sort((a,b)=>a[1]<b[1]?-1:1).filter(e=>left(e[1])>=0),show=PLAN.exams[COURSE]&&left(PLAN.exams[COURSE])>=0?[COURSE,PLAN.exams[COURSE]]:up[0],chip=$('[data-next]');
 if(show){chip.hidden=false;chip.classList.add(show[0]);const b=document.createElement('b');b.textContent=inDays(left(show[1]));chip.append({cv:'Vision',discrete:'Discrete',energy:'Energy',mobile:'Mobile'}[show[0]]+' exam ',b)}
 for(const li of $$('[data-exam]')){const n=left(li.dataset.exam);li.classList.toggle('over',n<0);$('.dn',li).textContent=n<0?'Done':n===0?'Today':n===1?'1 day':n+' days'}
 const ul=$('[data-today]');
 if(ul){const d=PLAN.days.find(x=>x[0]===TODAY),done=ticks(),add=(c,h)=>{const li=document.createElement('li');li.className=c;li.append(...h);ul.append(li)};
  const ex=Object.keys(PLAN.exams).find(c=>PLAN.exams[c]===TODAY);
  if(ex)add(ex+' exam',[`${NAMES[ex]} final exam, 8:45 am. Good luck!`]);
  if(d)d[2].forEach((x,k)=>{const key=TODAY+':'+k,i=document.createElement('input'),l=document.createElement('label'),a=document.createElement('a'),m=document.createElement('small');i.type='checkbox';i.dataset.plan=key;i.id='t'+k;i.checked=done.has(key);l.htmlFor=i.id;l.textContent=x[1];a.href=x[0]+'.html#'+x[3];a.textContent='Open';a.setAttribute('aria-label','Open '+x[1]);m.textContent=`${NAMES[x[0]]}, ${x[2]>=60?x[2]/60+' h':x[2]+' min'}`;l.append(m);add(x[0],[i,l,a])});
  else if(!ex)add('',[TODAY<PLAN.days[0][0]?'The plan starts on 25 December.':'All four exams are finished. Well done!'])}
 document.addEventListener('change',e=>{const k=e.target.dataset?.plan;if(!k)return;const t=ticks();e.target.checked?t.add(k):t.delete(k);store.set('plan',[...t]);planUI(false)});
 function planUI(first){const t=ticks(),all=$$('.days input[data-plan]');if(!all.length)return;
  for(const i of all)i.checked=t.has(i.dataset.plan);
  const n=all.filter(i=>i.checked).length;$('.pbar progress').value=n/all.length;$('.pbar span').textContent=`${n} of ${all.length} sessions done`;
  const late=all.filter(i=>!i.checked&&i.dataset.plan.slice(0,10)<TODAY),box=$('.late'),u=$('ul',box);box.hidden=!late.length;u.textContent='';
  for(const i of late){const li=i.closest('li').cloneNode(true),c=$('input',li);c.id='l'+c.id;$('label',li).htmlFor=c.id;u.append(li)}
  if(first){const old=$$('.day').filter(d=>d.dataset.date<TODAY),b=$('.past');for(const d of old)d.classList.add('gone');if(old.length){b.hidden=false;b.onclick=()=>{const o=b.getAttribute('aria-expanded')!=='true';b.setAttribute('aria-expanded',o);b.textContent=o?'Hide past days':'Show past days';$('.days').classList.toggle('all',o)}}
   const now=$(`.day[data-date="${TODAY}"]`);if(now){now.classList.add('now');$('header p',now).prepend('Today. ')}}}
 planUI(true)}
// continue where you stopped
{const l=store.get('last',null),a=$('[data-resume]');if(a&&l&&NAMES[l[0]]){a.hidden=false;a.href=l[0]+'.html#'+l[1];a.textContent='Continue: '+l[2]}}
// videos load only when pressed, so the page stays light
document.addEventListener('click',e=>{const v=e.target.closest('.vid');if(!v||e.ctrlKey||e.metaKey||!navigator.onLine)return;e.preventDefault();const f=document.createElement('iframe');f.src=`https://www.youtube-nocookie.com/embed/${v.dataset.yt}?autoplay=1&rel=0`;f.title=$('b',v).textContent;f.allow='autoplay; encrypted-media; picture-in-picture; fullscreen';f.allowFullscreen=true;f.referrerPolicy='strict-origin-when-cross-origin';const w=document.createElement('div'),o=document.createElement('a');w.className='vplay';o.href=v.href;o.target='_blank';o.rel='noopener';o.textContent='Open on YouTube';w.append(f,o);v.replaceWith(w)});
// course pages
if(COURSE){
 const drawer=$('#drawer'),done=new Set(store.get(COURSE+':done',[]));
 const paint=()=>{const n=$$('input[data-done]').length;$('.prog progress').value=done.size;$('.prog span').textContent=`${done.size} of ${n} pages done`;for(const a of $$('.side a'))a.classList.toggle('fin',done.has(a.hash.slice(1)));for(const l of $$('.road>li'))l.classList.toggle('ok',l.dataset.p.split(' ').every(p=>done.has(p)))};
 for(const c of $$('input[data-done]')){c.checked=done.has(c.dataset.done);c.onchange=()=>{c.checked?done.add(c.dataset.done):done.delete(c.dataset.done);store.set(COURSE+':done',[...done]);paint()}}
 let first=true;
 function route(){
  let h=decodeURIComponent(location.hash.slice(1))||$('.side a').hash.slice(1);
  let[id,part]=h.split('.');let art=document.getElementById('v-'+id);
  if(window.PRACTICE&&(id==='practice'||PRACTICE.has(id))){art=$('#v-practice');PRACTICE.render(id,art)}
  if(!art){id=$('.side a').hash.slice(1);art=document.getElementById('v-'+id);part=null}
  for(const a of $$('main>article'))a.hidden=a!==art;
  math(art);
  const g=art.dataset.g;for(const a of $$('.side a')){const on=a.hash==='#'+id;on?a.setAttribute('aria-current','page'):a.removeAttribute('aria-current');if(on&&innerWidth>960)a.scrollIntoView({block:'nearest'})}
  for(const b of $$('.tabs button'))b.dataset.tab===g?b.setAttribute('aria-current','true'):b.removeAttribute('aria-current');
  for(const f of $$('.vplay iframe'))if(!art.contains(f))f.remove();
  if(id!=='roadmap')store.set('last',[COURSE,id,$('h1',art).textContent.trim().slice(0,48)]);
  document.title=$('h1',art).textContent.trim()+', '+document.body.dataset.name;
  if(drawer.open)drawer.close();
  const t=part&&document.getElementById(id+'.'+part);
  if(t){t.scrollIntoView({behavior:'instant'});t.focus({preventScroll:true})}else{scrollTo({top:0,behavior:'instant'});if(!first)$('h1',art).focus({preventScroll:true})}
  first=false}
 for(const b of $$('.tabs button'))b.onclick=()=>{const s=$(`.side section[data-g="${b.dataset.tab}"]`),l=$$('a',s);if(l.length===1){location.hash=l[0].hash;return}$('.db').innerHTML=s.innerHTML;$('.dh strong').textContent=b.textContent;drawer.showModal();drawer.scrollTop=0};
 $('[data-close]').onclick=()=>drawer.close();
 $('.db').onclick=e=>{const a=e.target.closest('a');if(a&&a.hash===location.hash)drawer.close()};
 document.addEventListener('click',e=>{
  const o=e.target.closest('.mcq .opts button');
  if(o){const q=o.closest('.mcq');for(const b of $$('.opts button',q)){b.disabled=true;if('ok'in b.dataset)b.classList.add('good')}if(!('ok'in o.dataset))o.classList.add('wrong');$('.why',q).hidden=false;q.dispatchEvent(new CustomEvent('answered',{bubbles:true,detail:'ok'in o.dataset}));return}
  const s=e.target.closest('[data-sols]');if(s){const on=s.getAttribute('aria-pressed')!=='true';s.setAttribute('aria-pressed',on);s.textContent=on?'Close all solutions':'Open all solutions';for(const d of $$('.sol',s.closest('article')))d.open=on}
 });
 addEventListener('hashchange',route);
 addEventListener('DOMContentLoaded',()=>{for(const m of $$('.side .m'))math(m.parentNode);paint();route()});
}
