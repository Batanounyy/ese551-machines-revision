#!/usr/bin/env python3
"""content/*.md -> static pages. Run: python3 build.py"""
import re,html,json,math,subprocess,shutil,pathlib,datetime,hashlib,collections
from markdown_it import MarkdownIt
import figs,plan
ROOT=pathlib.Path(__file__).parent; SRC=ROOT.parent/'content'; OUT=ROOT.parent.parent
COURSES=[('cv','Computer Vision','Advanced topics in AI'),('discrete','Discrete Maths','Advanced topics in engineering'),('energy','Energy Conversion','ESE551'),('mobile','Mobile Communication','ECE552')]
GROUPS=[('start','Start here'),('lectures','Lectures'),('solve','The six questions'),('sheets','Sheets solved'),('exam','Exam revision'),('rules','Revision sheet')]
md=MarkdownIt('commonmark',{'breaks':True,'html':False}).enable(['table','strikethrough'])
TEX=[]
# ------------------------------------------------------------ inline maths and markdown
def protect(t):
    st=[]
    def keep(h): st.append(h); return f'\ue000{len(st)-1}\ue001'
    def tex(m,d):
        x=m.group(1).strip(); TEX.append((x,d)); return keep(f'<span class="m{" d" if d else ""}">{html.escape(x)}</span>')
    # [[...]] right after an English sentence, list item, table cell or answer is its Arabic
    t=re.sub(r' *\[\[(.+?)\]\]',lambda m:' '+keep(f'<span class="tr" dir="rtl" lang="ar">{ltr(inline(ARR(m.group(1))))}</span>'),t)
    t=re.sub(r'```(\w*)\n(.*?)```',lambda m:'\n\n'+keep(f'<pre tabindex="0"><code>{html.escape(m.group(2))}</code></pre>')+'\n\n',t,flags=re.S)
    t=re.sub(r'`([^`\n]+)`',lambda m:keep(f'<code>{html.escape(m.group(1))}</code>'),t)
    t=re.sub(r'\$\$(.+?)\$\$',lambda m:tex(m,1),t,flags=re.S)
    t=re.sub(r'\$([^$\n]+?)\$',lambda m:tex(m,0),t)
    return t,st
def restore(h,st):
    f=lambda m:st[int(m.group(1))]
    h=re.sub('<p>((?:\ue000\\d+\ue001(?:<br />)?\\s*)+)</p>',lambda m:(m.group(1).replace('<br />','') if all('class="m d"' in st[int(i)] or st[int(i)].startswith('<pre') for i in re.findall('\ue000(\\d+)\ue001',m.group(1))) else m.group(0)),h)
    return re.sub('\ue000(\\d+)\ue001',f,h)
def inline(t):
    p,st=protect(t); return restore(md.renderInline(p),st)
LI=re.compile(r'^\s*(?:[-*]|\d+\.)\s'); TB=re.compile(r'^\s*\|')
def text(t):
    out=[]; ls=t.split('\n'); code=0
    for i,l in enumerate(ls):
        if l.startswith('```'): code^=1
        p=out[-1] if out else ''
        if not code and l.strip() and p.strip():
            li,pl=bool(LI.match(l)),bool(LI.match(p)) or (p.startswith('  '))
            if (pl and not li and not l.startswith(' ')) or (TB.match(l) and not TB.match(p)) or (TB.match(p) and not TB.match(l)) or l.startswith('$$') or p.startswith('$$') or (li and not pl): out.append('')
        out.append(l)
    p,st=protect('\n'.join(out)); h=restore(md.render(p),st)
    return h.replace('<table>','<div class="tw" tabindex="0"><table>').replace('</table>','</table></div>')
# ------------------------------------------------------------ graphs
def graph(line):
    f=[x.strip() for x in line[len('!graph'):].split('|')]; opts,ns,es=f[0].split(),f[1],f[2]; cap='|'.join(f[3:]).strip()
    state='state' in opts; directed=state or 'dir' in opts; acc=[o[4:] for o in opts if o.startswith('acc=')]
    N={}
    for n in ns.split(';'):
        a,x,y=n.split(); N[a]=(float(x),float(y))
    E=[];start=None
    for e in es.split(';'):
        e=e.strip()
        if not e: continue
        if e[0]=='>': start=e[1:]; continue
        k,_,lab=e.partition(' '); a,b=k.split('-'); side=0
        if lab[-2:] in(' l',' r'): side=1 if lab[-1]=='l' else -1; lab=lab[:-2]
        E.append([a,b,lab,side])
    if state:
        M={}
        for a,b,l,s in E: M.setdefault((a,b),[]).append(l)
        E=[[a,b,', '.join(l),0] for (a,b),l in M.items()]
    xs=[p[0] for p in N.values()];ys=[p[1] for p in N.values()];w,h=max(xs)-min(xs),max(ys)-min(ys)
    r=17 if state else 14
    side_pad=34 if state or any(a==b for a,b,_,_ in E) else 22
    u=min(82 if state else 66,(360-2*side_pad-(20 if start else 0))/max(w,.01))
    if u<44: r=min(r,12)
    top=58 if state else 46 if any(a==b for a,b,_,_ in E) else 22
    ox=180-(w*u)/2+(10 if start else 0);pos={a:(ox+(x-min(xs))*u,top+(y-min(ys))*u) for a,(x,y) in N.items()}
    H=top*2+h*u
    ink,ac='var(--ink)','var(--c)';o='';lab='';seen={};pairs={}
    for a,b,_,_ in E: pairs[frozenset((a,b))]=pairs.get(frozenset((a,b)),0)+1
    cx,cy=sum(p[0] for p in pos.values())/len(pos),sum(p[1] for p in pos.values())/len(pos)
    def halo(x,y,s,z=13): return f'<text x="{x:.1f}" y="{y+z*.35:.1f}" text-anchor="middle" font-size="{z}" font-weight="700" fill="{ac}" paint-order="stroke" stroke="var(--card)" stroke-width="5" stroke-linejoin="round">{html.escape(s)}</text>'
    def arrow(x0,y0,x,y): return figs.AH(x0,y0,x,y,ink,8)
    for a,b,l,side in E:
        (x1,y1),(x2,y2)=pos[a],pos[b]
        if a==b:
            # loop on the free side: away from the neighbours
            nb=[pos[p] for e in E for p in(e[0],e[1]) if a in(e[0],e[1]) and p!=a]
            vx=sum(x1-p[0] for p in nb) or 0;vy=sum(y1-p[1] for p in nb) or -1
            t=math.atan2(vy,vx)
            if state: t=-math.pi/2 if y1<=cy+4 else math.pi/2
            k=.42;p0=(x1+r*math.cos(t-k),y1+r*math.sin(t-k));p1=(x1+r*math.cos(t+k),y1+r*math.sin(t+k));q=r*2.6
            c0=(x1+q*math.cos(t-k*1.3),y1+q*math.sin(t-k*1.3));c1=(x1+q*math.cos(t+k*1.3),y1+q*math.sin(t+k*1.3))
            o+=f'<path d="M{p0[0]:.1f} {p0[1]:.1f}C{c0[0]:.1f} {c0[1]:.1f} {c1[0]:.1f} {c1[1]:.1f} {p1[0]:.1f} {p1[1]:.1f}" fill="none" stroke="{ink}" stroke-width="1.7"/>'
            if directed:o+=arrow(*c1,*p1)
            if l:lab+=halo(x1+(r*2.55)*math.cos(t),y1+(r*2.55)*math.sin(t),l)
            continue
        key=frozenset((a,b));m=pairs[key];i=seen.get(key,0);seen[key]=i+1
        d=math.hypot(x2-x1,y2-y1);nx,ny=(y2-y1)/d,-(x2-x1)/d   # left of the direction of travel on screen
        if side: bend=side*.34*d
        elif directed and m>1: bend=16+.05*d
        elif m>1: bend=(i-(m-1)/2)*24*(1 if (x1,y1)<(x2,y2) else -1)
        else: bend=0
        if directed and m==1:
            for n,p in pos.items():
                if n not in(a,b):
                    t=((p[0]-x1)*(x2-x1)+(p[1]-y1)*(y2-y1))/d/d
                    if 0<t<1 and abs((p[0]-x1)*nx+(p[1]-y1)*ny)<r+3: bend=.3*d
        mx,my=(x1+x2)/2+nx*bend*2*.5*2,(y1+y2)/2+ny*bend*2*.5*2
        def tow(x,y,px,py,s): q=math.hypot(px-x,py-y);return x+(px-x)*s/q,y+(py-y)*s/q
        s0=tow(x1,y1,mx,my,r);s1=tow(x2,y2,mx,my,r+(1 if directed else 0))
        o+=f'<path d="M{s0[0]:.1f} {s0[1]:.1f}Q{mx:.1f} {my:.1f} {s1[0]:.1f} {s1[1]:.1f}" fill="none" stroke="{ink}" stroke-width="1.7"/>'
        if directed:o+=arrow(mx,my,*s1)
        if l:
            t=.5 if bend or state else .42;q=lambda A,M,Z:(1-t)**2*A+2*t*(1-t)*M+t*t*Z
            lx,ly=q(s0[0],mx,s1[0]),q(s0[1],my,s1[1])
            if state: lx+=nx*9;ly+=ny*9
            lab+=halo(lx,ly,l,12.5 if state else 14)
    if start:
        x,y=pos[start];o+=figs.A(x-r-24,y,x-r-1,y,w=2)
    for n,(x,y) in pos.items():
        o+=f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{r}" fill="var(--fa)" stroke="{ink}" stroke-width="1.7"/>'+(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{r-4}" fill="none" stroke="{ink}" stroke-width="1.4"/>' if n in acc else '')
        lab+=f'<text x="{x:.1f}" y="{y+4.6:.1f}" text-anchor="middle" font-size="{13 if len(n)<3 else 11.5}" font-weight="700" fill="{ink}">{html.escape(n)}</text>'
    desc=f'{"State diagram" if state else "Directed graph" if directed else "Graph"} with {len(N)} vertices: '+', '.join(f'{a} to {b}'+(f' ({l})' if l else '') for a,b,l,_ in E)
    return figure(f'<svg viewBox="0 0 360 {H:.0f}" role="img" aria-label="{html.escape(desc)}">{o}{lab}</svg>',cap)
def figure(svg,cap): return f'<figure>{svg}{f"<figcaption>{inline(cap)}</figcaption>" if cap else ""}</figure>'
# ------------------------------------------------------------ blocks
# the pages name this version, so a phone never mixes new pages with files it saved earlier
VER=hashlib.sha1(b''.join(f.read_bytes() for f in sorted([*ROOT.glob('*.py'),*ROOT.glob('*.js'),*ROOT.glob('*.css'),*SRC.glob('*.md')]))).hexdigest()[:8]
CUR=['','','']; MCQ=[]
LABEL={'rule':'Rule','watch':'Watch out','tip':'Tip','idea':'Idea','easy':'In simple words','steps':'Steps'}
ARR=lambda x:x.replace('←','\u200f←\u200f')
def ltr(h):
    """Numbers with a unit keep their order inside Arabic: 5 MHz, not MHz 5."""
    return ''.join(x if x.startswith('<') else re.sub(r'(?:(?<![\w)])[+−](?=\d))?(?:[A-Za-z0-9](?:[A-Za-z0-9 /+×÷=−%°µ-]|[.,](?! ))*)?[A-Za-z0-9%°]',lambda m:f'<bdi dir="ltr"{" class=nb"*(len(m.group(0))<17)}>{m.group(0)}</bdi>' if re.search(r'\d',m.group(0)) and re.search(r'[^\d.,]',m.group(0)) else m.group(0),x) for x in re.split(r'(<span class="m.*?</span>|<code>.*?</code>|<[^>]+>|&\w+;)',h,flags=re.S) if x)
def mcq(ls,part=0):
    out='';cur=None;qs=[]
    for l in ls:
        if l.startswith('Q:'): cur={'q':l[2:].strip(),'o':[],'w':''};qs.append(cur)
        elif l.startswith('- '): cur['o'].append((l[2:],0))
        elif l.startswith('* '): cur['o'].append((l[2:],1))
        elif l.startswith('> '): cur['w']+=l[2:]+' '
        elif l.strip(): raise SystemExit('mcq line? '+l)
    tag=plan.QPART.get(CUR[0],{}).get(CUR[1],'').split()
    for k,q in enumerate(qs):
        assert sum(o[1] for o in q['o'])==1 and len(q['o'])>=2,q
        one=f'<p class="mq">{inline(q["q"])}</p><div class="opts">'+''.join(f'<button type="button"{" data-ok" if k else ""}>{inline(o)}</button>' for o,k in q['o'])+f'</div><p class="why" hidden>{inline(q["w"].strip())}</p>'
        en=lambda s:re.sub(r' *\[\[.+?\]\]','',s)   # the id comes from the English only, so answers saved before a translation still count
        qid=hashlib.sha1((CUR[0]+en(q['q'])+str([(en(o),k) for o,k in q['o']])).encode()).hexdigest()[:8]; MCQ.append([CUR[0],CUR[1],qid,one,CUR[2]])
        pt=tag[k] if k<len(tag) else part
        out+=f'<div class="mcq" data-q="{qid}" data-c="{CUR[0]}"{f' data-p="{pt}"' if pt else ""}>{one}</div>'
    return f'<section class="check"><h3>{"Check this part" if part else "Check yourself"}</h3>{out}</section>'
def sym(ls):
    """Symbols with their names. Both languages are always visible."""
    name=lambda t:inline(re.sub(r'^(.+?)(?=: |\. |, |، |$)',r'**\1**',t,count=1))
    R=[([x.strip() for x in re.split(r' \|(?: |$)',l)]+[''])[:4] for l in ls if l.strip()];unit=any(r[3] for r in R)
    row=lambda s,e,a,u:f'<tr><td>{inline(s)}</td><td>{name(e)}<span dir="rtl" lang="ar">{ltr(name(a))}</span></td>'+(f'<td>{inline(u)}</td>' if unit else '')+'</tr>'
    return '<div class="tw" tabindex="0"><table class="sym"><thead><tr><th>Symbol</th><th>Name <span lang="ar">الاسم</span></th>'+'<th>Unit</th>'*unit+'</tr></thead><tbody>'+''.join(row(*r) for r in R)+'</tbody></table></div>'
def qa(ls):
    qs=[]
    for l in ls:
        if l.startswith('Q:'): qs.append([l[2:].strip(),''])
        elif l.startswith('A:'): qs[-1][1]=l[2:].strip()
        elif l.strip(): qs[-1][1]+='\n'+l
    return '<div class="qa">'+''.join(f'<details><summary>{inline(q)}</summary><div>{text(a)}</div></details>' for q,a in qs)+'</div>'
TR=lambda x:f'<p class="tr" dir="rtl" lang="ar">{ltr(inline(ARR(x)))}</p>'
def blocks(ls,part=0):
    out='';buf=[];i=0
    def flush():
        nonlocal out,buf
        if ''.join(buf).strip(): out+=text('\n'.join(buf))
        buf=[]
    while i<len(ls):
        l=ls[i]
        if l.startswith('```'):
            buf.append(l);i+=1
            while not ls[i].startswith('```'): buf.append(ls[i]);i+=1
            buf.append(ls[i])
        elif l.startswith('!fig '):
            flush();n,_,c=l[5:].partition('|');out+=figure(figs.get(n.strip()),c.strip())
        elif l.startswith('!graph'): flush();out+=graph(l)
        elif l.startswith('!ar '): flush();out+=TR(l[4:])
        elif l.startswith('!hint '):
            flush();a=''
            if i+1<len(ls) and ls[i+1].startswith('!ar '): i+=1;a=TR(ls[i][4:])
            out+=f'<details class="hint"><summary>Hint</summary><p>{inline(l[6:])}</p>{a}</details>'
        elif l.startswith('!app '): flush();a=l[5:].split();out+=f'<div class="app" data-app="{a[0]}"'+(f' data-arg="{a[1]}"' if a[1:] else '')+'></div>'
        elif l.startswith('!do '): flush();out+=f'<div class="app do" data-do="{l[4:].strip()}"></div>'
        elif l.startswith(':::'):
            flush();head=l[3:].strip();kind,_,title=head.partition(' ');j=i+1
            while ls[j].strip()!=':::': j+=1
            inner=ls[i+1:j];i=j
            src='';m=re.search(r'\{([^{}$\\]*)\}\s*$',title)
            if m and kind in('ex','q'): src=m.group(1);title=title[:m.start()].strip()
            if kind=='mcq': out+=mcq(inner,part or out.count('<h2'))
            elif kind=='qa': out+=qa(inner)
            elif kind=='sym': out+=sym(inner)
            elif kind in LABEL: out+=f'<aside class="box {kind}"><p class="bt"><span class="tag">{LABEL[kind]}</span> {inline(title)}</p>{blocks(inner)}</aside>'
            elif kind in('ex','q'):
                k=inner.index('---') if '---' in inner else len(inner)
                sol=blocks(inner[k+1:]) if k<len(inner) else ''
                out+=f'<section class="work {kind}"><h3>{inline(title)}</h3>{f"<p class=src>{html.escape(src)}</p>" if src else ""}{blocks(inner[:k])}'+(f'<details class="sol"><summary>Solution</summary><div>{sol}</div></details>' if sol else '')+'</section>'
            else: raise SystemExit('unknown block '+kind)
        else: buf.append(l)
        i+=1
    flush();return out
LEARN={}
def learn():
    for ch in re.split(r'^@@ ',(SRC/'learn.md').read_text(),flags=re.M)[1:]:
        k,_,b=ch.partition('\n');LEARN[k.strip()]=[x.split('\n') for x in re.split(r'^%%$',b,flags=re.M)]
LAYER=(('note','Rules, tables and pictures','القوانين والجداول والرسومات',1),('more','More from the slides','الزيادة من السلايدات',0),('ex','Solved examples','أمثلة محلولة',0),('app','Move it and see','حرّك وشوف',0),('try','Practice','تدريب',0),('mcq','Check this part','اختبر نفسك في الجزء ده',0))
def layers(vid,body):
    """A Mobile lecture part opens in layers: the explanation first, then notes, examples, practice and questions."""
    head,*ps=re.split(r'^## ',body,flags=re.M);out=blocks(head.split('\n'))
    for n,p in enumerate(ps,1):
        t,_,b=p.partition('\n')
        flow='';steps=[b] if f'{vid}.{n}' in LEARN else re.split(r'^### ',b,flags=re.M)
        if steps[1:]:   # written in teaching order: every ### is one step, practice and questions come after the last
            b=steps[0]
            for s in steps[1:]:
                name,_,x=s.partition('\n');x,cut,rest=x.partition('\n!end\n');b+=rest
                flow+=f'<details class="ly" data-l="note" open><summary>{inline(name)}</summary><div>{blocks(x.split(chr(10)),n)}</div></details>'
        B=collections.defaultdict(list);ls=b.split('\n');i=0
        while i<len(ls):
            l=ls[i];j=i+1;k='ar' if l.startswith('!ar ') else 'app' if l.startswith('!app ') else 'try' if l.startswith('!do ') else 'note'
            if l.startswith(':::'):
                while ls[j].strip()!=':::': j+=1
                j+=1;k={'ex':'ex','q':'try','mcq':'mcq'}.get(l[3:].split()[0],'note')
            B[k]+=ls[i:j];i=j
        if flow: out+=f'<h2>{inline(t)}</h2>{blocks(B["ar"])}{flow}'
        else:
            why,more=LEARN.pop(f'{vid}.{n}');B['more']=more
            out+=f'<h2>{inline(t)}</h2>{blocks(B["ar"])}<div class="learn">{blocks(why)}</div>'
        for k,name,ar,on in LAYER:
            x=blocks(B[k],n)
            c={'ex':x.count('class="work'),'try':x.count('class="work')+x.count('data-do='),'app':x.count('data-app='),'mcq':x.count('class="mcq"')}.get(k,0)
            if x: out+=f'<details class="ly" data-l="{k}"{" open" if on else ""}><summary>{name}{f" <small>{c}</small>" if c else ""}{inline(f"[[{ar}]]")}</summary><div>{x}</div></details>'
    return out
def parse(cid):
    V=[];src=(SRC/f'{cid}.md').read_text()
    # !steps q1 repeats the step boxes of that page, so they are written once
    page_=lambda i:re.search(rf'^=== {i} \|.*?(?=^=== |\Z)',src,flags=re.S|re.M).group(0)
    src=re.sub(r'^!steps (\S+)$',lambda m:'\n'.join(re.findall(r'^::: steps .*?^:::$',page_(m.group(1)),flags=re.S|re.M)),src,flags=re.M)
    for chunk in re.split(r'^=== ',src,flags=re.M)[1:]:
        head,_,body=chunk.partition('\n');p=[x.strip() for x in re.split(r'\s\|\s',head)];p+=['']*(5-len(p))
        CUR[:]=[cid,p[0],strip(inline(p[2]))]
        V.append(dict(id=p[0],g=p[1],t=p[2],s=p[3],src=p[4],h=layers(p[0],body) if cid=='mobile' and p[1]=='lectures' else blocks(body.split('\n'))))
    ids={v['id'] for v in V}
    assert len(ids)==len(V),cid
    for v in V:
        for a in re.findall(r'href="#([^"]+)"',v['h']): assert a in ids|{'practice','lab','drill','quiz','mock','solver'},(cid,v['id'],a)
    return V
strip=lambda h:html.unescape(re.sub(r'\s+',' ',re.sub(r'<[^>]+>',' ',re.sub(r'<span class="m.*?</span>',' ',h,flags=re.S)))).strip()
ICON={'solve':'M4 20l4-1L19 8l-3-3L5 16zM14 7l3 3','start':'M5 21V4M5 5h11l-2 4 2 4H5','lectures':'M4 5h7a2 2 0 0 1 2 2v13a2 2 0 0 0-2-2H4zM20 5h-5a2 2 0 0 0-2 2v13a2 2 0 0 1 2-2h5z','sheets':'M6 3h9l4 4v14H6zM9 11h7M9 15h7','exam':'M12 3l9 5-9 5-9-5zM6 11v5c3 3 9 3 12 0v-5','rules':'M4 4h16v16H4zM8 9h8M8 13h8M8 17h4','practice':'M8 5l11 7-11 7z'}
ico=lambda k:f'<svg class="ic" viewBox="0 0 24 24" aria-hidden="true"><path d="{ICON[k]}"/></svg>'
NAME='Zaker'
def page(title,desc,body,cls,scripts):
    return f'''<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1,viewport-fit=cover">
<title>{title}{'' if title.startswith(NAME) else ' | '+NAME}</title>
<meta name="description" content="{desc}">
<link rel="icon" href="assets/icon.svg" type="image/svg+xml">
<link rel="apple-touch-icon" href="assets/icon-180.png">
<link rel="manifest" href="manifest.webmanifest">
<meta name="theme-color" content="#ffffff" media="(prefers-color-scheme:light)">
<meta name="theme-color" content="#14181f" media="(prefers-color-scheme:dark)">
<script>try{{document.documentElement.dataset.theme=localStorage.getItem('rev:theme')||'';document.documentElement.style.fontSize=localStorage.getItem('rev:fs')||'';document.documentElement.dataset.ar=localStorage.getItem('rev:arabic')||'off'}}catch(e){{}}</script>
<link rel="stylesheet" href="assets/katex/katex.min.css">
<link rel="stylesheet" href="assets/style.css?{VER}">
</head>
<body class="{cls}">
{body}
{''.join(f'<script defer src="assets/{s}?{VER}"></script>' for s in scripts)}
</body>
</html>
'''
SEARCH='''<dialog id="search" aria-label="Search"><form method="dialog"><label for="sq">Search all four subjects</label><div class="srow"><input id="sq" type="search" autocomplete="off" placeholder="slip, Dijkstra, S/I, gamma"><button>Close</button></div></form><p id="sn" role="status"></p><ul id="sr"></ul></dialog>'''
SHORT={'cv':'Vision','discrete':'Discrete','energy':'Energy','mobile':'Mobile'}
I=lambda d:f'<svg class="ic" viewBox="0 0 24 24" aria-hidden="true"><path d="{d}"/></svg>'
NAV=[('index.html','home','Home','M4 11l8-7 8 7v9h-6v-6h-4v6H4z'),('plan.html','plan','Plan','M4 6h16v14H4zM4 10h16M8 3v4M16 3v4M8 14h3M8 17h6'),('play.html','play','Play','M6 8h12a4 4 0 0 1 3.6 6l-1 2.6a2.3 2.3 0 0 1-4 .5L15 15H9l-1.6 2.1a2.3 2.3 0 0 1-4-.5l-1-2.6A4 4 0 0 1 6 8zM8 10v3M6.5 11.5h3M16 11h.01M18 13h.01'),('me.html','me','Progress','M5 20V11M12 20V4M19 20v-6')]
def header(cur):
    tabs=''.join(f'<a class="{c}" href="{c}.html"{A(c==cur)}>{SHORT[c]}</a>' for c in EXAM)
    link=lambda n:f'<a href="{n[0]}"{A(cur==n[1])}>{I(n[3])}<span>{n[2]}</span></a>'
    day=lambda c:datetime.date.fromisoformat(plan.EXAMS[c])
    subs=''.join(f'<a class="{c}" href="{c}.html"><b>{dict((x,n) for x,n,_ in COURSES)[c]}</b><small>{day(c).strftime("%a")} {day(c).day} {day(c).strftime("%b")}</small></a>' for c in EXAM)
    return f'''<a class="skip" href="#main">Skip to content</a>
<header class="hd"><a class="brand" href="index.html" aria-label="Zaker, home"><svg viewBox="0 0 32 32" aria-hidden="true"><rect class="mk" x="3" y="17" width="26" height="9" rx="1"/><path class="t" d="M7 15l6 7L26 6"/></svg><b>Zaker</b><span lang="ar">ذاكر</span></a>
<nav class="top" aria-label="Main">{''.join(map(link,NAV))}</nav><nav class="subj" aria-label="Subjects">{tabs}</nav><a class="next" href="plan.html#road" data-next hidden></a><button type="button" class="now" data-clock aria-label="Clock and time left"><time data-now></time></button><div class="tools">{BTN}</div></header>
<nav class="dock" aria-label="Main, phone">{link(NAV[0])}{link(NAV[1])}<button type="button" data-subs{' aria-current="page"' if cur in SHORT else ''}>{I(ICON['lectures'])}<span>Subjects</span></button>{link(NAV[2])}{link(NAV[3])}</nav>
<dialog id="subs" class="mod" aria-label="Subjects"><h2>Subjects</h2><div class="slist">{subs}</div><form method="dialog"><button class="link">Close</button></form></dialog>'''
EXAM=sorted(plan.EXAMS,key=plan.EXAMS.get)
A=lambda on:' aria-current="page"' if on else ''
BTN='<button type="button" class="tb sr" data-search aria-label="Search">'+I('M10.5 4a6.5 6.5 0 1 0 0 13 6.5 6.5 0 0 0 0-13zM15.5 15.5 21 21')+'</button><button type="button" class="tb" data-view-btn aria-label="Display: theme, text size, Arabic">'+I('M4 19 9 5l5 14M6 14h6M15 19l3-8 3 8M16 17h4')+'</button><button type="button" class="tb fsb" data-fs aria-label="Full screen">'+I('M4 9V4h5M20 9V4h-5M4 15v5h5M20 15v5h-5')+'</button>'
RLM='\u200f'
def arabic():
    out={}
    for ch in re.split(r'^=== ',(SRC/'ar.md').read_text(),flags=re.M)[1:]:
        head,_,body=ch.partition('\n');c,i=head.split()
        out[c,i]=ltr(blocks(body.replace('←',RLM+'←'+RLM).split('\n')))
    return out
def videos(c,i):
    v=plan.VID[c][i];first=[next(x for x in v if x[0]==l) for l in('ar','en')]
    lab={'ar':'بالعربي','en':'In English'}
    card=lambda x:f'<a class="vid" href="https://www.youtube.com/watch?v={x[1]}" target="_blank" rel="noopener" data-yt="{x[1]}"><span class="th"><img loading="lazy" alt="" src="https://i.ytimg.com/vi/{x[1]}/mqdefault.jpg"><i></i></span><span class="vl">{lab[x[0]]}</span><b>{html.escape(x[2])}</b><small>{html.escape(x[3])}</small></a>'
    more=''.join(f'<li><a href="https://www.youtube.com/watch?v={x[1]}" target="_blank" rel="noopener" data-yt="{x[1]}">{html.escape(x[2])}</a> <small>{lab[x[0]]}, {html.escape(x[3])}</small></li>' for x in v if x not in first)
    return f'<details class="vids"><summary>Watch it explained <small>{len(v)}</small></summary><div class="vg">{"".join(map(card,first))}</div>'+(f'<details class="more-v"><summary>More videos for this lesson</summary><ul>{more}</ul></details>' if more else '')+'</details>'
PR={1:('must','Must'),2:('imp','Important'),3:('last','Extra')}
hrs=lambda h:f'{h:g} h'
def roadmap(c,name,T):
    why,ar,steps=plan.ROAD[c];d=datetime.date.fromisoformat(plan.EXAMS[c])
    li=''.join(f'<li data-p="{" ".join(p)}"><div class="rh"><h3>{t}</h3><span class="pr {PR[k][0]}">{PR[k][1]}</span><span class="hr">{hrs(h)}</span></div><p>{w}</p><p class="arl" dir="rtl" lang="ar">{ltr(a)}</p><p class="rl">'+''.join(f'<a href="#{x}">{T[x]}</a>' for x in p)+'</p></li>' for t,a,k,h,p,w in steps)
    skip=''.join(f'<li><a href="#{x}">{T[x]}</a></li>' for x in sorted(plan.SKIP[c]))
    return f'<p class="lead">{why}</p><p class="arl" dir="rtl" lang="ar">{ltr(ar)}</p><p class="row"><a class="big" href="plan.html">Open the plan</a><a class="ghost" href="#rules">Revision sheet</a></p><ol class="road">{li}</ol>'+(f'<aside class="box tip"><p class="bt"><span class="tag">Tip</span> Skip these for the final</p><ul>{skip}</ul></aside>' if skip else '')
def plandata(titles):
    """Sessions with an id that stays the same when the plan is edited, and the checks that nothing is forgotten."""
    S={};days=[];old=[];seen={c:set() for c in SHORT};n=collections.Counter()
    for date,kind,ses,ar in plan.DAYS:
        ids=[]
        for c,w,mins,pages in ses:
            k=f'{c}-{pages[0]}';n[k]+=1;k+=f'-{n[k]}' if n[k]>1 else ''
            assert date<plan.EXAMS[c],(k,date);seen[c]|=set(pages);ids.append(k)
            if date<plan.RENEWED.get(c,''): old.append(k)
            vid=[];V=plan.VID.get(c,{})
            for x in pages:
                for l in ('ar','en'):
                    y=next((q for q in V.get(x,[]) if q[0]==l),None)
                    if y and all(y[1]!=z[1] for z in vid): vid.append(list(y))
            S[k]=[c,w,mins,list(pages),[strip(titles[c][x]) if x in titles[c] else {'quiz':'Quiz','drill':'Drills','mock':'Mock final','solver':'Solve with me','explain':'Games that explain'}[x] for x in pages],vid]
        days.append([date,kind,ids,ar])
    for c in SHORT:
        ids=set(titles[c])-{'roadmap'};miss=ids-seen[c]-plan.SKIP[c];road={x for s in plan.ROAD[c][2] for x in s[4]}
        assert not miss and not ids-road-plan.SKIP[c],(c,miss,ids-road)
        assert not (seen[c]|road)-ids-{'quiz','drill','mock','solver','explain'},(c,(seen[c]|road)-ids)
    # v changes when the days change, so each device drops days and times it moved in the old plan once
    v=hashlib.sha1(json.dumps(days).encode()).hexdigest()[:8]
    for d in days: d.append(plan.NOTE[d[0]])
    return dict(exams=plan.EXAMS,start=plan.START,days=days,s=S,v=v,old=old,focus=sorted(plan.FOCUS))
def fold(x,at,cls='',chip=''):
    i,t,rest=re.match(r'<h2 id="([^"]+)" tabindex="-1">(.*?)</h2>(.*)',x,re.S).groups()
    return f'<details class="part{cls}" open><summary><small class="at">{at}</small><h2 id="{i}" tabindex="-1">{t}</h2>{chip}</summary><div class="pb">{rest}</div></details>'
where=lambda v,n,of:inline(v['t'])+(f', {n} of {of}' if of>1 else '')
def parts(c,v,body):
    """Lecture parts with their priority, and the short list of what matters most."""
    pri,must=plan.PRIO[c][v['id']];chunks=re.split(r'(?=<h2 id=)',body)
    assert len(chunks)-1==len(pri),(c,v['id'],len(chunks)-1,len(pri))
    out=chunks[0];links={'1':'','2':'','3':''}
    for n,(p,x) in enumerate(zip(pri,chunks[1:]),1):
        k,l=PR[int(p)];i,t=re.match(r'<h2 id="([^"]+)" tabindex="-1">(.*?)</h2>',x,re.S).groups();links[p]+=f'<a href="#{i}">{t}</a>'
        out+=fold(x,where(v,n,len(pri)),f' p{p}',f'<span class="pr {k}">{l}</span>')
    rows=''.join(f'<p class="pg"><span class="pr {PR[int(p)][0]}">{PR[int(p)][1]}</span>{l}</p>' for p,l in links.items() if l) if len(pri)>1 else ''
    btn='<button type="button" class="ghost" data-must aria-pressed="false">Show only the Must parts</button>' if '1' in pri and set(pri)!={'1'} else ''
    return f'<details class="focusbox"><summary>What matters most in this lecture</summary><ul>{"".join(f"<li>{inline(m)}</li>" for m in must.split("|"))}</ul>{rows}{btn}</details>',out
def shell(stat,maproad):
    """Home, plan, play and progress: they need only the numbers and the roadmaps."""
    names={c:n for c,n,_ in COURSES};D=lambda c:datetime.date.fromisoformat(plan.EXAMS[c]);tot=sum(s['work'] for s in stat.values())
    cards=''.join(f'''<section class="subject {c}" data-c="{c}" data-n="{stat[c]["n"]}"><h3><a href="{c}.html">{names[c]}</a>{'<span class="fb">Focus</span>' if c in plan.FOCUS else ''}</h3><p><b class="dn"></b> {D(c).strftime("%a")} {D(c).day} {D(c).strftime("%b")}, 8:45 am</p><progress max="1" value="0" aria-label="{names[c]} progress"></progress><p class="pt"></p><p class="hl"></p><p class="sl"><a href="{c}.html#roadmap">Roadmap</a><a href="{c}.html#rules">Revision sheet</a><a href="{c}.html#quiz">Quiz</a></p></section>''' for c in EXAM)
    home=f'''{header('home')}
<main id="main" class="wide"><div class="planner"><p>Loading the plan. If this stays here, reload the page.</p><noscript><p>Turn on JavaScript to see the plan. The subjects below work without it.</p></noscript></div>
<section class="subs"><h2>Subjects <a class="ghost" data-resume hidden></a></h2><div class="sgrid">{cards}</div></section>
<details class="more"><summary>How to use this site</summary><ol><li>Press <b>Start</b> on a session. The study clock runs, tells you when to take a break, and goes on when you close the page.</li><li>Press the title of a part to open or close it. Inside a part, open only what you need: rules, examples, practice. Press <b>عربي</b> when you want Arabic.</li><li>Tick <b>Got it</b> at the end of a part and the next one opens. Then press <b>Quiz me</b>: the questions come from the parts you ticked.</li><li>Solve on paper first. A solution opens one step at a time.</li><li>In Mobile, open <b>Solve with me</b> for new numbers, and <b>Mock final</b> for six questions with a timer.</li><li>Press <b>Aa</b> for theme, text size and Arabic everywhere, and the corners button for full screen.</li><li>If you miss a session, press <b>Fix my plan</b> or <b>Edit time</b>.</li></ol></details>
<details class="more"><summary>About and older pages</summary><p>{tot} questions are solved step by step. It is made from the course files on Moodle. Answers were recalculated, and places where a slide or model answer has a slip are marked. If your lecturer says something different, follow your lecturer. The videos are from other channels on YouTube.</p><p><a href="machines/index.html">Synchronous and DC machines</a>, the first revision site, and its <a href="machines/last-minute.html">last-minute check</a>.</p></details></main>
{SEARCH}'''
    base=['plan.js','app.js']
    (OUT/'index.html').write_text(page('Zaker ذاكر: study plan and final revision','Study plan and final exam revision for Computer Vision, Discrete Maths, Energy Conversion and Mobile Communication.',home,'home',base+['home.js']))
    simple=lambda f,t,d,c,js:(OUT/f).write_text(page(t,d,f'{header(c)}\n<main id="main" class="wide {c}"><noscript><p>This page needs JavaScript.</p></noscript></main>\n{SEARCH}','simple',js))
    simple('play.html','Play','Games and points from the questions of all four subjects.','play',['katex/katex.min.js','mcq.js']+base+['play.js'])
    simple('me.html','Progress','Marks needed, study time, points and badges.','me',base+['me.js'])
    maps=''.join(f'<details class="map {c}"{" open" if c==EXAM[0] else ""}><summary>{names[c]}, exam {D(c).day} {D(c).strftime("%b")}</summary>{maproad[c]}</details>' for c in EXAM)
    pl=f'''{header('plan')}
<main id="main" class="wide"><header class="ph"><h1>Study plan</h1><nav class="jump" aria-label="On this page"><a href="#days">Day by day</a><a href="#road">Road to the exams</a><a href="#maps">Subject roadmaps</a><button type="button" class="ghost" data-ics>Add to my calendar</button></nav></header>
<section id="days"><div class="planner" data-view="plan"><p>Loading the plan. If this stays here, reload the page.</p><noscript><p>Turn on JavaScript to see the plan. The roadmaps below work without it.</p></noscript></div></section>
<section id="road"><h2>Road to the exams</h2><p class="hint">Every day until the last exam. Press a session to change its day, time or length.</p><div class="roadall"></div></section>
<section id="maps"><h2>Subject roadmaps</h2><p class="hint">What to study first in each subject, and why.</p>{maps}</section></main>
{SEARCH}'''
    (OUT/'plan.html').write_text(page('Study plan','Day by day plan, the road to four final exams and a roadmap for each subject.',pl,'simple',base+['home.js']))
def build():
    learn();AR=arabic();titles={};maproad={}
    OUT.mkdir(exist_ok=True);(OUT/'assets/katex/fonts').mkdir(parents=True,exist_ok=True)
    index=[];stat={}
    for cid,name,sub in COURSES:
        V=parse(cid);views='';nav='';T={v['id']:inline(v['t']) for v in V}
        V.insert(0,dict(id='roadmap',g='start',t='Roadmap',s='What to study first',src='In lecture order, with the time set by marks and past exams',h=roadmap(cid,name,T)));maproad[cid]=re.sub(r'<p class="row">.*?</p>','',V[0]['h']).replace('href="#',f'href="{cid}.html#');T['roadmap']='Roadmap';titles[cid]=T
        for v in V:
            v['pre']=''
            if v['g']=='lectures': v['pre']=f'<details class="ar"><summary>Arabic summary <span lang="ar">الشرح بالعربي</span></summary><div dir="rtl" lang="ar">{AR.pop((cid,v["id"]))}</div></details>'+videos(cid,v['id'])
        for k,v in enumerate(V):
            n=f'<a class="prev" href="#{V[k-1]["id"]}"><small>Before</small>{inline(V[k-1]["t"])}</a>' if k else '<span></span>'
            n+=f'<a class="next" href="#{V[k+1]["id"]}"><small>Next</small>{inline(V[k+1]["t"])}</a>' if k+1<len(V) else '<a class="next" href="#practice"><small>Next</small>Practice</a>'
            hs=re.findall(r'<h2>(.*?)</h2>',v['h']);cnt=[0]
            def h2(m): cnt[0]+=1; return f'<h2 id="{v["id"]}.{cnt[0]}" tabindex="-1">'
            body=re.sub(r'<h2>',h2,v['h'])
            if v['g']=='lectures': fb,body=parts(cid,v,body); body=fb+v['pre']+body
            else: a,*q=re.split(r'(?=<h2 id=)',body);body=a+''.join(fold(x,where(v,i,len(q))) for i,x in enumerate(q,1))
            if v['id']=='rules': body=body.replace('<span class="tag">Idea</span>','<span class="tag">Steps</span>')
            toc='<details class="toc"><summary>On this page</summary><ul>'+''.join(f'<li><a href="#{v["id"]}.{i+1}">{h}</a></li>' for i,h in enumerate(hs))+'</ul></details>' if len(hs)>2 and v['id']=='rules' else ''
            pdf=f'<a class="ghost" href="assets/{cid}-revision-sheet.pdf" download>Download as PDF</a>' if v['id']=='rules' else ''
            clk='' if v['g']=='start' else f'<button type="button" class="big" data-start="{v["id"]}" data-title="{html.escape(strip(T[v["id"]]))}">Start the clock</button><button type="button" class="tb" data-fs>Full screen</button>'
            sol='<button type="button" class="tb" data-sols aria-pressed="false">Open all solutions</button>' if 'class="sol"' in v['h'] else ''
            views+=f'<article id="v-{v["id"]}" data-g="{v["g"]}" hidden><header class="vh"><h1 tabindex="-1"><span>{name+" " if v["id"]=="rules" else ""}{inline(v["t"])}</span> {inline(v["s"])}</h1><p class="src">{html.escape(v["src"])}</p><div class="vt">{clk}{sol}{pdf}{"" if v["g"]=="start" else f'<label class="done"><input type="checkbox" data-done="{v["id"]}"> Done</label>'}</div></header>{toc}{body}<nav class="pn" aria-label="Pages">{n}</nav></article>\n'
            index.append([cid,v['id'],strip(v['t'])+': '+strip(v['s']),'',v['g']])
            for i,h in enumerate(hs): index.append([cid,f'{v["id"]}.{i+1}',strip(h),strip(v['t']),v['g']])
            for h in re.findall(r'<section class="work \w+"><h3>(.*?)</h3>',v['h'],flags=re.S)+re.findall(r'<p class="bt"><span class="tag">\w+[^<]*</span> (.*?)</p>',v['h'],flags=re.S):
                if len(strip(h))>3: index.append([cid,v['id'],strip(h),strip(v['t']),v['g']])
        for g,gn in GROUPS:
            items=[v for v in V if v['g']==g]
            if not items: continue
            nav+=f'<section data-g="{g}"><h2>{gn}</h2><ul>'+''.join(f'<li><a href="#{v["id"]}"><b>{inline(v["t"])}</b><span>{inline(v["s"])}</span></a></li>' for v in items)+'</ul></section>'
        nav+='<section data-g="practice"><h2>Practice</h2><ul id="pnav"></ul></section>'
        tabs=''.join(f'<button type="button" data-tab="{g}">{n}</button>' for g,n in (('start','Roadmap'),('lectures','Lectures'),('solve','Six questions'),('sheets','Sheets'),('exam','Exam'),('rules','Revision'),('practice','Practice')) if g=='practice' or any(v['g']==g for v in V))
        body=f'''{header(cid)}
<div class="shell"><nav class="side" aria-label="{name}"><div class="prog"><progress max="{len(V)-1}" value="0"></progress><span></span></div>{nav}</nav>
<main id="main" tabindex="-1">
{views}<article id="v-practice" data-g="practice" hidden></article>
</main></div>
<nav class="tabs" aria-label="Sections">{tabs}</nav>
<dialog id="drawer" aria-label="Pages"><div class="dh"><strong></strong><button type="button" data-close>Close</button></div><div class="db"></div></dialog>
{SEARCH}'''
        (OUT/f'{cid}.html').write_text(page(f'{name} final revision',f'{name} final exam revision: every lecture explained, sheets and past exams solved, rules, drawings, games and a quiz.',body,'course '+cid,['katex/katex.min.js','plan.js','app.js','practice.js']+(['apps.js','solve.js'] if cid=='mobile' else [])).replace('<body ',f'<body data-course="{cid}" data-name="{name}" '))
        allh=''.join(v['h'] for v in V)
        stat[cid]=dict(n=len(V)-1,lec=sum(v['g']=='lectures' for v in V),work=allh.count('<section class="work'),q=allh.count('class="mcq"'))
    (OUT/'assets/search.js').write_text('window.IDX='+json.dumps(index,ensure_ascii=False,separators=(',',':')))
    assert not AR and not LEARN,(AR.keys(),LEARN.keys())
    shell(stat,maproad)
    ids=[m[2] for m in MCQ];assert len(ids)==len(set(ids)),[i for i in ids if ids.count(i)>1]
    (OUT/'assets/mcq.js').write_text('window.MCQ='+json.dumps(MCQ,ensure_ascii=False,separators=(',',':')))
    (OUT/'assets/plan.js').write_text('window.PLAN='+json.dumps(plandata(titles),ensure_ascii=False,separators=(',',':')))
    # last-minute.html moved into machines/: keep the old link alive
    (OUT/'last-minute.html').write_text('<!DOCTYPE html><html lang="en"><meta charset="utf-8"><title>Moved</title><meta http-equiv="refresh" content="0;url=machines/last-minute.html"><p><a href="machines/last-minute.html">Last-minute check</a></p></html>')
    nm=ROOT/'node_modules'
    if not (OUT/'assets/katex/katex.min.js').exists():
        shutil.copy(nm/'katex/dist/katex.min.js',OUT/'assets/katex/');shutil.copy(nm/'katex/dist/katex.min.css',OUT/'assets/katex/')
        for f in (nm/'katex/dist/fonts').glob('*.woff2'): shutil.copy(f,OUT/'assets/katex/fonts/')
        shutil.copy(nm/'@fontsource-variable/atkinson-hyperlegible-next/files/atkinson-hyperlegible-next-latin-wght-normal.woff2',OUT/'assets/font.woff2')
        shutil.copy(nm/'@fontsource-variable/readex-pro/files/readex-pro-arabic-wght-normal.woff2',OUT/'assets/ar.woff2')
    # works without internet: the worker keeps the pages of this version
    (OUT/'sw.js').write_text((ROOT/'sw.js').read_text().replace('__VER__',VER))
    (OUT/'manifest.webmanifest').write_text(json.dumps(dict(name='Zaker ذاكر: final revision',short_name='Zaker',start_url='index.html',scope='./',display='standalone',background_color='#ffffff',theme_color='#ffffff',icons=[dict(src='assets/icon-512.png',sizes='512x512',type='image/png',purpose='any maskable'),dict(src='assets/icon-180.png',sizes='180x180',type='image/png')]),ensure_ascii=False))
    for f in('style.css','app.js','home.js','play.js','me.js','practice.js','apps.js','solve.js','icon.svg','icon-180.png','icon-512.png'):
        if (ROOT/f).exists(): shutil.copy(ROOT/f,OUT/'assets/')
    (ROOT/'tex.json').write_text(json.dumps(sorted(set(TEX))))
    r=subprocess.run(['node','-e','''const k=require("katex"),a=require("./tex.json");let b=0;const w=console.warn;console.warn=()=>{};for(const[x,d]of a){try{k.renderToString(x,{displayMode:!!d,throwOnError:true,strict:false})}catch(e){b++;console.log(x.slice(0,120)," => ",e.message.slice(0,120))}}console.log(a.length,"formulas,",b,"bad");process.exit(b?1:0)'''],cwd=ROOT,capture_output=True,text=True)
    print(r.stdout,r.stderr[:500]);print(stat)
    for f in OUT.glob('*.html'): print(f.name,f.stat().st_size)
if __name__=='__main__': build()
