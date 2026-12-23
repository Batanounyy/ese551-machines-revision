/* Last minute check: maths, search, answer and label toggles. */
{
const $=(s,r=document)=>r.querySelector(s), $$=(s,r=document)=>[...r.querySelectorAll(s)];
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
const chunks=t=>t.includes('\\begin')?K(t,true):t.split(/\\qquad|,\s*\\quad(?![a-z])/).map(x=>`<span class="ch">${K('\\displaystyle '+x.trim())}</span>`).join('');

$$('.m').forEach(e=>e.innerHTML=K(e.textContent));
$$('.eq').forEach(e=>e.innerHTML=chunks(e.textContent));
$$('.stack').forEach(t=>{const h=$$('thead th',t).map(x=>{const c=x.cloneNode(true);$$('.katex-mathml',c).forEach(y=>y.remove());return c.textContent});$$('tbody tr',t).forEach(r=>[...r.cells].forEach((c,i)=>{if(c.tagName==='TD'&&h[i])c.dataset.l=h[i]}))});

addEventListener('beforeprint',()=>$$('details').forEach(d=>d.open=true));

/* search: every typed word must appear in the item */
/* search the visible words only: the maths library keeps a hidden second copy of every formula */
const words=el=>{const c=el.cloneNode(true);$$('.katex-mathml',c).forEach(x=>x.remove());return c.textContent.toLowerCase()};
const items=$$('.find').map(el=>[el,words(el)]);
$('#q').addEventListener('input',e=>{const w=e.target.value.toLowerCase().split(/\s+/).filter(Boolean);let n=0;
  for(const [el,t] of items){const ok=w.every(x=>t.includes(x));el.hidden=!ok;if(ok&&el.matches('.topic'))n++}
  $$('#sm,#dc,#extra,#theory,#shapes,#finder').forEach(s=>s.hidden=w.length>0&&!$$('.find',s).some(x=>!x.hidden));
  $('#rules').hidden=w.length>0;
  $('#qn').textContent=!w.length?'':n?n+(n===1?' idea matches.':' ideas match.'):$$('.find').some(x=>!x.hidden)?'No idea card matches, but see the lines below.':'Nothing matches. Try one shorter word.'});

$('#all').onclick=e=>{const d=$$('#theory details'),open=d.some(x=>!x.open);d.forEach(x=>x.open=open);e.target.textContent=open?'Close all answers':'Open all answers'};

const shapes=$('#shapes'),peek=$$('.peek');
$('#hide').onclick=e=>{const on=shapes.classList.toggle('hide-labels');e.target.setAttribute('aria-pressed',on);e.target.textContent=on?'Show all labels':'Hide all labels';
  peek.forEach(b=>{b.hidden=!on;b.textContent='Show labels';b.closest('.shape').classList.remove('show')})};
peek.forEach(b=>b.onclick=()=>{const s=b.closest('.shape').classList.toggle('show');b.textContent=s?'Hide labels':'Show labels'});
}
