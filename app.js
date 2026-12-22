/* ESE551 machines revision: drawings, labs, games and quiz.
   Sections: 1 helpers  2 routing and plan  3 drawings  4 labs  5 sheet answers  6 games  7 quiz */
{
/* ---------- 1. helpers ---------- */
const $=(s,r=document)=>r.querySelector(s), $$=(s,r=document)=>[...r.querySelectorAll(s)];
const PI=Math.PI, rad=d=>d*PI/180, deg=r=>r*180/PI, S3=Math.sqrt(3);
const calm=matchMedia('(prefers-reduced-motion:reduce)').matches;
const store={get(k,d){try{const v=localStorage.getItem('ese551-'+k);return v===null?d:JSON.parse(v)}catch{return d}},
  set(k,v){try{localStorage.setItem('ese551-'+k,JSON.stringify(v))}catch{}}};
const c=(cls,s)=>`\\htmlClass{${cls}}{${s}}`;
const macros={'\\Iasq':c('qi','I_a^2'),'\\Vt':c('qv','V_t'),'\\VL':c('qv','V_L'),'\\Ef':c('qe','E_f'),'\\Ea':c('qe','E_a'),'\\Ia':c('qi','I_a'),'\\It':c('qi','I_t'),'\\Ifd':c('qi','I_f'),
  '\\dl':c('qa','\\delta'),'\\tht':c('qa','\\theta'),'\\Pd':c('qp','P_d'),'\\Pm':c('qp','P_m'),'\\Pe':c('qp','P_e'),'\\Pin':c('qp','P_{in}'),'\\Pout':c('qp','P_{out}'),
  '\\Pcu':c('qp','P_{cu}'),'\\Prot':c('qp','P_{rot}'),'\\Td':c('qp','T_d'),'\\Tm':c('qp','T_m'),'\\Tout':c('qp','T_{out}')};
const esc=s=>String(s).replace(/&/g,'&amp;').replace(/</g,'&lt;').replace(/>/g,'&gt;');
/* readable text if the maths library could not load (no internet) */
const plain=t=>{for(const k in macros)t=t.replace(new RegExp(k.replace(/\\/g,'\\\\')+'(?![A-Za-z])','g'),macros[k].replace(/\\htmlClass\{q.\}\{(.*)\}$/,'$1'));
  for(let i=0;i<4;i++)t=t.replace(/\\d?frac\{([^{}]*)\}\{([^{}]*)\}/g,'($1)/($2)').replace(/_\{([^{}]*)\}/g,'_$1');
  const m={'\\sqrt3':'√3','\\times':'×','\\angle':'∠','\\delta':'δ','\\theta':'θ','\\omega':'ω','\\varphi':'φ','\\pi':'π','\\eta':'η','\\pm':'±','\\mp':'∓','\\Delta':'Δ','^\\circ':'°','\\approx':'≈','\\displaystyle':'','\\Rightarrow':'⇒','\\qquad':'   ','\\quad':'  ','\\text':'','\\ ':' ','\\,':' ','\\':''};
  for(const k in m)t=t.split(k).join(m[k]);return esc(t.replace(/[{}]/g,''))};
const tidy=t=>t.replace(/\\text\{N·m\}/g,'\\text{N}\\cdot\\text{m}').replace(/\\Ia\^2/g,'\\Iasq ');
const K=(t,d=false)=>window.katex?katex.renderToString(tidy(t),{macros:{...macros},trust:true,strict:false,throwOnError:false,displayMode:d}):plain(t);
const mix=s=>esc(s).replace(/\|?(?:\\[A-Za-z]+)+\|?/g,m=>K(m));
/* boxed equation: separate statements become separate chunks, and long ones may wrap at = on a phone */
const chunks=t=>t.includes('\\begin')?K(t,true):t.split(/\\qquad|,\s*\\quad(?![a-z])/).map(x=>`<span class="ch">${K('\\displaystyle '+x.trim())}</span>`).join('');
const EQ=t=>`<div class="eq">${chunks(t)}</div>`;
const setEq=(el,t)=>{el.innerHTML=chunks(t)};
const fmt=(x,n=2)=>{const a=Math.abs(x);return a>=1e6?(x/1e6).toFixed(2)+' M':a>=1e4?(x/1e3).toFixed(2)+' k':a>=1000?x.toFixed(0)+' ':x.toFixed(a>=100?1:n)+' '};
const num=s=>{const v=parseFloat(String(s).replace(/[,\s]/g,'').replace('−','-'));return isFinite(v)?v:null};
const near=(v,t,tol=.015)=>v!==null&&Math.abs(v-t)<=Math.max(Math.abs(t)*tol,1e-9);
const pick=a=>a[Math.random()*a.length|0], shuffle=a=>{a=[...a];for(let i=a.length;i-->1;){const j=Math.random()*(i+1)|0;[a[i],a[j]]=[a[j],a[i]]}return a};
/* complex numbers as [re, im] */
const cx=(m,a)=>[m*Math.cos(rad(a)),m*Math.sin(rad(a))],add=(a,b)=>[a[0]+b[0],a[1]+b[1]],sub=(a,b)=>[a[0]-b[0],a[1]-b[1]],mag=a=>Math.hypot(...a),ang=a=>deg(Math.atan2(a[1],a[0]));
const seg=(id,fn)=>{const el=$('#'+id);el.addEventListener('click',e=>{const b=e.target.closest('button');if(!b)return;$$('button',el).forEach(x=>x.setAttribute('aria-pressed',x===b));fn(b.dataset.v)});
  return v=>$$('button',el).forEach(x=>x.setAttribute('aria-pressed',x.dataset.v===v))};
const read=(el,rows)=>{el.innerHTML=rows.map(([l,v,q])=>`<div class="${q||''}"><span>${l}</span><b>${v}</b></div>`).join('')};
const shown=el=>el.getClientRects().length>0;
/* svg pieces */
const L=(x1,y1,x2,y2,s='var(--ink)',w=2,x='')=>`<line x1="${x1}" y1="${y1}" x2="${x2}" y2="${y2}" stroke="${s}" stroke-width="${w}" stroke-linecap="round" ${x}/>`;
const T=(x,y,t,cl='',a='middle')=>`<text x="${x}" y="${y}" class="${cl}" text-anchor="${a}">${t}</text>`;
const C=(x,y,r,f='none',s='none',w=2,x2='')=>`<circle cx="${x}" cy="${y}" r="${r}" fill="${f}" stroke="${s}" stroke-width="${w}" ${x2}/>`;
const R=(x,y,w,h,f='none',s='none',sw=2,r=0)=>`<rect x="${x}" y="${y}" width="${w}" height="${h}" rx="${r}" fill="${f}" stroke="${s}" stroke-width="${sw}"/>`;
const Pth=(d,f='none',s='var(--ink)',w=2,x='')=>`<path d="${d}" fill="${f}" stroke="${s}" stroke-width="${w}" stroke-linejoin="round" stroke-linecap="round" ${x}/>`;
const pol=(x,y,r,a)=>[x+r*Math.cos(rad(a)),y-r*Math.sin(rad(a))];
const arrow=(x1,y1,x2,y2,s,w=4,h=12)=>{const l=Math.hypot(x2-x1,y2-y1);if(l<2)return'';const u=(x2-x1)/l,v=(y2-y1)/l;h=Math.min(h,l*.7);const bx=x2-u*h,by=y2-v*h,k=h*.48;
  return L(x1,y1,bx,by,s,w)+`<path d="M${x2} ${y2}L${bx-v*k} ${by+u*k}L${bx+v*k} ${by-u*k}Z" fill="${s}"/>`};
const sub_=(a,b)=>`${a}<tspan dy="5" font-size="12">${b}</tspan>`;
const arc=(x,y,r,a,b)=>{const p=pol(x,y,r,a),q=pol(x,y,r,b);return`M${p}A${r} ${r} 0 ${Math.abs(b-a)>180?1:0} ${b>a?0:1} ${q}`};
const coil=(x,y,n,s,dir='h',col='var(--ink)')=>{let d=`M${x} ${y}`;for(let i=0;i<n;i++)d+=dir==='h'?`a${s/2} ${s/2} 0 0 1 ${s} 0`:`a${s/2} ${s/2} 0 0 1 0 ${s}`;return Pth(d,'none',col,3)};
const zig=(x,y,n,s)=>{let d=`M${x} ${y}l${s/2} -8`;for(let i=0;i<n;i++)d+=`l${s} 16l${s} -16`;return Pth(d+`l${s/2} 8`,'none','var(--ink)',3)};

/* maths in the page */
$$('.m').forEach(e=>e.innerHTML=K(e.textContent));
$$('.eq').forEach(e=>{if(e.textContent.trim())setEq(e,e.textContent)});

/* ---------- 2. routing, plan ---------- */
const views=$$('.view');
const route=()=>{let t=null;try{t=location.hash.length>1?document.getElementById(decodeURIComponent(location.hash.slice(1))):null}catch{}
  const v=t?.closest('.view')||views[0];
  views.forEach(x=>x.hidden=x!==v);
  $$('nav a').forEach(a=>{const on=a.hash==='#'+v.id;on?a.setAttribute('aria-current','page'):a.removeAttribute('aria-current');if(on)a.scrollIntoView({block:'nearest',inline:'nearest'})});
  if(t&&t!==v)requestAnimationFrame(()=>t.scrollIntoView());else scrollTo(0,0);
  dispatchEvent(new Event('viewchange'))};
addEventListener('hashchange',route);
$$('.stack').forEach(t=>{const h=$$('thead th',t).map(x=>x.textContent);const fill=()=>$$('tbody tr',t).forEach(r=>[...r.cells].forEach((c,i)=>{if(c.tagName==='TD'&&h[i])c.dataset.l=h[i]}));fill();t.fill=fill});

const PLAN=[['synchronous','Read the synchronous page','Play with the phasor lab and the power-angle curve','35 min'],['sm-ex','Redo Lecture 6 examples on paper','Cover the steps, then compare','20 min'],['sheet','Solve Sheet 9','All of question 2 too, because the handwritten file skips it','35 min'],
  ['dc','Read the DC page','Know the three connections by sight','30 min'],['dc-ex','Redo Lecture 7 examples on paper','Example 5 is the longest, so do it twice','30 min'],['games','Play the minigames','Sign sprint until you pass 20','15 min'],['quiz','Take the 10-mark quiz','Redo it with new numbers if you score below 8','20 min'],['rules','Morning: read the rules sheet','Write it once from memory','15 min']];
const ticks=store.get('plan',{});
$('#plan').innerHTML=PLAN.map(([h,t,s,m])=>`<li><input type="checkbox" id="pl-${h}" ${ticks[h]?'checked':''}><label for="pl-${h}"><b>${t}</b><small>${s}. <a href="#${h}">Open</a></small></label><time>${m}</time></li>`).join('');
$('#plan').addEventListener('change',e=>{ticks[e.target.id.slice(3)]=e.target.checked;store.set('plan',ticks)});

/* ---------- 3. drawings ---------- */
const FIG={
  size(){let s='';for(let i=0;i<48;i++){const p=pol(220,136,96,i*7.5),q=pol(220,136,116,i*7.5);s+=L(...p,...q,'var(--cu)',5)}
    return C(220,136,128,'var(--steel)','var(--steel2)',3)+C(220,136,92,'var(--bg)','var(--steel2)',3)+s+R(120,256,200,12,'var(--steel2)')
    +C(220,140,13,'var(--ink)')+Pth('M202 228V180Q202 158 220 158Q238 158 238 180V228Z','var(--ink)','none')+L(190,206,202,172,'var(--ink)',9)+L(250,206,238,172,'var(--ink)',9)
    +T(62,60,'Stator','b')+L(88,64,126,84)+T(382,60,'Winding','b')+L(356,66,322,86)+T(62,232,'A person,')+T(62,252,'inside it')+L(100,228,192,204,'var(--ink)',1.5)},
  feeds(){const x=230,y=165;let s=C(x,y,118,'var(--steel)','var(--steel2)',3)+C(x,y,88,'var(--bg)','var(--steel2)',2);
    for(let i=0;i<12;i++)s+=C(...pol(x,y,103,i*30+15),8,'var(--cu)','var(--ink)',1);
    s+=`<g transform="rotate(-25 ${x} ${y})">`+R(x-26,y-72,52,72,'var(--north)','none',0,8)+R(x-26,y,52,72,'var(--south)','none',0,8)+T(x,y-34,'N','t-w b')+T(x,y+46,'S','t-w b')+'</g>'+C(x,y,9,'var(--steel2)','var(--ink)',2);
    s+=Pth(arc(x,y,80,150,100),'none','var(--a)',4)+arrow(...pol(x,y,80,149),...pol(x,y,80,160),'var(--a)',4,13);
    [0,1,2].forEach(i=>s+=arrow(62,60+i*16,...pol(x,y,118,141+i*9),'var(--i)',3,11));
    return s+T(60,28,'Three-phase','b')+T(60,46,'AC supply','b')+L(x+10,y-4,392,100,'var(--e)',3)+L(x+10,y+5,392,126,'var(--e)',3)+R(388,84,60,58,'var(--bg)','var(--e)',3,6)+T(418,110,'DC','b')+T(418,130,'supply','s')
    +T(66,262,'Stator','b')+T(66,280,'(armature)','s')+L(100,252,138,232)+T(396,262,'Rotor','b')+T(396,280,'(field)','s')+L(368,252,262,214)},
  rotor(sal){const x=200,y=165;let s=C(x,y,155,'var(--steel)','var(--steel2)',3)+C(x,y,118,'var(--bg)','var(--steel2)',2);
    for(let i=0;i<18;i++)s+=C(...pol(x,y,132,i*20),7,'var(--cu)');
    if(!sal){s+=C(x,y,106,'var(--steel)','var(--ink)',2);for(let i=0;i<24;i++){if(i%12===0||i%12===6)continue;const a=i*15;s+=L(...pol(x,y,86,a),...pol(x,y,101,a),'var(--cu)',9)}
      s+=C(x,y,24,'var(--steel2)','var(--ink)',2)+T(x,y-44,'N','b')+T(x,y+56,'S','b')+T(200,346,'Same gap all the way round','b')}
    else{for(let i=0;i<4;i++)s+=`<g transform="rotate(${i*90} ${x} ${y})">`+R(x-20,y-94,40,70,'var(--steel)','var(--ink)',2)+R(x-34,y-80,14,46,'var(--cu)','var(--ink)',1,3)+R(x+20,y-80,14,46,'var(--cu)','var(--ink)',1,3)+Pth(`M${x-44} ${y-88}Q${x} ${y-124} ${x+44} ${y-88}Z`,i%2?'var(--south)':'var(--north)','var(--ink)',2)+'</g>';
      s+=C(x,y,34,'var(--steel)','var(--ink)',2)+C(x,y,14,'var(--steel2)','var(--ink)',2)+T(200,346,'Small gap at a pole, large gap between poles','b')}
    return s},
  cyl:()=>FIG.rotor(0), sal:()=>FIG.rotor(1),
  segs(){let s='';for(let i=0;i<11;i++)s+=R(12+i*38,196,36,26,'var(--cu)','var(--ink)',1.5)+T(30+i*38,215,i+1,'t-w b s');return s+T(220,244,'Commutator segments','t-m')},
  pole:(x,n,w=60)=>R(x-w/2,78,w,44,n==='N'?'var(--north)':'var(--south)','none',0,4)+T(x+(w<70?-19:0),106,n,'t-w b'),
  lap(){const co=(x0,xe,a,b,col,top)=>Pth(`M${x0} 196L${a} 140V62L${(a+b)/2} ${top}L${b} 62V140L${xe} 196`,'none',col,4);
    return FIG.segs()+FIG.pole(120,'N',84)+FIG.pole(320,'S',84)+co(182,220,100,300,'var(--v)',18)+co(220,258,138,338,'var(--e)',30)+T(60,40,'Coil 1','t-v b')+T(388,40,'Coil 2','t-e b')},
  wave(){const co=(x0,xe,a,b,col)=>Pth(`M${x0} 196L${a} 140V62L${(a+b)/2} 24L${b} 62V140L${xe} 196`,'none',col,4);
    return FIG.segs()+['N','S','N','S'].map((n,i)=>FIG.pole(70+i*100,n)).join('')+co(30,220,70,170,'var(--v)')+co(220,410,270,370,'var(--e)')+T(120,18,'Coil 1','t-v b')+T(320,18,'Coil 2','t-e b')}
};
$$('[data-fig]').forEach(s=>s.innerHTML=FIG[s.dataset.fig]());

/* power flow: electrical side left, shaft side right, as on slide 9 */
const flowFig=(svg,mode,v)=>{const mot=mode==='mot',top=70,H=84,x0=66,x1=172,x2=304,x3=404;
  const big=mot?v.in:v.in,h=x=>Math.max(H*x/big,8),tcu=Math.max(H-h(big-v.cu),v.cu?6:0),trot=Math.max(H*v.rot/big,v.rot?6:0);
  let s='';const f='var(--p)';
  const hl=mot?H:H-tcu-trot,hm=mot?H-tcu:H-trot,hr=mot?H-tcu-trot:H;
  s+=R(x0,top,x1-x0,hl,f)+R(x1,top,x2-x1,hm,f)+R(x2,top,x3-x2,hr,f);
  const ar=(x,hh)=>mot?`<path d="M${x} ${top-8}L${x+30} ${top+hh/2}L${x} ${top+hh+8}Z" fill="${f}"/>`:`<path d="M${x} ${top-8}L${x-30} ${top+hh/2}L${x} ${top+hh+8}Z" fill="${f}"/>`;
  s+=mot?ar(x3,hr):ar(x0,hl);
  const drop=(x,t,lab,val)=>{const w=Math.max(t,4),y=top+H-(mot?0:0);return R(x-w/2,top+H-26,w,58,'var(--e)')+`<path d="M${x-w/2-7} ${top+H+30}L${x+w/2+7} ${top+H+30}L${x} ${top+H+46}Z" fill="var(--e)"/>`+T(x,top+H+66,lab,'t-e b')+T(x,top+H+84,val,'s')};
  s+=drop(x1,tcu,sub_('P','cu'),v.cu?v.f(v.cu):'0 (R<tspan dy="4" font-size="11">a</tspan><tspan dy="-4"> = 0)</tspan>')+drop(x2,trot,sub_('P','rot'),v.f(v.rot));
  const lab=(x,a,b,val)=>T(x,28,sub_(a,b),'t-p b')+T(x,50,val,'s');
  s+=lab((x0+x1)/2-(mot?0:14),'P',mot?'in':'out',v.f(mot?v.in:v.out))+lab((x1+x2)/2,'P','d',v.f(v.d))+T((x2+x3)/2+(mot?14:0),28,sub_('P','m')+'<tspan dy="-5"> = P</tspan><tspan dy="5" font-size="12">'+(mot?'out':'in')+'</tspan>','t-p b')+T((x2+x3)/2+(mot?14:0),50,v.f(mot?v.out:v.in),'s');
  s+=T(x0-8,top+H/2+5,'','s')+T(34,top+H+40,'Electrical','t-m s')+T(34,top+H+56,'side','t-m s')+T(428,top+H+40,'Shaft','t-m s')+T(428,top+H+56,'side','t-m s');
  for(const [x,w] of [[x0+10,70],[x1+22,88],[x2+20,60]]){const y=top+Math.min(hl,hm,hr)/2;s+=`<path class="flow" style="stroke:#fff" d="${mot?`M${x} ${y}h${w}`:`M${x+w} ${y}h${-w}`}"/>`}
  svg.innerHTML=s};
const pfS=m=>flowFig($('#pfSm'),m,m==='mot'?{in:10,cu:.4,d:9.6,rot:.6,out:9,f:x=>x+' kW'}:{in:50,cu:0,d:48,rot:2,out:48,f:x=>x+' MW'});
const pfD=m=>{flowFig($('#pfDc'),m,m==='mot'?{in:1462.06,cu:137.08,d:1325,rot:100,out:1224.98,f:x=>x+' W'}:{in:1425,cu:137.08,d:1325,rot:100,out:1187.92,f:x=>x+' W'});
  $('#pd-cap').textContent=m==='mot'?'Real numbers from Example 4. Subtract from left to right.':'The same machine as a generator (Example 2 voltage). The shaft now feeds the chain from the right.'};
pfS('mot');pfD('mot');seg('pf-mode',pfS);seg('pd-mode',pfD);

/* equivalent circuit */
const ec=m=>{const g=m==='gen',y=70,b=220;
  $('#ecSvg').innerHTML=Pth(`M70 ${145-26}V${y}H120`)+coil(120,y,4,22)+Pth(`M208 ${y}H262`)+zig(262,y,3,10)+Pth(`M332 ${y}H420`)+Pth(`M70 171V${b}H420`)
  +C(70,145,26,'var(--bg)','var(--e)',3)+Pth('M56 145q7 -14 14 0t14 0','none','var(--e)',3)+C(424,y,5,'var(--bg)','var(--ink)',2)+C(424,b,5,'var(--bg)','var(--ink)',2)
  +T(30,150,sub_('E','f'),'t-e b')+T(164,y-24,sub_('X','s'),'b')+T(297,y-24,sub_('R','a'),'b')+T(424,150,sub_('V','t'),'t-v b')+L(424,206,424,166,'var(--v)',2)+arrow(424,130,424,84,'var(--v)',2,9)
  +(g?arrow(350,y,396,y,'var(--i)',5,15):arrow(396,y,350,y,'var(--i)',5,15))+T(373,y-24,sub_('I','a'),'t-i b')
  +`<path class="flow" d="${g?`M74 ${b}V178M74 112V${y+4}H414`:`M414 ${y+4}H74V112M74 178V${b-3}H414`}"/>`+T(236,250,g?'The machine feeds the grid or load':'The supply feeds the machine','t-m');
  setEq($('#ec-eq'),g?'\\Ef=\\Vt+j\\Ia X_s=|\\Ef|\\angle{+\\dl}':'\\Ef=\\Vt-j\\Ia X_s=|\\Ef|\\angle{-\\dl}');
  $('#ec-say').innerHTML=g?`<b>Generator.</b> Current leaves the machine. The rotor is ahead of the field, so ${K('\\Ef')} leads ${K('\\Vt')} by ${K('\\dl')}.`:`<b>Motor.</b> Current enters the machine. The rotor is behind the field, so ${K('\\Ef')} lags ${K('\\Vt')} by ${K('\\dl')}.`};
ec('gen');seg('ec-mode',ec);

/* phasor diagram for any operating point */
const phasor=(svg,{mode,V,I,th,X})=>{const vb=svg.viewBox.baseVal,W=vb.width,H=vb.height,i=cx(I,th),jx=[-i[1]*X,i[0]*X],Vv=[V,0],E=mode==='gen'?add(Vv,jx):sub(Vv,jx);
  const big=Math.max(V,mag(E),mag(jx)),is=cx(I?big*.42:0,th),pts=[[0,0],Vv,E,is],xs=pts.map(p=>p[0]),ys=pts.map(p=>p[1]);
  const x0=Math.min(...xs),x1=Math.max(...xs),y0=Math.min(...ys),y1=Math.max(...ys),m=48,mx=74,k=Math.min((W-2*mx)/Math.max(x1-x0,1e-9),(H-2*m)/Math.max(y1-y0,1e-9));
  const ox=(W-(x1-x0)*k)/2-x0*k,oy=(H+(y1-y0)*k)/2+y0*k,q=p=>[ox+p[0]*k,oy-p[1]*k],O=q([0,0]),pv=q(Vv),pe=q(E),pi=q(is);
  const lab=(p,o,t,cl)=>{const l=Math.hypot(p[0]-o[0],p[1]-o[1])||1,x=p[0]+(p[0]-o[0])/l*22,y=p[1]+(p[1]-o[1])/l*20+5;return T(Math.min(W-24,Math.max(24,x)),Math.min(H-8,Math.max(16,y)),t,cl+' b')};
  let s=L(10,O[1],W-10,O[1],'var(--line)',1.5);
  const d=ang(E);if(Math.abs(d)>3&&mag(E)>1){const r=34,a=d/2;s+=Pth(arc(...O,r,0,d),'none','var(--a)',3);const p=pol(...O,r+17,a);s+=T(p[0],p[1]+5,'δ','t-a b')}
  if(I&&Math.abs(th)>4){const r=58;s+=Pth(arc(...O,r,0,th),'none','var(--i)',2,'stroke-dasharray="4 5"');const p=pol(...O,r+14,th*.62);s+=T(p[0],p[1]+5,'θ','t-i b')}
  if(I)s+=arrow(...O,...pi,'var(--i)',4,13);
  s+=arrow(...O,...pv,'var(--v)',5,15);const flat=I&&Math.abs(th)<=4;if(flat)s+=arrow(...O,...pi,'var(--i)',5,15);if(I)s+=arrow(...pv,...pe,'var(--steel2)',4,13);s+=arrow(...O,...pe,'var(--e)',5,15);
  const md=[(pv[0]+pe[0])/2,(pv[1]+pe[1])/2],cen=[(O[0]+pv[0]+pe[0])/3,(O[1]+pv[1]+pe[1])/3];
  s+=lab(pe,O,sub_('E','f'),'t-e');if(I){s+=flat?T(pi[0]-8,O[1]+24,sub_('I','a'),'t-i b'):lab(pi,O,sub_('I','a'),'t-i');if(mag(jx)*k>40){const t=(mode==='gen'?'+':'−')+'jI<tspan dy="4" font-size="12">a</tspan><tspan dy="-4">X</tspan><tspan dy="4" font-size="12">s</tspan>';const l=Math.hypot(md[0]-cen[0],md[1]-cen[1])||1;let nx=-(pe[1]-pv[1]),ny=pe[0]-pv[0];const nl=Math.hypot(nx,ny)||1;nx/=nl;ny/=nl;if(nx*(md[0]-cen[0])+ny*(md[1]-cen[1])<0){nx=-nx;ny=-ny}const o=Math.abs(nx)*40+Math.abs(ny)*16;s+=T(Math.min(W-34,Math.max(34,md[0]+nx*o)),Math.max(16,md[1]+ny*o+5),t,'b')}}
  const Eu=E[1]>1,Ed=E[1]<-1,Iu=th>4,Id=th<-4,mid=(O[0]+pv[0])/2,VT=(x,y)=>T(x,y,sub_('V','t'),'t-v b');
  s+=flat?VT(pv[0]-10,O[1]+(Ed?-12:24)):!Id&&!Ed?VT(mid,O[1]+24):!Iu&&!Eu?VT(mid,O[1]-12):Eu&&Id?VT(pv[0]+16,O[1]+22):VT(pv[0]+20,O[1]-10);
  svg.innerHTML=s;return{E,jx}};
$$('[data-ph]').forEach(s=>{const [m,V,I,t,X]=s.dataset.ph.split(',');phasor(s,{mode:m,V:+V,I:+I,th:+t,X:+X})});

/* ---------- 4. labs ---------- */
/* hero machine */
{const el=$('#heroM'),X=220,Y=220;let s=C(X,Y,206,'var(--steel)','var(--steel2)',3)+C(X,Y,142,'#0b4d57','var(--steel2)',2);
 for(let i=0;i<24;i++){const p=pol(X,Y,164,i*15);s+=C(...p,14,'#0b4d57')+C(...p,12,'var(--cu)','none',0,`data-c="${i*15}"`)}
 s+=`<path id="hw" fill="var(--a)" opacity=".5"/><g id="hr">`
  +Pth(`M${X} ${Y-38}H${X+72}V${Y-66}Q${X+88} ${Y-74} ${X+98} ${Y-66}A118 118 0 0 1 ${X+98} ${Y+66}Q${X+88} ${Y+74} ${X+72} ${Y+66}V${Y+38}H${X}Z`,'var(--north)','#fff',2.5)+Pth(`M${X} ${Y-38}H${X-72}V${Y-66}Q${X-88} ${Y-74} ${X-98} ${Y-66}A118 118 0 0 0 ${X-98} ${Y+66}Q${X-88} ${Y+74} ${X-72} ${Y+66}V${Y+38}H${X}Z`,'var(--south)','#fff',2.5)
  +R(X+26,Y-54,34,108,'var(--cu)','#0b4d57',2,5)+R(X-60,Y-54,34,108,'var(--cu)','#0b4d57',2,5)+[0,1,2].map(i=>L(X+35+i*8,Y-52,X+35+i*8,Y+52,'#0b4d57',1.5)+L(X-51+i*8,Y-52,X-51+i*8,Y+52,'#0b4d57',1.5)).join('')+C(X,Y,20,'var(--steel)','#0b4d57',3)+'</g><g id="hf">'+arrow(X-140,Y,X+140,Y,'#fff',11,30)+arrow(X-139,Y,X+136,Y,'#3f7be0',6,23)+'</g><g id="hl"></g>';
 el.innerHTML=s;const hf=$('#hf'),hr=$('#hr'),hw=$('#hw'),hl=$('#hl'),coils=$$('[data-c]',el);let a=24,run=!calm,last=0;
 const paint=()=>{const d=+$('#h-d').value,r=a+d;hf.setAttribute('transform',`rotate(${-a} ${X} ${Y})`);hr.setAttribute('transform',`rotate(${-r} ${X} ${Y})`);
  hw.setAttribute('d',Math.abs(d)<1?'':`M${X} ${Y}L${pol(X,Y,134,a)}A134 134 0 0 ${d>0?0:1} ${pol(X,Y,134,r)}Z`);
  coils.forEach(o=>o.setAttribute('opacity',(.25+.75*Math.abs(Math.sin(rad(a-o.dataset.c)))).toFixed(2)));
  const p=pol(X,Y,94,r),q=pol(X,Y,94,r+180),m=pol(X,Y,126,a+d/2);
  hl.innerHTML=`<g font-size="22">${T(p[0],p[1]+8,'N','t-w b')+T(q[0],q[1]+8,'S','t-w b')+(Math.abs(d)>44?T(m[0],m[1]+8,'δ','t-w b'):'')}</g>`};
 const upd=()=>{const d=+$('#h-d').value,P=8.294*Math.sin(rad(Math.abs(d)));$('#h-do').textContent=(d>0?'+':d<0?'−':'')+Math.abs(d)+'°';
  read($('#h-read'),[['Mode',d>0?'Generator':d<0?'Motor':'No load'],['Power (Sheet 9 machine)',P.toFixed(1)+' kW','qp'],['Speed','1200 rpm']]);
  $('#h-say').textContent=d>0?'The shaft pushes the rotor ahead of the field, so the machine feeds power into the grid.':d<0?'The load holds the rotor behind the field, so the machine takes power from the grid.':'The rotor sits exactly on the field. No power is exchanged.';paint()};
 const tick=t=>{if(!run||!shown(el)){last=0;if(!run||!shown(el))return}a=(a+(last?Math.min(t-last,60):16)*.03)%360;last=t;paint();requestAnimationFrame(tick)};
 const go=()=>{if(run&&shown(el)){last=0;requestAnimationFrame(tick)}};
 let live=false;addEventListener('viewchange',()=>{if(!live&&shown(el)){live=true;go()}else if(!shown(el))live=false});
 const b=$('#h-pause');b.textContent=run?'Pause the machine':'Run the machine';b.onclick=()=>{run=!run;b.textContent=run?'Pause the machine':'Run the machine';if(run)go()};
 $('#h-d').addEventListener('input',upd);upd()}

/* speed calculator */
{let f=60;const u=()=>{const p=+$('#sp-p').value,n=120*f/p;$('#sp-po').textContent=p;read($('#sp-read'),[['Synchronous speed',n.toFixed(n%1?1:0)+' rpm'],['In rad/s',(2*PI*n/60).toFixed(2)],['120 × '+f+' ÷ '+p,'= '+n.toFixed(n%1?1:0)]])};seg('sp-f',v=>{f=+v;u()});$('#sp-p').oninput=u;u()}

/* phasor lab */
{const M={s9:{n:'Sheet 9 machine',V:254.034,I:13.1216,X:50.8},l6:{n:'Lecture example machine',V:5773.5,I:100,X:20}};
 const PRE=[['Lecture 6 example 1','l6','gen',100,0],['Sheet Q1','s9','gen',100,36.87],['Q1 at 0.8 lagging instead','s9','gen',100,-36.87],['Sheet Q2(b)','s9','mot',57.34,29.31],['Sheet Q2(d)','s9','mot',91.28,-24.68]];
 let mk='s9',mode='gen',I=100,th=36.87;
 $('#ph-pre').innerHTML=PRE.map((p,i)=>`<button data-i="${i}">${p[0]}</button>`).join('');
 const set=seg('ph-mode',v=>{mode=v;u()});
 const u=()=>{const m=M[mk],Ia=m.I*I/100,{E}=phasor($('#phSvg'),{mode,V:m.V,I:Ia,th,X:m.X}),d=ang(E),e=mag(E),P=3*m.V*Ia*Math.cos(rad(th)),ld=Math.abs(th)<.3?'unity':th>0?'leading':'lagging';
  $('#ph-io').textContent=Ia.toFixed(2)+' A';$('#ph-to').textContent=(th>0?'+':th<0?'−':'')+Math.abs(th).toFixed(1)+'° '+ld;
  read($('#ph-read'),[['Excitation voltage',fmt(e,1)+'V','qe'],['Power angle δ',Math.abs(d).toFixed(1)+'°','qa'],['Power factor',Math.cos(rad(th)).toFixed(3)+' '+ld,'qi'],['Electrical power',fmt(P,1)+'W','qp']]);
  const over=E[0]>m.V*1.002,un=E[0]<m.V*.998;$('#ph-say').innerHTML=(over?`<b>Overexcited:</b> the part of ${K('\\Ef')} along ${K('\\Vt')} is longer than ${K('\\Vt')}. `:un?`<b>Underexcited:</b> the part of ${K('\\Ef')} along ${K('\\Vt')} is shorter than ${K('\\Vt')}. `:'<b>Normal excitation.</b> ')+(over?(mode==='gen'?'A generator then supplies lagging current.':'A motor then draws leading current.'):un?(mode==='gen'?'A generator then supplies leading current.':'A motor then draws lagging current.'):'The current is in phase with the voltage.')+` Machine: ${m.n}.`};
 $('#ph-pre').onclick=e=>{const b=e.target.closest('button');if(!b)return;[,mk,mode,I,th]=PRE[b.dataset.i];set(mode);$('#ph-i').value=I;$('#ph-t').value=th;$$('#ph-pre button').forEach(x=>x.setAttribute('aria-pressed',x===b));u()};
 $('#ph-i').oninput=e=>{I=+e.target.value;$$('#ph-pre button').forEach(x=>x.removeAttribute('aria-pressed'));u()};$('#ph-t').oninput=e=>{th=+e.target.value;$$('#ph-pre button').forEach(x=>x.removeAttribute('aria-pressed'));u()};
 $('#ph-pre button:nth-child(2)').setAttribute('aria-pressed','true');u()}

/* power-angle curve */
const paDraw=(svg,E,P,mx=11)=>{const k=3*254.034/50.8/1000,Pm=k*E,x=d=>52+d/180*396,y=p=>262-p/mx*226;let d='';for(let i=0;i<=180;i+=3)d+=(i?'L':'M')+x(i).toFixed(1)+' '+y(Pm*Math.sin(rad(i))).toFixed(1);
  const ok=P<=Pm,a=ok?deg(Math.asin(P/Pm)):90;let s=R(x(90),30,x(180)-x(90),232,'var(--e)','none',0).replace('<rect','<rect opacity=".12"');
  s+=L(52,262,452,262)+L(52,30,52,262);for(const t of [0,45,90,135,180])s+=L(x(t),262,x(t),267)+T(x(t),284,t+'°','s');for(const t of [0,2,4,6,8,10])s+=L(47,y(t),52,y(t))+T(42,y(t)+5,t,'s','end');
  s+=T(52,20,'P (kW)','s')+T(250,304,'Power angle δ','t-a b')+T(x(135),50,'Falls out of step','t-e s b')+Pth(d,'none','var(--p)',4)+L(52,y(P),448,y(P),'var(--ink)',2,'stroke-dasharray="7 6"')+T(446,y(P)-8,'Load','s b','end');
  if(ok)s+=L(x(a),y(P),x(a),262,'var(--a)',3)+C(x(a),y(P),8,'var(--a)','var(--bg)',2);svg.innerHTML=s;return{ok,a,Pm}};
{const u=()=>{const E=+$('#pa-e').value,P=+$('#pa-p').value;$('#pa-eo').textContent=E+' V';$('#pa-po').textContent=P.toFixed(2)+' kW';const r=paDraw($('#paSvg'),E,P);
  $('#pa-say').innerHTML=r.ok?(r.Pm-P<.04?`The curve only just reaches the load. This is the <b>minimum excitation</b> for ${P.toFixed(2)} kW, and also the <b>maximum power</b> for ${E} V.`:`With ${E} V of excitation, the peak is ${r.Pm.toFixed(2)} kW. A ${P.toFixed(2)} kW load settles at <b class="qa" style="white-space:nowrap">δ = ${r.a.toFixed(1)}°</b>.`):`The load is above the ${r.Pm.toFixed(2)} kW peak. No angle can carry it, so the machine <b>loses synchronism</b>. Raise the excitation or cut the load.`};
 $('#pa-e').oninput=$('#pa-p').oninput=u;$('#pa-pre').innerHTML='<button data-e="553" data-p="5">Sheet Q2(a)</button><button data-e="553" data-p="8.29">Q2(c): maximum power</button><button data-e="334" data-p="5">Q3 idea: minimum excitation</button>';
 $('#pa-pre').onclick=e=>{const b=e.target.closest('button');if(b){$('#pa-e').value=b.dataset.e;$('#pa-p').value=b.dataset.p;u()}};u()}

/* the two principles */
{const base=()=>R(20,60,96,120,'var(--north)','none',0,6)+T(68,128,'N','t-w b')+R(344,60,96,120,'var(--south)','none',0,6)+T(392,128,'S','t-w b')+[80,120,160].map(y=>arrow(124,y,336,y,'var(--line)',2,9)).join('')+T(230,26,'Magnetic field, N to S','t-m s');
 const wire=(y,dir)=>C(230,y,17,'var(--cu)','var(--ink)',2)+(dir>0?C(230,y,5,'var(--ink)'):dir<0?L(222,y-8,238,y+8,'var(--ink)',3)+L(238,y-8,222,y+8,'var(--ink)',3):'');
 const G=$('#fxG'),Mo=$('#fxM');
 const g=(y,n)=>{G.innerHTML=base()+wire(y,n>.05?-1:n<-.05?1:0)+(Math.abs(n)>.05?arrow(262,120,262,n>0?84:156,'var(--ink)',4,12)+T(276,n>0?82:168,'motion','s','start'):'')+Pth('M180 222A50 50 0 0 1 280 222Z','var(--bg)','var(--ink)',2)+L(230,220,...pol(230,220,40,90-n*58),'var(--e)',4)+T(300,218,Math.abs(n)>.05?'Voltage!':'0 V','t-e b','start')};
 const m=(y,d)=>{Mo.innerHTML=base()+wire(y,d)+(d?arrow(262,y,262,y-d*42,'var(--p)',5,14)+T(276,y-d*30+5,'force','t-p b','start'):'')+T(230,216,d?(d>0?'Dot: current towards you':'Cross: current away from you'):'No current, no force','t-i b')};
 let id=0;const play=(fn,dir,reset)=>{const me=++id,t0=performance.now();if(calm){fn(1,dir);return}const f=t=>{if(me!==id)return;const p=Math.min((t-t0)/900,1);fn(p,dir);if(p<1)requestAnimationFrame(f);else setTimeout(()=>me===id&&reset(),700)};requestAnimationFrame(f)};
 const gf=(p,d)=>g(120-d*44*(1-Math.cos(p*2*PI))/2*(p<.5?1:1),d*Math.sin(p*2*PI)),mf=(p,d)=>m(120-d*46*(1-(1-p)**2),d);
 document.addEventListener('click',e=>{const k=e.target.dataset?.fx;if(!k)return;const d=k[1]==='u'?1:-1;k[0]==='g'?play(calm?(p,d)=>g(100,d):gf,d,()=>g(120,0)):play(mf,d,()=>m(120-d*46,d))});g(120,0);m(120,0)}

/* construction */
{const PT={stator:['Stator poles','The stationary field magnets, N and S. The number of poles p is counted here.'],rotor:['Rotor coils','The armature winding, laid in slots on the rotor. The voltage is induced here.'],comm:['Commutator','A ring of copper segments fixed to the shaft. It reverses the coil connections at the right instant, so the outside current stays direct.'],brush:['Brushes','Stationary carbon blocks that press on the commutator. They carry the DC current in and out.'],shaft:['Shaft','The rotating bar. A prime mover drives it in a generator. It drives the load in a motor.']};
 const g=(k,s)=>`<g data-part="${k}">${s}</g>`;let core='';for(let i=0;i<9;i++)core+=L(236+i*18,118,248+i*18,222,'var(--cu)',7);
 $('#ptSvg').innerHTML=g('shaft',R(20,158,430,24,'var(--steel2)','var(--ink)',2,4)+T(52,206,'Shaft','b'))
 +g('stator',R(212,24,214,24,'var(--steel)','var(--ink)',2)+R(212,292,214,24,'var(--steel)','var(--ink)',2)+R(240,48,158,50,'var(--north)','var(--ink)',2)+R(240,242,158,50,'var(--south)','var(--ink)',2)+T(319,80,'N','t-w b')+T(319,274,'S','t-w b')+T(204,42,'Stator poles','b','end'))
 +g('rotor',R(226,108,186,124,'var(--steel)','var(--ink)',2,4)+core+Pth('M226 124Q196 134 178 152M226 216Q196 206 178 188','none','var(--cu)',6)+T(442,126,'Rotor','b')+T(442,145,'coils','b'))
 +g('comm',R(122,136,58,68,'var(--cu)','var(--ink)',2)+[0,1,2,3].map(i=>L(122,150+i*14,180,150+i*14,'var(--ink)',2)).join('')+T(151,284,'Commutator','b')+L(151,268,151,206,'var(--ink)',1.5))
 +g('brush',R(137,102,28,34,'var(--ink)')+R(137,204,28,34,'var(--ink)')+L(151,102,151,76,'var(--e)',4)+T(96,98,'Brushes','b')+T(151,68,'+','b'));
 $('#pt-btn').innerHTML=Object.entries(PT).map(([k,v])=>`<button data-k="${k}">${v[0]}</button>`).join('');
 const sel=k=>{$$('#pt-btn button').forEach(b=>b.setAttribute('aria-pressed',b.dataset.k===k));$$('[data-part]').forEach(x=>x.classList.toggle('dim',!!k&&x.dataset.part!==k));$('#pt-say').innerHTML=k?`<b>${PT[k][0]}</b><p>${PT[k][1]}</p>`:'<b>How they work together</b><p>The stator poles make the field. The rotor coils turn inside it, so a voltage is induced in them. The commutator and brushes bring it out as DC.</p>'};
 $('#pt-btn').onclick=e=>{const b=e.target.closest('button');if(b)sel(b.getAttribute('aria-pressed')==='true'?null:b.dataset.k)};sel(null)}

/* commutator */
{const el=$('#cmSvg'),X=120,Y=118;let a=30,n=1,run=!calm,last=0;
 const out=t=>{let m=0;for(let k=0;k<n;k++)m=Math.max(m,Math.abs(Math.cos(rad(t+k*180/n))));return m};
 const draw=()=>{let s=R(4,64,34,108,'var(--north)','none',0,5)+T(21,124,'N','t-w b')+R(202,64,34,108,'var(--south)','none',0,5)+T(219,124,'S','t-w b')+C(X,Y,74,'none','var(--line)',2);
  for(let k=1;k<n;k++){const p=pol(X,Y,66,a+k*180/n),q=pol(X,Y,66,a+k*180/n+180);s+=C(...p,6,'var(--cu)').replace('<circle','<circle opacity=".4"')+C(...q,6,'var(--cu)').replace('<circle','<circle opacity=".4"')}
  const p=pol(X,Y,66,a),q=pol(X,Y,66,a+180);
  s+=L(...p,...pol(X,Y,28,a),'var(--v)',4)+L(...q,...pol(X,Y,28,a+180),'var(--e)',4)+C(...p,12,'var(--v)','var(--ink)',2)+C(...q,12,'var(--e)','var(--ink)',2)
  +Pth(arc(X,Y,26,a-82,a+82),'none','var(--v)',9)+Pth(arc(X,Y,26,a+98,a+262),'none','var(--e)',9)+R(X+31,Y-8,14,16,'var(--ink)')+R(X-45,Y-8,14,16,'var(--ink)')+T(X,214,'Brushes stay still,','s')+T(X,232,'ring turns','s');
  const px=t=>250+t/540*206,pl=(fn,y,col)=>{let d='';for(let t=0;t<=540;t+=4)d+=(t?'L':'M')+px(t).toFixed(1)+' '+(y-fn(t)*42).toFixed(1);return L(250,y,456,y,'var(--line)',2)+Pth(d,'none',col,3)};
  const co=t=>Math.cos(rad(t)),t=a%360;s+=T(250,24,'Inside one coil: AC','b','start')+pl(co,84,'var(--v)')+C(px(t),84-co(t)*42,6,'var(--v)','var(--bg)',2)+T(250,170,'At the brushes: DC','b','start')+pl(out,232,'var(--e)')+C(px(t),232-out(t)*42,6,'var(--e)','var(--bg)',2);
  s+=T(20,288,'Brush voltage right now','t-m','start')+R(20,300,436,26,'var(--soft)','var(--steel2)',1.5)+R(20,300,436*out(a),26,'var(--e)')+T(20,350,'Coil voltage right now','t-m','start')+R(20,362,436,26,'var(--soft)','var(--steel2)',1.5);const w=218*co(a);s+=R(w<0?238+w:238,362,Math.abs(w),26,'var(--v)')+L(238,358,238,392);
  el.innerHTML=s};
 const say=()=>$('#cm-say').innerHTML=n===1?'<b>One coil:</b> the output never reverses, but it drops to zero twice a turn.':n===3?'<b>Three coils:</b> the brushes always meet the coil with the highest voltage, so the dips fill in.':'<b>Twelve coils:</b> almost flat. This is why real machines have many segments.';
 const tick=t=>{if(!run||!shown(el)){live=false;return}a=(a+(last?Math.min(t-last,60):16)*.05)%360;last=t;draw();requestAnimationFrame(tick)};let live=false;
 const go=()=>{if(run&&!live&&shown(el)){live=true;last=0;requestAnimationFrame(tick)}};addEventListener('viewchange',go);
 seg('cm-n',v=>{n=+v;say();draw()});const b=$('#cm-pause');b.textContent=run?'Pause':'Run';b.onclick=()=>{run=!run;b.textContent=run?'Pause':'Run';go()};say();draw()}

/* induced voltage calculator */
{let w='lap';const u=()=>{const p=+$('#ea-p').value,z=+$('#ea-z').value,n=+$('#ea-n').value,f=+$('#ea-f').value,a=w==='lap'?p:2,Ke=p/a*z/60,E=Ke*n*f/1000;
  $('#ea-po').textContent=p;$('#ea-zo').textContent=z;$('#ea-no').textContent=n+' rpm';$('#ea-fo').textContent=f+' mWb';
  setEq($('#ea-eq'),`\\begin{gathered}a=${a},\\quad K_e=\\dfrac{${p}}{${a}}\\times\\dfrac{${z}}{60}=${+Ke.toFixed(3)}\\\\[6pt]\\Ea=${+Ke.toFixed(3)}\\times${n}\\times${(f/1000).toFixed(3)}=${E.toFixed(1)}\\text{ V}\\end{gathered}`)};
 seg('ea-w',v=>{w=v;u()});for(const k of 'pznf')$('#ea-'+k).oninput=u;u()}

/* three connections */
{let ty='sep',mo='gen';const u=()=>{const g=mo==='gen',y=56,b=240,ax=230;let s='';
  const box=R(42,108,52,80,'var(--bg)','var(--ink)',2,4)+T(68,144,g?'Load':'DC','b s')+(g?'':T(68,162,'supply','b s'));
  const arm=C(ax,148,38,'var(--bg)','var(--e)',3)+T(ax,154,sub_('E','a'),'t-e b')+R(ax-12,102,24,10,'var(--ink)')+R(ax-12,184,24,10,'var(--ink)')+T(ax+20,106,'+','b','start')+T(ax+20,200,'−','b','start');
  if(ty==='ser')s+=Pth(`M68 108V${y}H112`)+coil(112,y,4,18,'h','var(--cu)')+Pth(`M184 ${y}H${ax}V102M${ax} 194V${b}H68V188`)+T(148,y-20,'Series field, '+'R<tspan dy="4" font-size="12">sr</tspan>','b s');
  else s+=Pth(`M68 108V${y}H${ax}V102M${ax} 194V${b}H68V188`);
  s+=box+arm;
  if(ty==='sh')s+=Pth(`M${ax} ${y}H380V104M380 192V${b}H${ax}`)+coil(380,104,4,22,'v','var(--cu)')+T(408,142,'Shunt','b s','start')+T(408,160,'field R<tspan dy="4" font-size="12">f</tspan>','b s','start')+arrow(330,y,356,y,'var(--i)',5,14)+T(342,y-14,sub_('I','f'),'t-i b')+`<path class="flow" d="M${ax+8} ${y+8}H373V100M373 196V${b-8}H${ax+8}"/>`;
  if(ty==='sep')s+=Pth(`M330 104V${y}H430V132M430 159V${b}H330V192`)+coil(330,104,4,22,'v','var(--cu)')+L(412,132,448,132,'var(--ink)',3)+L(421,141,439,141,'var(--ink)',5)+L(412,150,448,150,'var(--ink)',3)+L(421,159,439,159,'var(--ink)',5)+T(326,154,'Field','b s','end').replace('326','322')+T(380,b+24,'Separate DC source','b s')+arrow(394,y,368,y,'var(--i)',5,14)+T(380,y-14,sub_('I','f'),'t-i b')+`<path class="flow" d="M423 130V${y+8}H337V100M337 196V${b-8}H423V162"/>`;
  const tx=ty==='ser'?90:140;s+=(g?arrow(tx+14,y,tx-14,y,'var(--i)',5,14):arrow(tx-14,y,tx+14,y,'var(--i)',5,14))+T(tx,y-14,sub_('I','t'),'t-i b');
  s+=(g?arrow(ax,96,ax,68,'var(--i)',5,14):arrow(ax,66,ax,94,'var(--i)',5,14))+T(ax-24,90,sub_('I','a'),'t-i b');
  s+=arrow(18,132,18,66,'var(--v)',2,10)+arrow(18,164,18,232,'var(--v)',2,10)+T(20,154,sub_('V','t'),'t-v b');
  s+=`<path class="flow" d="${g?`M${ax-8} 98V${y+8}H76V104M76 192V${b-8}H${ax-8}V198`:`M76 104V${y+8}H${ax-8}V98M${ax-8} 198V${b-8}H76V192`}"/>`;
  s+=T(150,b+24,g?'Armature pushes current out':'Supply pushes current in','t-m s')+T(150,b+44,ty==='sep'?'':'Self-excited','t-m s');$('#cnSvg').innerHTML=s;
  const sg=g?'+':'-';const D={sep:['Separately excited','The field on the stator has its own DC source, such as a battery. The field current does not depend on the armature circuit.',[`\\Ea=\\Vt${sg}\\Ia R_a`,'\\It=\\Ia'].concat(g?['\\Vt=\\It R_L']:[]),''],
   ser:['Series excited','The machine excites itself. The field coil sits in the armature path, so one current runs through everything.',[`\\Ea=\\Vt${sg}\\Ia(R_a+R_{sr})`,'\\It=\\Ifd=\\Ia'],'<div class="note trap"><b>Add the two resistances</b><p>The common slip is to leave the series field out of the drop and out of the copper loss.</p></div>'],
   sh:['Shunt excited','The machine excites itself. The field coil is across the terminals, so it sees the full terminal voltage.',[`\\Ea=\\Vt${sg}\\Ia R_a`,'\\Ifd=\\dfrac{\\Vt}{R_f}',g?'\\It=\\Ia-\\Ifd':'\\It=\\Ia+\\Ifd'],g?'<div class="note tip"><b>Read it at the top node</b><p>The armature current splits. Part feeds the field and the rest goes to the load.</p></div>':'<div class="note slide"><b>Motor: the currents add</b><p>The supply current splits between armature and field. Slide 12 lists only the generator form, and slide 18 uses it for a motor.</p></div>']}[ty];
  $('#cn-h').textContent=D[0]+(g?' generator':' motor');$('#cn-say').textContent=D[1];$('#cn-eq').innerHTML=D[2].map(x=>EQ(x)).join('');$('#cn-note').innerHTML=D[3]};
 seg('cn-type',v=>{ty=v;u()});seg('cn-mode',v=>{mo=v;u()});u()}

/* clue words */
const WORDS=[['Alternator','Generator, so the sign is +'],['At rated output','Use the kVA rating: $\\Ia = S_r/(\\sqrt3\\,\\VL)$'],['Unity power factor','$\\tht = 0^\\circ$'],['0.8 leading','$\\Ia\\angle{+36.87^\\circ}$'],['0.8 lagging','$\\Ia\\angle{-36.87^\\circ}$'],['Same excitation','$|\\Ef|$ stays the same, $\\dl$ changes'],['Effective resistance neglected','$R_a = 0$, so there is no copper loss'],['Mechanical output is 5 kW, no losses given','$\\Pd=\\Pm=5000$ W'],['Input power at the prime mover shaft','This is $\\Pm$, and for a generator $\\Pd=\\Pm-\\Prot$'],['Maximum power or torque','$\\sin\\dl=1$'],['Minimum excitation voltage','$\\sin\\dl=1$, then solve for $\\Ef$'],['Delivers current to a load','Generator'],['A 250 V, 12 kW motor','12 kW is $\\Pout$, not $\\Pin$'],['Lap wound','$a = p$'],['Wave wound','$a = 2$'],['Shunt','$\\Ifd=\\Vt/R_f$'],['Series','Use $R_a+R_{sr}$, with one current everywhere'],['Total efficiency','$\\eta=\\Pout/\\Pin$, and list every loss']];
$('#words').innerHTML=WORDS.map(([a,b])=>`<tr><th>${esc(a)}</th><td>${b.split('$').map((x,i)=>i%2?K(x):esc(x)).join('')}</td></tr>`).join('');

/* ---------- 5. sheet answers ---------- */
const checkMsg=(v,t,hint)=>v===null?'<span class="no">Type a number first.</span>':near(v,t)?'<span class="ok">Correct.</span>':near(-v,t)?'<span class="no">Right size, wrong sign.</span> Give the magnitude.':near(v,t*S3)||near(v,t/S3)?'<span class="no">You are off by √3.</span> Check line and phase voltage.':near(v,t*1000)||near(v,t/1000)?'<span class="no">You are off by 1000.</span> Check the units.':hint?hint:'<span class="no">Not yet.</span> Go back over the sign, the phase voltage and the angle, then try again.';
const saved=store.get('sheet',{});
$$('.try').forEach(e=>{const {id,ans,u,l,hint}=e.dataset;e.innerHTML=`<label for="${id}-in">${mix(l)}</label><span class="in"><input type="text" inputmode="decimal" id="${id}-in" autocomplete="off"><span>${u}</span></span><button>Check</button><p class="msg" aria-live="polite" hidden></p>`;
  const i=$('input',e),m=$('.msg',e);i.value=saved[id]||'';const go=()=>{const v=num(i.value);let h='';if(hint&&v!==null){const [x,t]=hint.split(':');if(near(Math.abs(v),+x))h='<span class="no">Close.</span> '+esc(t)}m.hidden=false;m.innerHTML=checkMsg(v,+ans,h&&!near(v,+ans)?h:'');if(h&&!near(v,+ans))m.innerHTML=h;saved[id]=i.value;store.set('sheet',saved)};
  $('button',e).onclick=go;i.onkeydown=x=>{if(x.key==='Enter')go()}});

/* ---------- 6. games ---------- */
const best=(k,v)=>{const b=Math.max(store.get('best-'+k,0),v);store.set('best-'+k,b);return b};
/* sign sprint */
{const Q=[['A synchronous alternator. E_f = V_t ? jI_aX_s','+','−',0,'Alternator means generator, so plus.'],['A synchronous motor. E_f = V_t ? jI_aX_s','+','−',1,'In a motor the drop is subtracted.'],['A DC generator. E_a = V_t ? I_aR_a','+','−',0,'The emf must cover the drop.'],['A DC motor. E_a = V_t ? I_aR_a','+','−',1,'The supply covers the drop, so E_a is smaller.'],
 ['Generator shaft power. P_m = P_d ? P_rot','+','−',0,'The shaft feeds the friction too.'],['Motor shaft power. P_m = P_d ? P_rot','+','−',1,'Friction takes its share before the load.'],['Which voltage goes in I_a = S_r / (√3 V)?','Line','Phase',0,'The one exception: use it as given.'],['Which voltage goes in E_f = V_t ± jI_aX_s?','Line','Phase',1,'The circuit is per phase.'],['Which voltage goes in P_d = 3E_fV_t sinδ / X_s?','Line','Phase',1,'The 3 already counts the phases.'],
 ['Lap winding with 6 poles. How many parallel paths?','2','6',1,'Lap: a = p.'],['Wave winding with 6 poles. How many parallel paths?','2','6',0,'Wave: always a = 2.'],['Power factor 0.8 leading. The current angle is','+36.87°','−36.87°',0,'Leading is positive.'],['Power factor 0.8 lagging. The current angle is','+36.87°','−36.87°',1,'Lagging is negative.'],
 ['The angle between V_t and E_f','δ','θ',0,'δ is the power angle.'],['The angle between V_t and I_a','δ','θ',1,'θ is the power factor angle.'],['In a synchronous motor, the rotor is … the field','Ahead of','Behind',1,'The load holds it back.'],['In a DC motor, which is larger?','E_a','V_t',1,'E_a = V_t − I_aR_a.'],['In a DC generator, which is larger?','E_a','V_t',0,'E_a = V_t + I_aR_a.'],
 ['Minimum excitation means','sin δ = 1','sin δ = 0',0,'The curve’s peak just reaches the load.'],['Rotor with a uniform air gap','Cylindrical','Salient',0,'A smooth cylinder.'],['Rotor with concentrated windings','Cylindrical','Salient',1,'One coil on each pole.'],['The rotor of a synchronous machine is fed with','AC','DC',1,'The stator takes the AC.'],['Speed is in rad/s. Use','K_e','K_T',1,'K_T carries the 2π.'],['Speed is in rpm. Use','K_e','K_T',0,'K_e carries the 60.'],
 ['Shunt generator. I_t = I_a ? I_f','+','−',1,'The armature feeds the field and the load.'],['Series machine. The field current equals','I_a','V_t/R_f',0,'One path, one current.'],['Shunt machine. The field current equals','I_a','V_t/R_f',1,'The field sits across the terminals.'],['An overexcited synchronous motor draws current that is','Leading','Lagging',0,'This is how a motor can correct power factor.'],['"250 V, 12 kW motor". 12 kW is the','Input','Output',1,'Motor ratings are shaft output.'],['A 440 V, Y-connected machine. V_t per phase is','254 V','440 V',0,'440 ÷ √3.']];
 const el=$('#sprint'),f=s=>esc(s).replace(/_(rot|[a-zA-Z])/g,'<sub>$1</sub>');let left,sc,deck,cur,tm;
 const idle=t=>{el.innerHTML=`<div class="score"><span>Best <b>${store.get('best-sprint',0)}</b></span></div><div class="card">${t}</div><button id="sp-go">Start 60 seconds</button>`;$('#sp-go').onclick=start};
 const next=m=>{if(!deck.length)deck=shuffle(Q);cur=deck.pop();el.innerHTML=`<div class="score"><span>Score <b>${sc}</b></span><span>Time <b id="sp-t">${left.toFixed(0)}</b> s</span></div><div class="card"><span>${f(cur[0])}</span></div><div class="pick"><button data-a="0">${f(cur[1])}</button><button data-a="1">${f(cur[2])}</button></div><p aria-live="polite">${m||'&nbsp;'}</p>`};
 const start=()=>{left=60;sc=0;deck=shuffle(Q);next();clearInterval(tm);tm=setInterval(()=>{if(!shown(el))return;left-=.25;const t=$('#sp-t');if(t)t.textContent=Math.max(0,Math.ceil(left));if(left<=0){clearInterval(tm);const b=best('sprint',sc);idle(`You scored ${sc}. ${sc>=20?'Ready for the exam.':sc>=12?'Good. Aim for 20.':'Read the rules sheet, then try again.'}`)}},250)};
 el.addEventListener('click',e=>{const b=e.target.closest('[data-a]');if(!b)return;const ok=+b.dataset.a===cur[3];if(ok)sc++;else left-=3;next(ok?'<span class="ok">Correct.</span>':`<span class="no">The answer was ${f(cur[1+cur[3]])}.</span> ${f(cur[4])}`)});idle('Decide fast, but read every word.')}

/* keep it in step */
{const el=$('#stepg');let on=false,E,P,tP,heat,t,last,nx;
 el.innerHTML=`<div class="score"><span>In step for <b id="ks-t">0</b> s</span><span>Best <b id="ks-b">${store.get('best-step',0)}</b> s</span></div><svg id="ks-s" viewBox="0 0 470 310" role="img" aria-label="Live power-angle curve"></svg><div class="ctl"><label for="ks-e">Excitation</label><output id="ks-eo"></output><input type="range" id="ks-e" min="200" max="720" value="450"></div><div class="ctl"><label>Field winding temperature</label><output id="ks-h"></output></div><div class="bar"><i id="ks-hb"></i></div><p id="ks-m" aria-live="polite">Safe excitation is up to 560 V. Above that the winding heats up.</p><button id="ks-go">Start the pump</button>`;
 const show=()=>{const r=paDraw($('#ks-s'),E,P);$('#ks-eo').textContent=E+' V';$('#ks-h').textContent=heat.toFixed(0)+'%';$('#ks-hb').style.width=heat+'%';$('#ks-t').textContent=t.toFixed(0);return r};
 const end=m=>{on=false;const b=best('step',Math.floor(t));$('#ks-b').textContent=b;$('#ks-m').innerHTML=`<span class="no">${m[0]}</span> ${m[1]}`;$('#ks-go').textContent='Restart the pump';$('#ks-go').hidden=false};
 const tick=n=>{if(!on)return;if(!shown(el)){end(['Stopped.','You left the page.']);return}const dt=Math.min((n-last)/1000,.1);last=n;t+=dt;if((nx-=dt)<=0){nx=2.2+Math.random()*2.2;const hi=Math.min(5+t*.09,9.6);tP=1.5+Math.random()*(hi-1.5);if(Math.random()<.35)tP=hi}P+=(tP-P)*Math.min(dt*(1.1+t*.012),1);
  heat=Math.max(0,heat+dt*(E>560?(E-560)*.16:E<480?-9:-3));const r=show();if(!r.ok||r.a>89.5)return end(['Out of step.',`The load reached ${P.toFixed(1)} kW, but ${E} V can only hold ${r.Pm.toFixed(1)} kW. That is sin δ passing 1.`]);if(heat>=100)return end(['Field burned out.','High excitation gives a small angle, but the rotor winding pays for it. Bring it down when the load is light.']);
  $('#ks-m').innerHTML=r.a>70?`<span class="no">δ = ${r.a.toFixed(0)}°.</span> Raise the excitation.`:`δ = ${r.a.toFixed(0)}°. ${E>560?'The winding is heating.':'Steady.'}`;requestAnimationFrame(tick)};
 $('#ks-e').oninput=e=>{E=+e.target.value;if(!on)show()};E=450;P=3;heat=0;t=0;show();
 $('#ks-go').onclick=()=>{on=true;t=0;heat=0;P=2;tP=4;nx=2.5;E=+$('#ks-e').value;$('#ks-go').hidden=true;last=performance.now();requestAnimationFrame(tick)}}

/* build the equation: □ marks a slot, filled in order */
{const B=[['Synchronous generator emf','\\Ef=□\\;□\\;j\\Ia□',['\\Vt','+','X_s'],['-','R_a','\\dl']],['Rated armature current','\\Ia=\\dfrac{□}{□\\,□}',['S_r','\\sqrt3','\\VL'],['3','\\Ef','\\Pd']],['Developed power of a synchronous machine','\\Pd=\\dfrac{□\\,\\Ef\\Vt}{□}□',['3','X_s','\\sin\\dl'],['\\cos\\tht','R_a','\\sqrt3']],['Electrical power of a synchronous machine','\\Pe=□\\,\\Vt\\,□\\,□',['3','\\Ia','\\cos\\tht'],['\\sin\\dl','\\sqrt3','\\Ef']],['Synchronous speed','n_s=\\dfrac{□\\,□}{□}',['120','f_s','p'],['60','2\\pi','a']],
 ['Series DC motor emf','\\Ea=\\Vt□□(R_a+□)',['-','\\Ia','R_{sr}'],['+','R_f','\\Ifd']],['DC torque constant','K_T=\\dfrac{□}{□}\\times\\dfrac{z}{□}',['p','a','2\\pi'],['60','n','\\varphi']],['DC voltage constant','K_e=\\dfrac{□}{□}\\times\\dfrac{z}{□}',['p','a','60'],['2\\pi','120','\\omega_r']],['Generator shaft power','\\Pm=□□□',['\\Pd','+','\\Prot'],['-','\\Pcu','\\Vt']],['Load current of a shunt generator','\\It=□□\\dfrac{□}{R_f}',['\\Ia','-','\\Vt'],['+','\\Ea','R_a']]];
 const el=$('#build');let o,i,got,sl,tiles;
 const draw=m=>{const [n,f,ans]=B[o[i]];let k=0;const tex=f.replace(/□/g,()=>{const x=k++;return x<got?`{${ans[x]}}`:`\\boxed{\\phantom{X}${x===got?'\\!?\\,':'\\;'}}`});
  el.innerHTML=`<div class="score"><span>Equation <b>${i+1}</b> of 10</span><span>Mistakes <b>${sl}</b></span></div><h3>${n}</h3><div class="build">${K(tex,true)}</div>${got<ans.length?`<div class="bank">${tiles.map((t,j)=>`<button data-j="${j}" ${t[1]?'disabled':''}>${K(t[0])}</button>`).join('')}</div>`:`<button data-n>${i<9?'Next equation':'See the result'}</button>`}<p aria-live="polite">${m||'&nbsp;'}</p>`};
 const load=()=>{const [, ,a,x]=B[o[i]];got=0;tiles=shuffle([...a,...x]).map(t=>[t,0]);draw()};
 const start=()=>{o=shuffle(B.map((_,j)=>j));i=0;sl=0;load()};
 el.onclick=e=>{const b=e.target.closest('button');if(!b)return;if(b.dataset.r!==undefined)return start();if(b.dataset.n!==undefined){if(++i>=10){el.innerHTML=`<div class="card">${sl===0?'All ten, no mistakes.':`All ten built with ${sl} mistake${sl>1?'s':''}.`}</div><button data-r>Build them again</button>`;return}return load()}
  const t=tiles[b.dataset.j],a=B[o[i]][2];if(t[0]===a[got]){t[1]=1;got++;draw(got===a.length?'<span class="ok">Built.</span>':'')}else{sl++;draw('<span class="no">That tile doesn’t go in this box.</span>')}};start()}

/* route the power */
{const el=$('#route'),N={in:'Input P_in',cu:'Copper loss P_cu',d:'Developed P_d',rot:'Rotational loss P_rot',out:'Output P_out'},f=s=>s.replace(/_(\w+)/,'<sub>$1</sub>');let m,seqn,st,tl,v,ask,done=0;
 const start=()=>{m=Math.random()<.5?'mot':'gen';seqn=m==='mot'?['in','cu','d','rot','out']:['in','rot','d','cu','out'];st=0;tl=shuffle(seqn);const i=(20+Math.random()*80|0)*100,cu=(2+Math.random()*7|0)*i/100,rot=(1+Math.random()*4|0)*i/100;v={in:i,cu,rot,d:m==='mot'?i-cu:i-rot,out:i-cu-rot};ask=pick(['d','out','in']);draw()};
 const draw=(msg='')=>{const lost=k=>k==='cu'||k==='rot';el.innerHTML=`<div class="score"><span>Machine <b>${m==='mot'?'Motor':'Generator'}</b></span><span>Solved <b>${done}</b></span></div><div class="bank" style="min-height:60px">${seqn.slice(0,st).map(k=>`<span style="padding:11px 13px;border-radius:5px;color:var(--bg);background:var(--${lost(k)?'e':'p'});font:600 17px var(--head)">${f(N[k])}</span>`).join('')||'<span class="t">Where does the power enter?</span>'}</div>`+(st<5?`<div class="bank">${tl.map(k=>`<button data-k="${k}" ${seqn.indexOf(k)<st?'disabled':''}>${f(N[k])}</button>`).join('')}</div>`:`<p>${seqn.filter(k=>k!==ask).filter(k=>ask==='in'?k!=='d':ask==='d'?k!=='out':k!=='d').map(k=>f(N[k])+' = <b>'+v[k]+' W</b>').join(', ')}. Find <b>${f(N[ask])}</b>.</p><div class="row"><input type="text" inputmode="decimal" id="rt-in" aria-label="Missing power in watts" style="max-width:180px"><span>W</span><button data-c>Check</button></div>`)+`<p aria-live="polite">${msg||'&nbsp;'}</p>`};
 el.onclick=e=>{const b=e.target.closest('button');if(!b)return;if(b.dataset.k){if(b.dataset.k===seqn[st]){st++;draw()}else draw(`<span class="no">Not yet.</span> ${m==='mot'?'A motor meets the electrical losses first.':'A generator meets the shaft losses first.'}`)}else if(b.dataset.c!==undefined){const x=num($('#rt-in').value);if(near(x,v[ask],.005)){done++;el.querySelector('p[aria-live]').innerHTML='<span class="ok">Correct.</span> <button data-go>Next machine</button>';b.disabled=true}else el.querySelector('p[aria-live]').innerHTML='<span class="no">Not yet.</span> Follow the chain and subtract each loss once.'}else if(b.dataset.go!==undefined)start()};
 el.addEventListener('keydown',e=>{if(e.key==='Enter'&&e.target.id==='rt-in')$('[data-c]',el)?.click()});start()}

/* match pairs */
{const P=[['\\dl','Angle between terminal voltage and emf'],['\\tht','Angle between terminal voltage and current'],['X_s','Magnetizing and leakage flux effects'],['a=p','Lap winding'],['a=2','Wave winding'],['\\sin\\dl=1','Maximum developed power'],['\\Ea\\Ia','Developed power, DC'],['\\Ia^2R_a','Copper loss, DC'],['3\\Ia^2R_a','Copper loss, synchronous'],['\\VL/\\sqrt3','Phase voltage in Y'],['2\\pi n/60','Speed in rad/s'],['120f_s/p','Synchronous speed'],['\\Vt/R_f','Shunt field current'],['R_a+R_{sr}','Total resistance, series machine'],['\\Pout/\\omega_r','Output torque'],['\\Pout/\\Pin','Efficiency'],['*Commutator','Rectifier in a DC generator'],['*Salient rotor','Non-uniform air gap'],['*Cylindrical rotor','Distributed winding'],['*Doubly excited','Stator AC and rotor DC'],['*Alternator','Synchronous generator'],['*Separately excited','Field fed by a battery']];
 const el=$('#match');let cs,sel,miss,lock;const start=()=>{const s=shuffle(P).slice(0,8);cs=shuffle(s.flatMap((p,i)=>[[i,p[0][0]==='*'?p[0].slice(1):K(p[0])],[i,p[1]]])).map(x=>({p:x[0],h:x[1],s:''}));sel=-1;miss=0;lock=0;draw()};
 const draw=()=>{const d=cs.filter(x=>x.s==='done').length/2;el.innerHTML=`<div class="score"><span>Pairs <b>${d}</b> of 8</span><span>Misses <b>${miss}</b></span></div><div class="pairs">${cs.map((x,i)=>`<button data-i="${i}" class="${x.s}" ${x.s==='done'?'disabled':''}>${x.h}</button>`).join('')}</div>${d===8?`<div class="row"><b class="ok">Round finished${miss?'':' with no misses'}.</b><button data-r>New round</button></div>`:''}`};
 el.onclick=e=>{const b=e.target.closest('button');if(!b||lock)return;if(b.dataset.r!==undefined)return start();const i=+b.dataset.i;if(sel<0){sel=i;cs[i].s='on';return draw()}if(sel===i){cs[i].s='';sel=-1;return draw()}const a=cs[sel],z=cs[i];if(a.p===z.p){a.s=z.s='done';sel=-1;draw()}else{miss++;a.s=z.s='bad';sel=-1;lock=1;draw();setTimeout(()=>{a.s=z.s='';lock=0;draw()},700)}};start()}

/* problem generators, shared by practice and quiz */
const r2=x=>+x.toFixed(2), pf=(p,l)=>l==='unity'?0:(l==='leading'?1:-1)*deg(Math.acos(p));
const GEN={
 smgen(V=pick([440,2300,4160,6600,11000]),S=null,X=null,p=pick([.8,.85,.9]),l=pick(['leading','lagging','lagging'])){S??=V<1000?pick([10,15,25]):Math.round(V*pick([.2,.25,.3])/100)*100;const I=S*1000/S3/V,Vp=V/S3;X??=+(Vp/I*pick([.45,.6,.8])).toFixed(1);const th=pf(p,l),j=cx(I*X,th+90),E=add([Vp,0],j);
  return{t:'Alternator emf',q:`A 3-phase, ${V} V, ${S} kVA synchronous alternator has X_s = ${X} Ω and negligible resistance. It runs at rated output and ${p} ${l} power factor.`,parts:[['Rated current','A',I],['Excitation voltage per phase, |E_f|','V',mag(E)],['Power angle δ','°',ang(E)]],
   sol:[`\\Ia=\\dfrac{${S*1000}}{\\sqrt3\\times${V}}=${r2(I)}\\angle{${th>0?'+':''}${r2(th)}^\\circ}\\ \\text{A}`,`\\Vt=${V}/\\sqrt3=${r2(Vp)}\\ \\text{V}`,`j\\Ia X_s=${r2(I*X)}\\angle{${r2(th+90)}^\\circ}=${r2(j[0])}+j${r2(j[1])}\\ \\text{V}`,`\\Ef=${r2(E[0])}+j${r2(E[1])}=${r2(mag(E))}\\angle{${r2(ang(E))}^\\circ}\\ \\text{V}`]}},
 smmot(V=pick([440,2300,3300]),X=V<1000?pick([20,30,45]):pick([8,12,15]),E=Math.round(V/S3*pick([1.2,1.5,1.9])),P=Math.round(3*E*V/S3/X*pick([.35,.5,.65])/100)*100,p=pick([2,4,6])){const Vp=V/S3,pm=3*E*Vp/X,d=Math.asin(P/pm),e=cx(E,-deg(d)),n=sub([Vp,0],e),I=mag(n)/X,th=ang(n)-90,w=2*PI*120*60/p/60;
  return{t:'Synchronous motor',q:`A 3-phase, ${V} V, 60 Hz, ${p}-pole synchronous motor has X_s = ${X} Ω and an excitation voltage of ${E} V per phase. It delivers ${P} W of mechanical power. Losses are neglected.`,parts:[['Power angle δ','°',deg(d)],['Stator current','A',I],['Power factor','',Math.cos(rad(th))],['Maximum torque','N·m',pm/w]],
   sol:[`\\sin\\dl=\\dfrac{${P}\\times${X}}{3\\times${E}\\times${r2(Vp)}}\\Rightarrow\\dl=${r2(deg(d))}^\\circ`,`\\Ef=${E}\\angle{-${r2(deg(d))}^\\circ}=${r2(e[0])}-j${r2(-e[1])}\\ \\text{V}`,`\\Vt-\\Ef=${r2(Vp)}-\\Ef=${r2(n[0])}+j${r2(n[1])}\\ \\text{V}`,`\\Ia=\\dfrac{${r2(mag(n))}\\angle{${r2(ang(n))}^\\circ}}{${X}\\angle90^\\circ}=${r2(I)}\\angle{${r2(th)}^\\circ}\\ \\text{A}\\ (${th>0?'\\text{leading}':'\\text{lagging}'})`,`P_{d,max}=${pm.toFixed(0)}\\ \\text{W}`,`\\omega_s=${r2(w)}\\ \\text{rad/s},\\quad T_{max}=${r2(pm/w)}\\ \\text{N·m}`]}},
 smmin(){const V=pick([6.6,11,13.2]),X=pick([4,5,6,8]),Pin=pick([10,15,20,25]),r=pick([.5,1,1.5]),Vp=V*1000/S3,E=(Pin-r)*1e6*X/3/Vp;return{t:'Minimum excitation',q:`A 3-phase synchronous generator is connected to a ${V} kV system. X_s = ${X} Ω and R_a = 0. The prime mover supplies ${Pin} MW and the rotational losses are ${r} MW.`,parts:[['Developed power','MW',Pin-r],['Minimum excitation voltage per phase','V',E]],
   sol:[`\\Pd=\\Pm-\\Prot=${Pin}-${r}=${r2(Pin-r)}\\ \\text{MW}`,`\\sin\\dl=1\\Rightarrow\\Ef=\\dfrac{\\Pd X_s}{3\\Vt}=\\dfrac{${r2(Pin-r)}\\times10^6\\times${X}}{3\\times${r2(Vp)}}=${E.toFixed(0)}\\ \\text{V}`]}},
 dcwind(){const w=pick(['lap','wave']),p=pick([4,6,8]),z=pick([120,240,360,480]),n=pick([600,750,900,1200,1500]),f=pick([10,15,20,25]),I=pick([10,20,30,40]),a=w==='lap'?p:2,KT=p/a*z/2/PI,E=KT*2*PI*n/60*f/1000;return{t:'DC winding',q:`A ${p}-pole, ${w} wound DC machine has ${z} conductors and a flux per pole of ${f} mWb. It turns at ${n} rpm and carries an armature current of ${I} A.`,parts:[['Induced voltage','V',E],['Developed torque','N·m',KT*I*f/1000]],
   sol:[`a=${a},\\quad K_T=\\dfrac{${p}}{${a}}\\times\\dfrac{${z}}{2\\pi}=${r2(KT)}`,`\\omega_r=2\\pi\\times${n}/60=${r2(2*PI*n/60)}\\ \\text{rad/s}`,`\\Ea=${r2(KT)}\\times${r2(2*PI*n/60)}\\times${f/1000}=${r2(E)}\\ \\text{V}`,`\\Td=K_T\\Ia\\varphi=${r2(KT)}\\times${I}\\times${f/1000}=${r2(KT*I*f/1000)}\\ \\text{N·m}`]}},
 dcgen(){const E=pick([125,240,260,460]),R=pick([.2,.35,.5,.8]),I=pick([12,18,25,32]),V=E-I*R;return{t:'DC generator',q:`A separately excited DC generator has an induced voltage of ${E} V and R_a = ${R} Ω. It delivers ${I} A to a load.`,parts:[['Load voltage','V',V],['Load resistance','Ω',V/I],['Copper loss','W',I*I*R]],sol:[`\\Vt=\\Ea-\\Ia R_a=${E}-${I}\\times${R}=${r2(V)}\\ \\text{V}`,`R_L=\\Vt/\\It=${r2(V)}/${I}=${r2(V/I)}\\ \\Omega`,`\\Pcu=${I}^2\\times${R}=${r2(I*I*R)}\\ \\text{W}`]}},
 dcmot(V=pick([120,220,240,440]),R=pick([.2,.3,.4,.5]),I=pick([15,20,25,30]),n=pick([900,1200,1500,1800]),r=pick([100,150,180,250])){const E=V-I*R,w=2*PI*n/60,Pd=E*I,Po=Pd-r,Pi=V*I;return{t:'DC motor',q:`A ${V} V DC motor has R_a = ${R} Ω. It draws an armature current of ${I} A and turns at ${n} rpm. The rotational loss is ${r} W. Neglect the field loss.`,parts:[['Induced voltage E_a','V',E],['Output power','W',Po,p=>p[0]*I-r],['Output torque','N·m',Po/w,p=>p[1]/w],['Efficiency','%',Po/Pi*100,p=>p[1]/Pi*100]],
   sol:[`\\Ea=${V}-${I}\\times${R}=${r2(E)}\\ \\text{V}`,`\\Pd=\\Ea\\Ia=${r2(Pd)}\\ \\text{W}`,`\\Pout=${r2(Pd)}-${r}=${r2(Po)}\\ \\text{W}`,`\\omega_r=2\\pi\\times${n}/60=${r2(w)}\\ \\text{rad/s}`,`\\Tout=\\Pout/\\omega_r=${r2(Po/w)}\\ \\text{N·m}`,`\\eta=\\dfrac{${r2(Po)}}{${V}\\times${I}}=${r2(Po/Pi*100)}\\%`]}}};
const sb=s=>esc(s).replace(/([A-Za-z])_([a-z])\b/g,'$1<sub>$2</sub>');

/* endless practice */
{const el=$('#drill');let q,kind='any',done=0;const names={any:'Mix them all',smgen:'Alternator emf (Sheet Q1)',smmot:'Synchronous motor (Sheet Q2)',smmin:'Minimum excitation (Sheet Q3)',dcwind:'DC lap or wave winding',dcgen:'DC generator',dcmot:'DC motor efficiency'};
 const next=()=>{const k=kind==='any'?pick(Object.keys(GEN)):kind;q=GEN[k]();el.innerHTML=`<label for="dr-k">Question type</label><select id="dr-k">${Object.entries(names).map(([a,b])=>`<option value="${a}" ${a===kind?'selected':''}>${b}</option>`).join('')}</select><h3 style="margin-top:18px">${q.t}</h3><p>${sb(q.q)}</p>${q.parts.map((p,i)=>`<div class="try"><label for="dr-${i}">${sb(p[0])}</label><span class="in"><input type="text" inputmode="decimal" id="dr-${i}" autocomplete="off"><span>${p[1]}</span></span><button data-i="${i}">Check</button><p class="msg" aria-live="polite" hidden></p></div>`).join('')}<div class="row"><button class="alt" data-s>Show the working</button><button data-n>New question</button></div><div id="dr-sol"></div>`};
 el.addEventListener('change',e=>{if(e.target.id==='dr-k'){kind=e.target.value;next()}});el.addEventListener('click',e=>{const b=e.target.closest('button');if(!b)return;if(b.dataset.n!==undefined)return next();if(b.dataset.s!==undefined){$('#dr-sol').innerHTML=q.sol.map(s=>EQ(s)).join('');return}const i=+b.dataset.i,m=$('.msg',b.parentElement);m.hidden=false;m.innerHTML=checkMsg(num($('#dr-'+i).value),q.parts[i][2])});
 el.addEventListener('keydown',e=>{if(e.key==='Enter'&&e.target.id.startsWith('dr-'))e.target.closest('.try')?.querySelector('button').click()});next()}

/* ---------- 7. quiz ---------- */
{const el=$('#qz');
 const MC=[[['A question asks for the "minimum excitation voltage" that carries a fixed power. What do you set?',['sin δ = 1','cos θ = 1','δ = 0°','E_f = V_t'],0,'The power is fixed, so the smallest E_f goes with the largest sin δ, which is 1.','sm-curve'],['An 8-pole DC machine is wave wound. How many parallel paths does it have?',['1','2','4','8'],1,'Wave winding always has a = 2, whatever the number of poles.','dc-wind']],
  [['What controls whether a synchronous machine runs at a leading or lagging power factor?',['The supply frequency','The number of poles','The rotor DC excitation current','The rotational loss'],2,'Changing the rotor excitation changes E_f, and that moves the current phasor.','sm-phasor'],['What do the commutator and brushes do in a DC generator?',['Increase the flux','Turn the coil’s AC into a one-way terminal voltage','Reduce the copper loss','Keep the speed synchronous'],1,'They act as a mechanical rectifier.','dc-comm']],
  [['Where do you substitute the line voltage exactly as given, for Y or Δ?',['E_f = V_t ± jI_aX_s','P_d = 3E_fV_t sin δ / X_s','P_e = 3V_tI_a cos θ','I_a = S_r / (√3 V_t)'],3,'The rated-current equation is the only exception.','sm-volt'],['Which statement fits a salient rotor?',['Distributed winding, uniform gap','Concentrated windings, non-uniform gap','Distributed winding, non-uniform gap','No winding'],1,'Poles that stick out give an uneven gap, with one concentrated coil on each.','sm-rotor']]];
 let st=store.get('quiz',null),q,tm;
 const build=()=>{if(st.n%2){q={mc:MC[st.m],g:GEN.smmot(...st.a),d:GEN.dcmot(...st.d)};return}const g=GEN.smgen(...st.a),X=st.a[2],Vp=st.a[0]/S3,E=g.parts[1][2],pm=3*E*Vp/X/1e6;g.parts.push(['Maximum power it can develop','MW',pm,p=>3*p[1]*Vp/X/1e6]);g.sol.push(`P_{d,max}=\\dfrac{3\\times${r2(E)}\\times${r2(Vp)}}{${X}}=${pm.toFixed(3)}\\ \\text{MW}`);q={mc:MC[st.m],g,d:GEN.dcmot(...st.d)}};
 const fresh=n=>{const A=[[6600,2000,12,.8,'lagging'],[440,30,380,4000,4],[11000,5000,14,.8,'leading'],[2300,12,2000,300000,6]],D=[[220,.4,25,1500,180],[240,.5,30,1200,250],[440,.8,20,1800,300],[120,.2,40,900,150]];st={n,m:n%3,a:A[n%4],d:D[n%4],v:{},done:0,t0:Date.now()};store.set('quiz',st);build();draw()};
 const inp=(k,p)=>`<div class="try"><label for="${k}">${sb(p[0])}</label><span class="in"><input type="text" inputmode="decimal" id="${k}" autocomplete="off" value="${esc(st.v[k]||'')}" ${st.done?'disabled':''}><span>${p[1]}</span></span><span></span>`;
 const grade=()=>{const R={};q.mc.forEach((m,i)=>R['m'+i]={ok:st.v['m'+i]===String(m[2]),top:m[4]});for(const [b,s,top] of [['g',q.g,st.n%2?'q2':'sm-ex1'],['d',q.d,'dc-ex4']]){const pv=s.parts.map((p,i)=>num(st.v[b+i]));s.parts.forEach((p,i)=>{const ok=near(pv[i],p[2]);let cf=false;if(!ok&&p[3]){const e=p[3](pv);cf=isFinite(e)&&pv[i]!==null&&e>0&&near(pv[i],e)}R[b+i]={ok:ok||cf,cf,top}})}return R};
 const fb=(r,p)=>r?`<p class="msg">${r.ok?`<span class="ok">1 mark.</span>${r.cf?` The method is right, carried forward from your earlier value. The exact answer is ${fmt(p[2],2)}${p[1]}.`:''}`:`<span class="no">0 marks.</span> The answer is <b>${fmt(p[2],p[1]==='MW'?3:2)}${p[1]}</b>.`}</p>`:'';
 const draw=()=>{const R=st.done?grade():null,tot=R?Object.values(R).filter(x=>x.ok).length:0;let h='';
  if(R){if(tot>store.get('best-quiz',-1))store.set('best-quiz',tot);const weak=[...new Set(Object.values(R).filter(x=>!x.ok).map(x=>x.top))],nm={'sm-curve':'the power-angle curve','dc-wind':'lap and wave windings','sm-phasor':'the phasor lab','dc-comm':'the commutator','sm-volt':'line and phase voltage','sm-rotor':'rotor types','sm-ex1':'Lecture 6 example 1','q2':'Sheet 9 question 2','dc-ex4':'Lecture 7 example 4'};
   h+=`<div class="two mid" style="margin-bottom:26px"><div><div class="mark" tabindex="-1" id="qz-mark">${tot}/10</div></div><div><h2>${tot===10?'Full marks':tot>=8?'Ready':tot>=5?'Nearly there':'Go back to the basics tonight'}</h2><p>You took ${st.mins} minute${st.mins===1?'':'s'}. Your best score is ${store.get('best-quiz',0)}/10.</p>${weak.length?`<p>Review: ${weak.map(w=>`<a href="#${w}">${nm[w]}</a>`).join(', ')}.</p>`:''}<button data-new>Try again with new numbers</button></div></div>`}
  else h+=`<div class="score"><span>Time <b id="qz-t">0:00</b></span><span>Suggested <b>20:00</b></span></div>`;
  h+=`<div class="q"><h3>Question 1: concepts <span>2 marks</span></h3>${q.mc.map((m,i)=>`<fieldset class="opt"><legend><b>${i?'(b)':'(a)'}</b> ${sb(m[0])}</legend>${m[1].map((o,j)=>`<label><input type="radio" name="m${i}" value="${j}" ${st.v['m'+i]===String(j)?'checked':''} ${st.done?'disabled':''}><span>${sb(o)}</span></label>`).join('')}</fieldset>${R?`<p>${R['m'+i].ok?'<span class="ok">1 mark.</span>':`<span class="no">0 marks.</span> The answer is <b>${sb(m[1][m[2]])}</b>.`} ${sb(m[3])}</p>`:''}`).join('')}</div>`;
  for(const [b,s,t] of [['g',q.g,st.n%2?'Question 2: synchronous motor':'Question 2: synchronous alternator'],['d',q.d,'Question 3: DC motor']])h+=`<div class="q"><h3>${t} <span>4 marks</span></h3><p>${sb(s.q)}</p>${s.parts.map((p,i)=>inp(b+i,p)+fb(R&&R[b+i],p)+'</div>').join('')}${R?`<details class="sol"><summary>Model answer</summary>${s.sol.map(x=>EQ(x)).join('')}</details>`:''}</div>`;
  if(!R)h+=`<div class="q"><button data-sub>Mark my answers</button><p id="qz-w" aria-live="polite"></p></div>`;
  el.innerHTML=h};
 const saveV=e=>{const t=e.target;if(st.done||!(t.name||t.id))return;st.v[t.type==='radio'?t.name:t.id]=t.value;store.set('quiz',st)};
 el.addEventListener('input',saveV);el.addEventListener('change',saveV);let warned=false;
 el.addEventListener('click',e=>{const b=e.target.closest('button');if(!b)return;if(b.dataset.new!==undefined){fresh(st.n+1);warned=false;el.scrollIntoView();return}if(b.dataset.sub!==undefined){const left=10-['m0','m1','g0','g1','g2','g3','d0','d1','d2','d3'].filter(k=>st.v[k]!==undefined&&st.v[k]!=='').length;if(left&&!warned){warned=true;$('#qz-w').textContent=`${left} answer${left>1?'s are':' is'} still empty. Press the button again to mark anyway.`;return}st.done=1;st.mins=Math.max(1,Math.round((Date.now()-st.t0)/60000));store.set('quiz',st);draw();scrollTo(0,$('#quiz').offsetTop);$('#qz-mark').focus({preventScroll:true})}});
 if(st&&st.a&&st.d&&st.v){build();draw()}else fresh(0);
 let begun=!!Object.keys(st.v).length;addEventListener('viewchange',()=>{if(!begun&&shown(el)&&!st.done){begun=true;st.t0=Date.now();store.set('quiz',st)}});
 setInterval(()=>{const t=$('#qz-t');if(t&&shown(t)){const s=(Date.now()-st.t0)/1000|0;t.textContent=(s/60|0)+':'+String(s%60).padStart(2,'0')}},1000)}

route();
}
