"""The whole Mobile course as one printed book: assets/mobile-revision-book.pdf. Run after build.py: python3 book.py
The text comes from content/mobile.md and the mock finals from exam.js, so the book and the site never differ. English only."""
import re,html,json,pathlib
from playwright.sync_api import sync_playwright
import pypdf,build as B
S=B.OUT;PDF=S/'assets/mobile-revision-book.pdf';TMP=S/'book.html'
V={v['id']:v for v in B.parse('mobile')};esc=html.escape
# what the words of a question tell you, for the 49 types of the five chapter summaries
WORDS='''can this be a cluster size?|steps i and j, reuse distance, reuse factor|MHz, kHz, simplex, duplex, control channels|city area and radius, "capacity", "compare N = 4 and N = 7"|time slots, "users at the same time"|"S/I at least ... dB", "smallest cluster"|a list of N, "largest capacity"|N is given, "is it enough?"|sectors, 120°, 60°|two exponents, "minimum radius"|power at one distance, other distances|"the radius is halved"|two levels, a speed, "how long does the MSC have"|"the handoff needs ... seconds"|calls per hour, minutes, GoS|two or three operators, market share|area, N, MHz, GoS and traffic together|S/I and a band or an area together|free space, isotropic, gains|one power is known, find the transmit power|horn or dish with its size in cm|two exponents to compare, "at which distance"|city, antenna heights, MHz|old and new system, "how much more power"|old and new frequency, "new radius"|a list of distances and powers, "mean square error"|sensitivity of the phone, cells for an area|a car and a frequency, Doppler|bits of a slot, guard bits, frame|carriers, duplex distance, clusters|MCC, MNC, CC, NDC, LAC|operators share a band, sectors, sites given|customers of a country, "how many sites"|CS-1 to 4, MCS, slots for one user|codes and bits, "signal in the air"|C(8, 7) and C(4, 2), two mobiles|data users in kb/s, "voice codes left"|scrambling and channelization codes, handoff|mW and W, "SNR before and after"|Eb/I₀, rif, Walsh rate|number of users is given, chip rate asked|QPSK or 16-QAM, code rate, codes in intervals|2 × SF 4, 2 × SF 2|MHz, "resource blocks", "guard band"|1.4 MHz|16-QAM or 64-QAM, MIMO, overhead|bits on 4 subcarriers, BPSK|bit pairs with phases, QPSK|subcarrier spacing, FFT size, draw the graph'''.split('|')
# lecture examples with the numbers of the slides: the page they are on, the start of their title, and the type that gives the reasons
EX={1:[('lec1','Which cluster','1'),('lec1','Number of cells','2 and 4'),('lec1','System capacity','4'),('lec1','With control','3 and 5'),('lec1b','Smallest N','6'),('lec1b','Check the','7'),('lec1b','Minimum cell','10'),('lec1b','Handoff time','13'),('lec1b','Users per cell','15'),('lec1b','Three operators','16')],
 2:[('lec2','Received power {','22'),('lec2','Network capacity','5 and 30')],4:[('lec4','Two users','35'),('lec4','Users {','40'),('lec4','Signal to noise','39'),('lec4','Interference or','40')]}
CH={1:'Cells, interference, handoff and traffic',2:'Path loss and received power',3:'GSM',4:'UMTS and WCDMA',5:'LTE'}
src=(B.SRC/'mobile.md').read_text()
def examples(c):
    o=''
    for p,t,ty in EX.get(c,[]):
        m=re.search(rf'(?ms)^::: ex {re.escape(t)}.*?^:::$',src);B.CUR[:]=['mobile',p,''];o+=B.blocks(m.group(0).split('\n')).replace('</h3>',f' <small>the reasons are in type {ty}</small></h3>',1)
    return f'<h2 class="sec">Lecture examples, with the numbers of the slides</h2><div class="exs">{o}</div>' if o else ''
part=lambda t,i,body:f'<section class="part" id="{i}"><h1>{t}</h1>{body}</section>'
def clean(h,*drop):
    for a,b in drop: i=h.index(a);j=h.index(b,i);h=h[:i]+h[j:]
    return h
rule=lambda:re.search(r'(?s)<aside class="box rule">.*?</aside>',V['method']['h']).group(0)
stuck=re.search(r'(?s)<h2>When you are stuck</h2>.*?(?=<h2>)',V['method']['h']).group(0)
def book(D,pages):
    num=lambda i:f'<a href="#{i}"><b class="pn">{pages.get(i,"")}</b></a>';body=''
    types=re.findall(r'<span class="tag">Type</span> (\d+)\. (.*?)</p>',''.join(V[f'sum{i}']['h'] for i in range(1,6)));assert [int(a) for a,_ in types]==list(range(1,50)) and len(WORDS)==49,(len(types),len(WORDS))
    rows=lambda r:'<table class="ix"><thead><tr><th>You read</th><th>Type</th><th>Page</th></tr></thead><tbody>'+''.join(f'<tr><td>{esc(WORDS[int(a)-1])}</td><td><b>{a}.</b> <a href="#ty{a}">{t}</a></td><td>{num("ty"+a)}</td></tr>' for a,t in r)+'</tbody></table>'
    start=part('Start here','start',f'<h2 class="sec">Six moves for any question</h2>{rule()}{stuck.replace("<h2>","<h2 class=sec>")}<h2 class="sec">Read the words, find the type</h2><p>All the calculations of the course are in these 49 types. Find the words of the question on the left, then open the page.</p>'+rows(types))
    chap=''
    for c in range(1,6):
        h=V[f'sum{c}']['h']
        if c==1: h=clean(h,('<p><strong>See the word, know the type</strong></p>','<p><strong>Write every answer'))
        h=re.sub(r'<h2>','<h2 class="sec">',h);h=re.sub(r'<aside class="box type"><p class="bt"><span class="tag">Type</span> (\d+)\. ',r'<aside class="box type" id="ty\1"><p class="bt"><span class="tag">\1</span> ',h)
        k='<h2 class="sec">Symbols and their names</h2>';i=h.index(k)+len(k);j=min(x for x in(h.find('<aside',i),h.find('<h2',i)) if x>0);h=h[:i]+f'<div class="sy">{h[i:j]}</div>'+h[j:]
        at=h.index('<h2 class="sec">',h.index('ty%d"'%{1:18,2:28,3:34,4:43,5:49}[c]));chap+=part(f'Chapter {c}: {CH[c]}',f'ch{c}',h[:at]+examples(c)+h[at:])
    sheets=''.join(part(f'{V[i]["t"]}: {V[i]["s"]}',i,re.sub('<h2>','<h2 class="sec">',V[i]['h'])) for i in('sheet1','sheet2','sheet3','sheet4','sheet5'))
    old=''.join(part(V[i]['t'],i,V[i]['h']) for i in('midterm','quiz1','quiz2'))
    ab='abcdefghijklmnop';mk=lambda x:f'[{x:g}]';erl='<p class="erl">Use the Erlang B table of Chapter 1, page '+num('erl')+'.</p>'
    paper=''.join(f'<section class="mock" id="m{i+1}"><h2 class="mh">Mock final {i+1} <small>40 marks, 3 hours. The marks of each part are in [ ]</small><span class="got">/ 40</span></h2>'+''.join(f'<div class="mq"><h3>Question {q+1} <small>10 marks</small></h3><p class="ask">{x["q"]}</p>{erl if x["tab"] else ""}<div class="pt">'+''.join(f'<div><span><b>({ab[k]})</b> {s["l"]}{(" (in %s)" if s["l"].endswith("?") else ", in %s")%s["u"] if s["u"] else ""}{" ("+" or ".join(s["o"])+")" if s["o"] else ""} <small>{mk(s["m"])}</small></span><i></i></div>' for k,s in enumerate(x['s']))+'</div></div>' for q,x in enumerate(T))+'</section>' for i,T in enumerate(D))
    ans=''.join(f'<section class="mock" id="a{i+1}"><h2 class="mh">Answers of mock final {i+1} <small>the paper is on page {num(f"m{i+1}")}</small></h2>'+''.join(f'<div class="mq"><h3>Question {q+1} <small>{x["n"]}. From: {x["src"]}</small></h3><p class="ask">{x["q"]}</p>{f"<p class=note>{x["note"]}</p>" if x["note"] else ""}{x["giv"]}<div class="an">'+''.join(f'<div class="ar"><div class="do"><p class="al"><b>({ab[k]})</b> {s["l"]} <small>{mk(s["m"])}</small> <span class="res">Answer: <b>{s["v"]}</b></span></p><p><b>Rule:</b> {s["r"]}</p><p><b>Substitute:</b> {s["h"]}</p></div><div class="why"><p><b>Why:</b> {s["y"]}</p>'+''.join(f'<p class="sl"><b>You have {a}?</b> {y}</p>' for a,y in s['z'][:2])+'</div></div>' for k,s in enumerate(x['s']))+'</div></div>' for q,x in enumerate(T))+'</section>' for i,T in enumerate(D))
    last=re.sub('<h2>','<h2 class="sec">',clean(re.sub(r'^<p>The whole course on one page.*?</p>','',V['rules']['h'],count=1),('<h2>Draw from memory</h2>','<h2>Marks people lose</h2>')))
    body=start+chap+sheets+old+paper+ans+part('The last two pages','last',f'<p>Read only these on the last evening and in the morning. Cover the right side and say the rule from memory.</p>{last}')
    L=[('start','Start here: six moves, and the words of each question type',1)]+[('ch1','The five chapters',1)]+[(f'ch{c}',f'Chapter {c}: {CH[c]}',2) for c in range(1,6)]+[('sheet1','The five sheets, solved, homework too',1)]+[(i,f'{V[i]["t"]}: {V[i]["s"]}',2) for i in('sheet1','sheet2','sheet3','sheet4','sheet5')]+[('midterm','Midterm and quizzes, solved',1)]+[(i,V[i]['t'],2) for i in('midterm','quiz1','quiz2')]+[('m1','Ten mock finals, with boxes for your answers',1),('a1','Answer sheets of the ten mock finals',1),('last','The last two pages: all rules, all steps, all traps',1)]
    row=lambda i,t,l:f'<li class="l{l}"><a href="#{i}">{t}</a>{num(i)}</li>'
    mocks='<table class="mt"><tr><th>Mock</th>'+''.join(f'<td>{i}</td>' for i in range(1,11))+'</tr><tr><th>Paper, page</th>'+''.join(f'<td>{num(f"m{i}")}</td>' for i in range(1,11))+'</tr><tr><th>Answers, page</th>'+''.join(f'<td>{num(f"a{i}")}</td>' for i in range(1,11))+'</tr></table>'
    tabs='<table class="mt"><tr><th>Table</th><td>Erlang B</td><td>Conversions</td><td>Check S/I</td><td>GSM bands</td><td>OVSF codes</td><td>LTE blocks</td></tr><tr><th>Page</th>'+''.join(f'<td>{num(i)}</td>' for i in('erl','conv','tsi','tgsm','tovsf','tlte'))+'</tr></table>'
    cover=f'''<section class="cover"><p class="kick">Mobile Communication, ECE552</p><h1>The whole course in one book</h1><p class="lead">Final exam: Monday 4 January 2027, 8:45 to 11:45. 40 marks, four large questions, solving only.</p>
<h2>Contents</h2><ol class="toc">{''.join(row(*x) for x in L)}</ol>{mocks}{tabs}
<div class="how"><h2>How to use it</h2><p><b>If you have little time:</b> Start here, then the rules and the question types of each chapter, then mock 1 with its answers. Do the sheets only for the types that you got wrong.</p><p><b>Every solution has the same form:</b> the numbers with their names, the main rule, then the steps. The reason is always on the right.</p><p>No past final was found, so the mocks are a guess, built from the sheets, lectures, midterm and quizzes.</p></div></section>'''
    for a,b in(('<p><strong>Erlang B table.</strong>','erl'),('<h2 class="sec">Conversions and rounding</h2>','conv'),('<p><strong>Table to check your S/I</strong>','tsi'),('<th>P-GSM 900</th>','tgsm'),('<p><strong>The four codes of SF 4</strong></p>','tovsf'),('<th>1.4</th>','tlte')):
        assert body.count(a)>=1,a;k=body.rindex(a) if b=='tlte' else body.index(a);tag=re.match(r'<\w+',a).group(0);body=body[:k]+f'{tag} id="{b}"'+body[k+len(tag):]
    body=body.replace('of this site','of this book');hint=' Press <strong>Hint</strong> if you cannot start, then open the solution one step at a time.';assert hint in body
    return cover+body.replace(hint,'')
FOOT={**{f'ch{c}':f'Chapter {c}' for c in range(1,6)},**{f'sheet{c}':f'Sheet {c}' for c in range(1,6)},'midterm':'Midterm','quiz1':'Quiz 1','quiz2':'Quiz 2',**{f'm{i}':f'Mock final {i}' for i in range(1,11)},**{f'a{i}':f'Answers of mock {i}' for i in range(1,11)},'start':'Start here','last':'Last pages'}
CSS=''.join(f'#{i}{{page:{i}}}@page {i}{{@bottom-right{{content:"{t}";font:700 10pt Book,sans-serif}}}}' for i,t in FOOT.items())+'''
@font-face{font-family:Book;src:url(assets/font.woff2) format("woff2");font-weight:200 800}
:root{ROOTVARS;--ink:#111;--soft:#f3f5f8;--line:#b9c2cc;--mute:#444f5c;--bad:#a61b14;--ok:#0d6233;--c:#0b4a6f}
@page{size:A4;margin:12mm 12mm 14mm 16mm;@bottom-center{content:counter(page);font:700 11pt Book,sans-serif}@bottom-left{content:"Mobile Communication, ECE552";font:9pt Book,sans-serif;color:#555}}
@page:left{margin:12mm 16mm 14mm 12mm}@page:first{@bottom-center{content:""}@bottom-left{content:""}}
*{box-sizing:border-box}body{margin:0;font:11pt/1.36 Book,sans-serif;color:var(--ink);font-variant-numeric:tabular-nums;-webkit-print-color-adjust:exact}
p{margin:.28em 0}a{color:inherit;text-decoration:none}small{font-size:.86em;font-weight:500;color:var(--mute)}
.katex{font-size:1.12em}.m.d{display:block;text-align:center;margin:.35em 0}.m.d .katex{font-size:1.16em}.katex-display{margin:0}.m:not(.d){white-space:normal}
h1,h2,h3{line-height:1.2;break-after:avoid}h1{font-size:21pt;margin:0 0 2mm}h2.sec{font-size:15pt;margin:4.5mm 0 1.5mm;padding-bottom:.6mm;border-bottom:.5mm solid var(--c);color:var(--c)}
.part{break-before:page}.part>h1{border-bottom:1mm solid var(--ink);padding-bottom:2mm}
table{border-collapse:collapse;width:100%;margin:1.5mm 0;font-size:10.5pt;line-height:1.28}th,td{border:.2mm solid var(--line);padding:.6mm 1.6mm;text-align:left;vertical-align:top}th{background:var(--soft);font-weight:700}tr{break-inside:avoid}thead{display:table-header-group}
p:has(+.tw,+.m.d,+figure),h3+p{break-after:avoid}.tw{break-inside:avoid-page}.tw.long{break-inside:auto}
ul,ol{margin:1mm 0;padding-left:6mm}li{margin:.6mm 0}
figure{margin:1mm auto;text-align:center;break-inside:avoid}figure svg{width:112mm;max-width:100%;max-height:70mm}figcaption{font-size:10pt;color:var(--mute)}
.box{border:.35mm solid var(--line);border-radius:1.5mm;padding:1mm 3mm;margin:1.6mm 0;break-inside:avoid}.bt{font-weight:700;margin:0 0 1mm}.box.rule{border:.5mm solid var(--c);background:#f4f8fc}:is(.box.rule,.box.idea) .tag{display:none}.box.watch{border:.5mm dashed var(--bad);background:#fff8ec}.box.tip,.box.easy{background:var(--soft)}.box .tag{font-weight:700}.box:not(.type) .tag::after{content:":"}
.box.type{border:0;border-top:.5mm solid var(--ink);border-radius:0;padding:1.4mm 0 0;margin:3.6mm 0 0;break-inside:auto}.box.type .bt{font-size:13pt;break-after:avoid}.box.type .tag{display:inline-block;min-width:8mm;padding:0 1.4mm;border-radius:1mm;background:var(--ink);color:#fff;text-align:center}.box.type .bt+p{break-after:avoid;break-inside:avoid}
.work{border-top:.5mm solid var(--ink);padding-top:1.4mm;margin:4.5mm 0 0}.work h3{font-size:13pt;margin:0 0 .6mm}.work .src{display:none}
.st{list-style:none;padding:0;margin:1.5mm 0}.st>li{display:grid;grid-template-columns:1.3fr 1fr;margin:0;border-bottom:.2mm solid var(--line);break-inside:avoid}.st>li:first-child{border-top:.2mm solid var(--line)}.st>li.one{grid-template-columns:1fr}
.do{padding:.8mm 3mm .8mm 7mm;position:relative}.do::before{content:attr(data-n);position:absolute;left:0;font-weight:800}.why{padding:.8mm 2.2mm;background:var(--soft);font-size:10.5pt;line-height:1.3}.why::before{content:"Why: ";font-weight:800}.do p,.why p{margin:.2mm 0}:is(.do p,.work ol:not(.st)>li,.why p,.part>p):has(.mfrac){margin:1.9mm 0}
.giv{border:.3mm solid var(--line);border-radius:1.5mm;padding:.5mm 2.6mm 1.2mm;margin:1.5mm 0;background:#fcfdfe;break-inside:avoid}.giv th:nth-child(1){width:24%}.giv th:nth-child(2){width:36%}
.cover h1{font-size:30pt;margin:2mm 0 3mm}.kick{font-size:13pt;font-weight:700;color:var(--c);margin:0}.lead{font-size:13pt}.cover h2{font-size:14pt;margin:5mm 0 1.5mm}.toc{list-style:none;padding:0;columns:1}.toc li{display:flex;justify-content:space-between;gap:4mm;border-bottom:.15mm dotted #888;margin:0;padding:.3mm 0}.toc .l1{font-weight:700;margin-top:.6mm}.toc .l2{padding-left:7mm}
.mt{font-size:10.5pt}.mt td{text-align:center}.ix td:nth-child(3){text-align:right;font-weight:700}.ix td:nth-child(1){width:46%}
.mock{break-before:page}.mh{font-size:17pt;margin:0 0 2mm;padding:2mm 3mm;background:var(--ink);color:#fff;border-radius:1.5mm}.mh small{color:#fff;font-size:10.5pt}.got{float:right}.mq{margin:0 0 2mm}.mq h3{font-size:13pt;margin:1.6mm 0 .6mm;border-bottom:.4mm solid var(--ink)}.ask{font-weight:650;line-height:1.28}.ask,.note,.work>h3+p,.work>p:has(+.giv){break-inside:avoid;break-after:avoid}.erl,.note{font-size:10.5pt;color:var(--mute)}
.sy,.exs{columns:2;column-gap:5mm}.sy>p{break-after:avoid}.exs .work{margin-top:0;padding-bottom:4mm}.pt{display:grid;grid-template-columns:1fr 1fr;gap:0 5mm;font-size:10.5pt}.pt>div{display:grid;grid-template-columns:1fr 29mm;gap:2mm;align-items:center;break-inside:avoid;border-bottom:.15mm dotted #999;padding:.4mm 0;line-height:1.14}.pt i{height:6.7mm;border:.35mm solid #333;border-radius:1mm}
.an{margin:1.5mm 0}.ar{display:grid;grid-template-columns:1fr 1.08fr;border-bottom:.2mm solid var(--line);break-inside:avoid}.ar:first-child{border-top:.2mm solid var(--line)}.ar .do{padding-left:0}.ar .do::before,.ar .why::before{content:none}.al{font-weight:600}.res{display:inline-block;margin-left:2mm}.res b{color:var(--ok);font-size:11.5pt}.sl{padding-left:2.5mm;border-left:.6mm solid var(--bad)}.sl b{color:var(--bad)}
.ln{text-align:center}.qa details{margin:1mm 0}.qa summary{font-weight:700;list-style:none}
'''
CSS=CSS.replace('ROOTVARS',re.search(r':root\{(.*?)\}',(B.ROOT/'style.css').read_text()).group(1)) # the drawings use the colours of the site
JS='''()=>{const $$=(s,r=document)=>[...r.querySelectorAll(s)];
$$('.tr,[lang=ar],details.hint,.app').forEach(e=>e.remove());
$$('details').forEach(d=>{const s=d.querySelector(':scope>summary');if(d.matches('.sol')){s.remove();d.replaceWith(...d.querySelector(':scope>div').childNodes)}else d.open=true});
$$('p').forEach(p=>{if(!p.textContent.trim()&&!p.children.length)p.remove()});
// every step: what to do on the left, why on the right
$$('.work ol,.box.type ol').forEach(o=>{if(o.closest('.giv'))return;const L=$$(':scope>li',o),any=L.some(l=>l.querySelector(':scope>em,:scope>p>em'));if(!any){return}o.classList.add('st');L.forEach((l,i)=>{const q=l.querySelector(':scope>p')??l,em=[...q.children].filter(x=>x.tagName==='EM').pop(),d=document.createElement('div');d.className='do';d.dataset.n=(+o.getAttribute('start')||1)+i+'.';if(em)em.remove();d.append(...l.childNodes);while(true){const t=(d.querySelector(':scope>p')??d),z=t.lastChild;if(z&&(z.nodeName==='BR'||z.nodeType===3&&!z.textContent.trim()))z.remove();else break}if([...d.childNodes].some(x=>x.nodeName==='BR')){let P=[document.createElement('p')];for(const x of [...d.childNodes])if(x.nodeName==='BR')P.push(document.createElement('p'));else P.at(-1).append(x);d.replaceChildren(...P)}l.append(d);if(em){const w=document.createElement('div');w.className='why';w.append(...em.childNodes);l.append(w)}else l.classList.add('one')})});
$$('.tw').forEach(t=>{if(t.querySelectorAll('tr').length>14)t.classList.add('long')});
let bad=0;$$('.m').forEach(e=>{const d=e.classList.contains('d'),x=e.textContent,big=!d&&e.closest('.an,.st,.giv,.work,.box')&&/frac/.test(x)&&!/dfrac/.test(x);try{katex.render((big?'\\\\displaystyle ':'')+x,e,{displayMode:d,throwOnError:true,strict:false,output:'html'})}catch(r){bad++;console.log('KATEX',x,r.message)}if(d&&e.scrollWidth>e.clientWidth+1){const q=[...x.matchAll(/\\\\q?quad/g)].sort((a,b)=>Math.abs(a.index-x.length/2)-Math.abs(b.index-x.length/2))[0];if(q){const f=e.cloneNode();e.after(f);katex.render(x.slice(0,q.index),e,{displayMode:true,output:'html'});katex.render(x.slice(q.index+q[0].length),f,{displayMode:true,output:'html'})}}});return bad}'''
GET='''()=>EXAM.TEN.map((_,n)=>EXAM.ten(n+1).map(Q=>({q:Q.q,n:Q.T.n,src:Q.src,note:Q.note||'',tab:!!Q.T.tab,giv:EXAM.giv(Q),s:Q.s.map(s=>{const seen=[EXAM.sv(s)],z=[];if(!s.o.o)for(const[f,y]of s.z){let v;try{v=f(Q.v)}catch(e){continue}if(v===undefined||typeof v==='number'&&!isFinite(v))continue;const a=EXAM.sv(s,v);if(!seen.includes(a)&&!seen.includes(y)){seen.push(a,y);z.push([a,y])}}return{l:s.l,u:s.u,m:s.m,r:t(s.r),h:t(s.h)+(s.u&&!/Mb\\/s|%/.test(s.h)?' '+s.u.replace('× π',''):''),y:s.y,v:EXAM.sv(s),o:s.o.o||null,z}})})))'''
with sync_playwright() as p:
    b=p.chromium.launch();g=b.new_page();g.goto(f'file://{S}/mobile.html#exams');g.wait_for_timeout(600);D=g.evaluate(GET);pages={}
    g=b.new_page(color_scheme='light',viewport={'width':680,'height':1000});g.on('console',lambda m:print(m.text[:300]) if 'KATEX' in m.text else None)
    for k in range(3):   # the page numbers come from the first print, then they are written and checked
        TMP.write_text(f'<!DOCTYPE html><html lang="en"><head><meta charset="utf-8"><title>Mobile Communication, the whole course</title><link rel="stylesheet" href="assets/katex/katex.min.css"><script src="assets/katex/katex.min.js"></script><style>{CSS}</style></head><body>{book(D,pages)}</body></html>')
        g.goto(f'file://{TMP}');g.wait_for_timeout(500);assert g.evaluate(JS)==0;g.emulate_media(media='print');g.wait_for_timeout(300)
        g.pdf(path=PDF,prefer_css_page_size=True,print_background=True,outline=True,tagged=True);r=pypdf.PdfReader(PDF);now={i:r.get_destination_page_number(d)+1 for i,d in r.named_destinations.items()};now={i.lstrip('/'):x for i,x in now.items()}
        if now==pages: break
        pages=now
    assert k and now==pages;wide=g.evaluate("[...document.querySelectorAll('.m.d,.do,.why,td,.box,.pt>div')].filter(e=>e.scrollWidth>e.clientWidth+2).map(e=>e.className+' '+e.innerText.slice(0,70)+' '+(e.scrollWidth-e.clientWidth))")
    assert not wide,wide # one line that is too wide makes the browser shrink the whole book
    print(len(r.pages),'pages,',PDF.stat().st_size//1024,'KB, too wide:',len(wide),wide[:12]);print({i:pages[i] for i in pages if re.match(r'(g\d|ch\d|sheet|midterm|quiz|start|last|m\d|a\d|erl|conv|tsi|tgsm|tovsf|tlte)',i)})
TMP.unlink()
