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
const NAMES={cv:'Computer Vision',discrete:'Discrete Maths',energy:'Energy Conversion',mobile:'Mobile Communication'},GN={lectures:'Lectures',sheets:'Sheets',exam:'Exam revision',rules:'Rules'};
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
// course pages
if(COURSE){
 const drawer=$('#drawer'),done=new Set(store.get(COURSE+':done',[]));
 const paint=()=>{const n=$$('input[data-done]').length;$('.prog progress').value=done.size;$('.prog span').textContent=`${done.size} of ${n} pages done`;for(const a of $$('.side a'))a.classList.toggle('fin',done.has(a.hash.slice(1)))};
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
