'use strict';
// play: four games from the 'check yourself' questions of all subjects, plus links to the games of each subject
const box=$('main.play'),W={cv:3,mobile:3,energy:2,discrete:2},Q=Object.fromEntries(MCQ.map(q=>[q[2],q]));
const live=()=>{const a=ORDER.filter(c=>left(PLAN.exams[c])>=0);return a.length?a:ORDER};
let subj='',seq=[];
/** Random questions, more of them from Vision and Mobile. */
function draw(n,cs){const pool=Object.fromEntries(cs.map(c=>[c,shuffle(MCQ.filter(q=>q[0]===c))])),out=[];while(out.length<n){const a=cs.filter(c=>pool[c].length);if(!a.length)break;let r=Math.random()*a.reduce((s,c)=>s+W[c],0);out.push(pool[a.find(c=>(r-=W[c])<0)??a[0]].pop())}return out}
const best=()=>store.get('best',{});
const GAMES={
daily:['Daily challenge','10 mixed questions, once a day. 20 extra points.',()=>store.get('daily','')===DAY()?'Done today. A new one comes tomorrow.':'Ready'],
sprint:['Sprint','90 seconds. As many right answers as you can.',()=>`Best: ${best().sprint??0}`],
lives:['Three lives','It goes on until you miss three.',()=>`Best: ${best().lives??0}`],
wrong:['My mistakes','Every question you got wrong, anywhere on the site. Two right answers and it leaves.',()=>{const n=Object.keys(store.get('wrong',{})).filter(k=>Q[k]).length;return n?`${n} waiting`:'Empty. Good.'}]};
function menu(){const p=total(),l=levelOf(p),s=streak(),dn=k=>k==='daily'&&store.get('daily','')===DAY()||k==='wrong'&&!Object.keys(store.get('wrong',{})).some(x=>Q[x]);
 box.replaceChildren(h('header',{class:'ph'},h('h1',{},'Play'),h('div',{class:'lvl'},h('b',{},`Level ${l.l}`),h('progress',{max:l.to-l.from,value:p-l.from,'aria-label':'To the next level'}),h('span',{},`${p} points, ${l.to-p} to level ${l.l+1}`)),h('p',{},`${s} day${s===1?'':'s'} in a row. Points come from right answers, study time and finished sessions.`)),
  h('label',{class:'fld'},'Questions from',(()=>{const e=h('select',{onchange:v=>{subj=v.target.value}},h('option',{value:''},'All subjects, more Vision and Mobile'),ORDER.map(c=>h('option',{value:c},NAMES[c])));e.value=subj;return e})()),
  h('div',{class:'modes'},Object.entries(GAMES).map(([k,[n,d,st]])=>h('button',{type:'button',disabled:dn(k),onclick:()=>game(k)},h('b',{},n),h('span',{},d),h('small',{},st())))),
  h('h2',{},'Games for one subject'),h('div',{class:'sg'},ORDER.map(c=>h('section',{class:c},h('h3',{},NAMES[c]),h('ul',{},[...(c==='mobile'?[['solver','Solve with me'],['exams','Ten mock finals'],['mock','Mock final generator'],['which','Which question is it?'],['mistake','Find the mistake'],['units','Unit sprint'],['explain','Games that explain']]:[]),['quiz','10-mark quiz'],['drill','Number drills'],['lab','Lab'],['match','Match the pairs'],['order','Order the steps'],['cards','Flashcards']].map(([i,n])=>h('li',{},h('a',{href:`${c}.html#${i}`},n))))))))}
function game(k){let lives=3,ok=0,n=0,run=0,qs,timer,end=0;const cs=subj&&k!=='daily'?[subj]:live(),miss=[];
 qs=k==='wrong'?shuffle(Object.keys(store.get('wrong',{})).map(x=>Q[x]).filter(q=>q&&(!subj||q[0]===subj))).slice(0,20):draw(k==='daily'?10:999,cs);
 if(!qs.length){toast('No questions here for this subject.');return}
 const top=h('p',{class:'gt',role:'status'}),p=h('div',{class:'panel'});
 box.replaceChildren(h('header',{class:'ph'},h('h1',{tabindex:'-1'},GAMES[k][0])),top,p,h('button',{type:'button',class:'link',onclick:()=>{clearInterval(timer);menu()}},'Stop the game'));$('h1',box).focus();
 const say=()=>{top.textContent=[k==='sprint'&&`${Math.max(0,Math.ceil((end-Date.now())/1000))} seconds left`,k==='lives'&&`Lives: ${lives}`,(k==='daily'||k==='wrong')&&`Question ${Math.min(n+1,qs.length)} of ${qs.length}`,`${ok} right`,run>2&&`${run} in a row`].filter(Boolean).join('. ')+'.'};
 function over(){clearInterval(timer);let bonus=0;if(k==='daily'){store.set('daily',DAY());bonus=points(20,'','daily',false)}else if(k!=='wrong'){const b=best();if(ok>(b[k]??0)){b[k]=ok;store.set('best',b);bonus=points(10,'','best:'+k,false)}}
  box.replaceChildren(h('header',{class:'ph'},h('h1',{tabindex:'-1'},GAMES[k][0])),h('div',{class:'panel'},h('p',{class:'score'},`${ok} right out of ${n}`),bonus?h('p',{},`${k==='daily'?'Daily challenge done':'New best score'}: +${bonus} points.`):'',miss.length?h('div',{},h('p',{},'Read these again:'),h('ul',{},[...new Map(miss.map(q=>[q[0]+q[1],q])).values()].slice(0,8).map(q=>h('li',{},h('a',{href:`${q[0]}.html#${q[1]}`},`${NAMES[q[0]]}: ${q[4]}`))))):'',h('div',{class:'row'},k==='sprint'||k==='lives'?h('button',{type:'button',class:'big',onclick:()=>game(k)},'Play again'):'',h('button',{type:'button',class:'ghost',onclick:menu},'All games'))));$('h1',box).focus()}
 function next(){if(n>=qs.length||!lives||(end&&Date.now()>=end))return over();const q=qs[n];p.innerHTML=`<p class="qs ${q[0]}">${NAMES[q[0]]}</p><div class="mcq" data-q="${q[2]}" data-c="${q[0]}">${q[3]}</div>`;const o=$('.opts',p);o.append(...shuffle($$('button',o)));math(p);say();
  $('.mcq',p).addEventListener('answered',e=>{n++;if(e.detail){ok++;run++}else{run=0;miss.push(q);if(k==='lives')lives--}say();
   if(k==='sprint'){setTimeout(next,e.detail?350:1100);return}const b=h('button',{type:'button',class:'big',onclick:next},n>=qs.length||!lives?'See my score':'Next question');p.append(h('div',{class:'row'},b));b.focus()})}
 if(k==='sprint'){end=Date.now()+90000;timer=setInterval(()=>{say();if(Date.now()>=end)over()},500)}next()}
document.addEventListener('click',answer);
menu();document.addEventListener('rev',()=>{if($('.modes',box))menu()});
