#!/usr/bin/env python3
"""content/*.md -> static pages. Run: python3 build.py"""
import re,html,json,math,subprocess,shutil,pathlib,datetime
from markdown_it import MarkdownIt
import figs,plan
ROOT=pathlib.Path(__file__).parent; SRC=ROOT.parent/'content'; OUT=ROOT.parent/'site'
COURSES=[('cv','Computer Vision','Advanced topics in AI'),('discrete','Discrete Maths','Advanced topics in engineering'),('energy','Energy Conversion','ESE551'),('mobile','Mobile Communication','ECE552')]
GROUPS=[('start','Start here'),('lectures','Lectures'),('sheets','Sheets solved'),('exam','Exam revision'),('rules','Rules')]
md=MarkdownIt('commonmark',{'breaks':True,'html':False}).enable(['table','strikethrough'])
TEX=[]
# ------------------------------------------------------------ inline maths and markdown
def protect(t):
    st=[]
    def keep(h): st.append(h); return f'\ue000{len(st)-1}\ue001'
    def tex(m,d):
        x=m.group(1).strip(); TEX.append((x,d)); return keep(f'<span class="m{" d" if d else ""}">{html.escape(x)}</span>')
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
LABEL={'rule':'Rule','watch':'Watch out','tip':'Tip','idea':'Idea'}
def mcq(ls):
    out='';cur=None;qs=[]
    for l in ls:
        if l.startswith('Q:'): cur={'q':l[2:].strip(),'o':[],'w':''};qs.append(cur)
        elif l.startswith('- '): cur['o'].append((l[2:],0))
        elif l.startswith('* '): cur['o'].append((l[2:],1))
        elif l.startswith('> '): cur['w']+=l[2:]+' '
        elif l.strip(): raise SystemExit('mcq line? '+l)
    for q in qs:
        assert sum(o[1] for o in q['o'])==1 and len(q['o'])>=2,q
        out+=f'<div class="mcq"><p class="mq">{inline(q["q"])}</p><div class="opts">'+''.join(f'<button type="button"{" data-ok" if k else ""}>{inline(o)}</button>' for o,k in q['o'])+f'</div><p class="why" hidden>{inline(q["w"].strip())}</p></div>'
    return f'<section class="check"><h3>Check yourself</h3>{out}</section>'
def qa(ls):
    qs=[]
    for l in ls:
        if l.startswith('Q:'): qs.append([l[2:].strip(),''])
        elif l.startswith('A:'): qs[-1][1]=l[2:].strip()
        elif l.strip(): qs[-1][1]+='\n'+l
    return '<div class="qa">'+''.join(f'<details><summary>{inline(q)}</summary><div>{text(a)}</div></details>' for q,a in qs)+'</div>'
def blocks(ls):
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
        elif l.startswith(':::'):
            flush();head=l[3:].strip();kind,_,title=head.partition(' ');j=i+1
            while ls[j].strip()!=':::': j+=1
            inner=ls[i+1:j];i=j
            src='';m=re.search(r'\{([^{}$\\]*)\}\s*$',title)
            if m and kind in('ex','q'): src=m.group(1);title=title[:m.start()].strip()
            if kind=='mcq': out+=mcq(inner)
            elif kind=='qa': out+=qa(inner)
            elif kind in LABEL: out+=f'<aside class="box {kind}"><p class="bt"><span class="tag">{LABEL[kind]}</span> {inline(title)}</p>{blocks(inner)}</aside>'
            elif kind in('ex','q'):
                k=inner.index('---') if '---' in inner else len(inner)
                sol=blocks(inner[k+1:]) if k<len(inner) else ''
                out+=f'<section class="work {kind}"><h3>{inline(title)}</h3>{f"<p class=src>{html.escape(src)}</p>" if src else ""}{blocks(inner[:k])}'+(f'<details class="sol"><summary>Solution</summary><div>{sol}</div></details>' if sol else '')+'</section>'
            else: raise SystemExit('unknown block '+kind)
        else: buf.append(l)
        i+=1
    flush();return out
def parse(cid):
    V=[]
    for chunk in re.split(r'^=== ',(SRC/f'{cid}.md').read_text(),flags=re.M)[1:]:
        head,_,body=chunk.partition('\n');p=[x.strip() for x in re.split(r'\s\|\s',head)];p+=['']*(5-len(p))
        V.append(dict(id=p[0],g=p[1],t=p[2],s=p[3],src=p[4],h=blocks(body.split('\n'))))
    ids={v['id'] for v in V}
    assert len(ids)==len(V),cid
    for v in V:
        for a in re.findall(r'href="#([^"]+)"',v['h']): assert a in ids|{'practice','lab','drill','quiz'},(cid,v['id'],a)
    return V
strip=lambda h:html.unescape(re.sub(r'\s+',' ',re.sub(r'<[^>]+>',' ',re.sub(r'<span class="m.*?</span>',' ',h,flags=re.S)))).strip()
ICON={'start':'M5 21V4M5 5h11l-2 4 2 4H5','lectures':'M4 5h7a2 2 0 0 1 2 2v13a2 2 0 0 0-2-2H4zM20 5h-5a2 2 0 0 0-2 2v13a2 2 0 0 1 2-2h5z','sheets':'M6 3h9l4 4v14H6zM9 11h7M9 15h7','exam':'M12 3l9 5-9 5-9-5zM6 11v5c3 3 9 3 12 0v-5','rules':'M4 4h16v16H4zM8 9h8M8 13h8M8 17h4','practice':'M8 5l11 7-11 7z'}
ico=lambda k:f'<svg class="ic" viewBox="0 0 24 24" aria-hidden="true"><path d="{ICON[k]}"/></svg>'
def page(title,desc,body,cls,scripts):
    return f'''<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1,viewport-fit=cover">
<title>{title}</title>
<meta name="description" content="{desc}">
<link rel="icon" href="assets/icon.svg" type="image/svg+xml">
<script>try{{document.documentElement.dataset.theme=localStorage.getItem('rev:theme')||''}}catch(e){{}}</script>
<link rel="stylesheet" href="assets/katex/katex.min.css">
<link rel="stylesheet" href="assets/style.css">
</head>
<body class="{cls}">
{body}
{''.join(f'<script defer src="assets/{s}"></script>' for s in scripts)}
</body>
</html>
'''
SEARCH='''<dialog id="search" aria-label="Search"><form method="dialog"><label for="sq">Search all four subjects</label><div class="srow"><input id="sq" type="search" autocomplete="off" placeholder="slip, Dijkstra, S/I, gamma"><button>Close</button></div></form><p id="sn" role="status"></p><ul id="sr"></ul></dialog>'''
SHORT={'cv':'Vision','discrete':'Discrete','energy':'Energy','mobile':'Mobile'}
I=lambda d:f'<svg class="ic" viewBox="0 0 24 24" aria-hidden="true"><path d="{d}"/></svg>'
def header(cur):
    tabs=''.join(f'<a class="{c}" href="{c}.html"{A(c==cur)}>{SHORT[c]}</a>' for c in ('discrete','mobile','energy','cv'))
    return f'''<a class="skip" href="#main">Skip to content</a>
<header class="hd"><div class="bar"><a class="brand" href="index.html" aria-label="Final revision, home"><svg viewBox="0 0 32 32" aria-hidden="true"><path class="g" d="M4 11h24M4 18h24M4 25h24M11 4v24M18 4v24M25 4v24"/><path class="t" d="M6 17l7 8L27 6"/></svg><b>Final revision</b></a><a class="next" href="plan.html" data-next hidden></a><div class="tools">{BTN}</div></div>
<nav class="subj" aria-label="Main"><a class="hm" href="index.html"{A(cur=="home")}>Home</a><a class="pl" href="plan.html"{A(cur=="plan")}>Plan</a>{tabs}</nav></header>'''
A=lambda on:' aria-current="page"' if on else ''
BTN='<button type="button" class="tb" data-search aria-label="Search">'+I('M10.5 4a6.5 6.5 0 1 0 0 13 6.5 6.5 0 0 0 0-13zM15.5 15.5 21 21')+'<span>Search</span></button><button type="button" class="tb" data-theme-btn aria-label="Switch between light and dark">'+I('M12 3a9 9 0 1 0 9 9 7 7 0 0 1-9-9z')+'<span>Theme</span></button>'
RLM='\u200f'
def arabic():
    out={}
    for ch in re.split(r'^=== ',(SRC/'ar.md').read_text(),flags=re.M)[1:]:
        head,_,body=ch.partition('\n');c,i=head.split()
        out[c,i]=blocks(body.replace('←',RLM+'←'+RLM).split('\n'))
    return out
def videos(c,i):
    v=plan.VID[c][i];first=[next(x for x in v if x[0]==l) for l in('ar','en')]
    lab={'ar':'بالعربي','en':'In English'}
    card=lambda x:f'<a class="vid" data-yt="{x[1]}" href="https://www.youtube.com/watch?v={x[1]}" target="_blank" rel="noopener"><span class="th"><img loading="lazy" alt="" src="https://i.ytimg.com/vi/{x[1]}/mqdefault.jpg"><i></i></span><span class="vl">{lab[x[0]]}</span><b>{html.escape(x[2])}</b><small>{html.escape(x[3])}</small></a>'
    more=''.join(f'<li><a href="https://www.youtube.com/watch?v={x[1]}" target="_blank" rel="noopener">{html.escape(x[2])}</a> <small>{lab[x[0]]}, {html.escape(x[3])}</small></li>' for x in v if x not in first)
    return f'<section class="vids" aria-label="Videos"><h2 class="vh2">Watch it explained</h2><div class="vg">{"".join(map(card,first))}</div>'+(f'<details class="more-v"><summary>More videos for this lesson</summary><ul>{more}</ul></details>' if more else '')+'</section>'
PR={1:('must','Must'),2:('imp','Important'),3:('last','If you have time')}
hrs=lambda h:f'{h:g} h'
def roadmap(c,name,T):
    why,ar,steps=plan.ROAD[c];d=datetime.date.fromisoformat(plan.EXAMS[c])
    li=''.join(f'<li data-p="{" ".join(p)}"><div class="rh"><h3>{t}</h3><span class="pr {PR[k][0]}">{PR[k][1]}</span><span class="hr">{hrs(h)}</span></div><p>{w}</p><p class="arl" dir="rtl" lang="ar">{a}</p><p class="rl">'+''.join(f'<a href="#{x}">{T[x]}</a>' for x in p)+'</p></li>' for t,a,k,h,p,w in steps)
    skip=''.join(f'<li><a href="#{x}">{T[x]}</a></li>' for x in sorted(plan.SKIP[c]))
    return f'<p class="lead">{why}</p><p class="arl" dir="rtl" lang="ar">{ar}</p><p class="row"><a class="big" href="plan.html">See the day by day plan</a></p><ol class="road">{li}</ol>'+(f'<aside class="box tip"><p class="bt"><span class="tag">Tip</span> Skip these for the final</p><ul>{skip}</ul></aside>' if skip else '')
clock=lambda m:f'{(m//60-1)%12+1}:{m%60:02d} '+('am' if m<720 else 'pm')
def planpage(titles):
    ex={v:k for k,v in plan.EXAMS.items()};names={c:n for c,n,_ in COURSES};out='';seen={c:set() for c in names}
    for date,kind,ses,ar in plan.DAYS:
        d=datetime.date.fromisoformat(date);lab,m=plan.KIND[kind];tot=sum(s[2] for s in ses);rows='';worked=0;lunch=False
        if date in ex:
            c=ex[date];rows+=f'<li class="exam {c}"><span class="tm">8:45 am</span><div><b>{names[c]} final exam</b><small>Until 11:45. Read only the <a href="{c}.html#rules">rules page</a> in the morning.</small></div></li>'
        for k,(c,w,mins,pages) in enumerate(ses):
            seen[c]|=set(pages);key=f'{date}:{k}'
            if m>=13*60 and m<16*60 and worked>=150 and not lunch: m+=45;lunch=True
            rows+=f'<li class="{c}"><input type="checkbox" id="k{key}" data-plan="{key}"><div><label for="k{key}"><b>{w}</b></label><small><span class="tm">{clock(m)} to {clock(m+mins)}</span> <span class="cn">{SHORT[c]}</span> '+' '.join(f'<a href="{c}.html#{x}">{titles[c].get(x,"Quiz" if x=="quiz" else "Drills")}</a>' for x in pages)+'</small></div></li>'
            m+=mins+(15 if kind=='short' else 25);worked+=mins
        out+=f'<section class="day {kind}" id="d{date}" data-date="{date}"><header><h2>{d.strftime("%A")} <span>{d.day} {d.strftime("%B")}</span></h2><p>{lab}{f", {tot/60:g} hours" if tot else ""}</p></header><ul>{rows}</ul><p class="arl" dir="rtl" lang="ar">{ar}</p></section>'
    for c in names:
        ids=set(titles[c])-{'roadmap'};miss=ids-seen[c]-plan.SKIP[c];road={x for s in plan.ROAD[c][2] for x in s[4]}
        assert not miss and not ids-road-plan.SKIP[c],(c,miss,ids-road)
        assert not (seen[c]|road)-ids-{'quiz','drill'},(c,(seen[c]|road)-ids)
        assert all(x[0]<=plan.EXAMS[c] for x in plan.DAYS if any(s[0]==c for s in x[2])),c
    return out
def build():
    AR=arabic();titles={}
    OUT.mkdir(exist_ok=True);(OUT/'assets/katex/fonts').mkdir(parents=True,exist_ok=True)
    index=[];stat={}
    for cid,name,sub in COURSES:
        V=parse(cid);views='';nav='';T={v['id']:inline(v['t']) for v in V}
        V.insert(0,dict(id='roadmap',g='start',t='Roadmap',s='What to study first',src='Ordered by marks and by what past exams asked',h=roadmap(cid,name,T)));T['roadmap']='Roadmap';titles[cid]=T
        for v in V:
            if v['g']=='lectures': v['h']=f'<details class="ar" open><summary dir="rtl" lang="ar">الشرح بالعربي</summary><div dir="rtl" lang="ar">{AR.pop((cid,v["id"]))}</div></details>'+videos(cid,v['id'])+v['h']
        for k,v in enumerate(V):
            n=f'<a class="prev" href="#{V[k-1]["id"]}"><small>Before</small>{inline(V[k-1]["t"])}</a>' if k else '<span></span>'
            n+=f'<a class="next" href="#{V[k+1]["id"]}"><small>Next</small>{inline(V[k+1]["t"])}</a>' if k+1<len(V) else '<a class="next" href="#practice"><small>Next</small>Practice</a>'
            hs=re.findall(r'<h2>(.*?)</h2>',v['h']);cnt=[0]
            def h2(m): cnt[0]+=1; return f'<h2 id="{v["id"]}.{cnt[0]}" tabindex="-1">'
            body=re.sub(r'<h2>',h2,v['h'])
            toc='<details class="toc"><summary>On this page</summary><ul>'+''.join(f'<li><a href="#{v["id"]}.{i+1}">{h}</a></li>' for i,h in enumerate(hs))+'</ul></details>' if len(hs)>2 else ''
            sol='<button type="button" class="tb" data-sols aria-pressed="false">Open all solutions</button>' if 'class="sol"' in v['h'] else ''
            views+=f'<article id="v-{v["id"]}" data-g="{v["g"]}" hidden><header class="vh"><h1 tabindex="-1"><span>{inline(v["t"])}</span> {inline(v["s"])}</h1><p class="src">{html.escape(v["src"])}</p><div class="vt">{sol}{"" if v["g"]=="start" else f'<label class="done"><input type="checkbox" data-done="{v["id"]}"> Done</label>'}</div></header>{toc}{body}<nav class="pn" aria-label="Pages">{n}</nav></article>\n'
            index.append([cid,v['id'],strip(v['t'])+': '+strip(v['s']),'',v['g']])
            for i,h in enumerate(hs): index.append([cid,f'{v["id"]}.{i+1}',strip(h),strip(v['t']),v['g']])
            for h in re.findall(r'<section class="work \w+"><h3>(.*?)</h3>',v['h'],flags=re.S)+re.findall(r'<p class="bt"><span class="tag">\w+[^<]*</span> (.*?)</p>',v['h'],flags=re.S):
                if len(strip(h))>3: index.append([cid,v['id'],strip(h),strip(v['t']),v['g']])
        for g,gn in GROUPS:
            items=[v for v in V if v['g']==g]
            nav+=f'<section data-g="{g}"><h2>{gn}</h2><ul>'+''.join(f'<li><a href="#{v["id"]}"><b>{inline(v["t"])}</b><span>{inline(v["s"])}</span></a></li>' for v in items)+'</ul></section>'
        nav+='<section data-g="practice"><h2>Practice</h2><ul id="pnav"></ul></section>'
        tabs=''.join(f'<button type="button" data-tab="{g}">{ico(g)}{n}</button>' for g,n in (('start','Roadmap'),('lectures','Lectures'),('sheets','Sheets'),('exam','Exam'),('rules','Rules'),('practice','Practice')))
        body=f'''{header(cid)}
<div class="shell"><nav class="side" aria-label="{name}"><div class="prog"><progress max="{len(V)-1}" value="0"></progress><span></span></div>{nav}</nav>
<main id="main" tabindex="-1">
{views}<article id="v-practice" data-g="practice" hidden></article>
</main></div>
<nav class="tabs" aria-label="Sections">{tabs}</nav>
<dialog id="drawer" aria-label="Pages"><div class="dh"><strong></strong><button type="button" data-close>Close</button></div><div class="db"></div></dialog>
{SEARCH}'''
        (OUT/f'{cid}.html').write_text(page(f'{name} final revision',f'{name} final exam revision: every lecture explained, sheets and past exams solved, rules, drawings, games and a quiz.',body,'course '+cid,['katex/katex.min.js','plan.js','app.js','practice.js']).replace('<body ',f'<body data-course="{cid}" data-name="{name}" '))
        allh=''.join(v['h'] for v in V)
        stat[cid]=dict(n=len(V)-1,lec=sum(v['g']=='lectures' for v in V),work=allh.count('<section class="work'),q=allh.count('class="mcq"'))
    (OUT/'assets/search.js').write_text('window.IDX='+json.dumps(index,ensure_ascii=False,separators=(',',':')))
    pic={'cv':figs.F['canny'],'discrete':figs.F['special'],'energy':figs.F['core'],'mobile':figs.F['cluster']}
    line={'cv':'Images, filters, edges, features, cameras, CNNs','discrete':'Logic, proofs, sets, graphs, trees, machines','energy':'Magnetism, induction, synchronous and DC machines','mobile':'Cells, path loss, GSM, UMTS, LTE'}
    cards=''.join(f'<a class="sheet {c}" href="{c}.html" data-c="{c}" data-n="{stat[c]["n"]}"><div class="pic" aria-hidden="true">{pic[c]}</div><h2>{n}</h2><p>{line[c]}</p><p class="cnt">{stat[c]["work"]} solved questions, {stat[c]["q"]} quick checks</p><progress max="{stat[c]["n"]}" value="0" aria-label="{n} progress"></progress><span class="pt">Not started</span></a>' for c,n,_ in sorted(COURSES,key=lambda x:plan.EXAMS[x[0]]))
    tot=sum(s['work'] for s in stat.values())
    assert not AR,AR.keys()
    ex=sorted(plan.EXAMS,key=plan.EXAMS.get);names={c:n for c,n,_ in COURSES};D=lambda c:datetime.date.fromisoformat(plan.EXAMS[c])
    count=''.join(f'<li class="{c}" data-exam="{plan.EXAMS[c]}"><a href="{c}.html"><b>{names[c]}</b><span class="dn">{D(c).day} {D(c).strftime("%b")}</span><small>{D(c).strftime("%a")} {D(c).day} {D(c).strftime("%b")}, 8:45 am</small></a></li>' for c in ex)
    home=f'''{header('home')}
<main id="main" class="homep"><section class="hero"><div><h1>Four finals, one place to revise</h1><p>Every lecture explained in English and Arabic, {tot} questions solved step by step, and a plan for each day until the last exam.</p><p class="row"><a class="big" href="plan.html">Open today's plan</a><button type="button" class="ghost" data-search>Search a topic</button><a class="ghost" data-resume hidden></a></p></div><section class="today" aria-label="Today"><h2>Today</h2><ul data-today></ul><noscript><p>Turn on JavaScript to see today here, or open the <a href="plan.html">full plan</a>.</p></noscript></section></section>
<ol class="count" aria-label="Exam dates">{count}</ol>
<section class="sheets" aria-label="Subjects">{cards}</section>
<section class="more"><h2>How to use it</h2><ol><li>Open <b>Plan</b> and do today's sessions. Tick each one when you finish.</li><li>In each lecture read the Arabic summary, watch one video if the idea is new, then read the page.</li><li>Solve the sheet and past exam questions on paper, then open the solution.</li><li>Do the drills and the quiz until you get 9 out of 10. On the last night, only read <b>Rules</b>.</li></ol>
<h2>Older pages</h2><p><a href="machines/index.html">Synchronous and DC machines</a>, the first revision site with the phasor lab and minigames, and its <a href="machines/last-minute.html">last-minute check</a>.</p>
<p class="note">Made from the course files on Moodle. Answers were recalculated, and places where a slide or model answer has a slip are marked. If your lecturer says something different, follow your lecturer. The videos are from other channels on YouTube.</p></section></main>
{SEARCH}'''
    (OUT/'index.html').write_text(page('Final revision: four subjects','Final exam revision for Computer Vision, Discrete Maths, Energy Conversion and Mobile Communication.',home,'home',['plan.js','app.js']))
    days=planpage(titles)
    pl=f'''{header('plan')}
<main id="main" class="planp"><header class="ph"><h1>Study plan</h1><p>25 December to 18 January, one subject at a time. Energy starts early in small pieces, because its gap is short.</p><p class="arl" dir="rtl" lang="ar">كل يوم له جلسات محددة. علم على اللي خلصته، واللي يفوتك هيظهر فوق عشان تعوضه. الأوقات اقتراح، غيرها زي ما يناسبك.</p><div class="pbar"><progress max="1" value="0" aria-label="Plan progress"></progress><span></span></div></header>
<section class="late" hidden><h2>Not finished yet</h2><ul></ul></section>
<button type="button" class="ghost past" aria-expanded="false" hidden>Show past days</button>
<div class="days">{days}</div></main>
{SEARCH}'''
    (OUT/'plan.html').write_text(page('Study plan','Day by day study plan for four final exams, 25 December to 18 January.',pl,'plan',['plan.js','app.js']))
    (OUT/'assets/plan.js').write_text('window.PLAN='+json.dumps(dict(exams=plan.EXAMS,days=[[d,k,[[c,w,m,p[0]] for c,w,m,p in ss]] for d,k,ss,_ in plan.DAYS]),ensure_ascii=False,separators=(',',':')))
    # last-minute.html moved into machines/: keep the old link alive
    (OUT/'last-minute.html').write_text('<!DOCTYPE html><html lang="en"><meta charset="utf-8"><title>Moved</title><meta http-equiv="refresh" content="0;url=machines/last-minute.html"><p><a href="machines/last-minute.html">Last-minute check</a></p></html>')
    nm=ROOT/'node_modules'
    shutil.copy(nm/'katex/dist/katex.min.js',OUT/'assets/katex/');shutil.copy(nm/'katex/dist/katex.min.css',OUT/'assets/katex/')
    for f in (nm/'katex/dist/fonts').glob('*.woff2'): shutil.copy(f,OUT/'assets/katex/fonts/')
    shutil.copy(nm/'@fontsource-variable/atkinson-hyperlegible-next/files/atkinson-hyperlegible-next-latin-wght-normal.woff2',OUT/'assets/font.woff2')
    shutil.copy(nm/'@fontsource-variable/readex-pro/files/readex-pro-arabic-wght-normal.woff2',OUT/'assets/ar.woff2')
    for f in('style.css','app.js','practice.js','icon.svg'):
        if (ROOT/f).exists(): shutil.copy(ROOT/f,OUT/'assets/')
    (ROOT/'tex.json').write_text(json.dumps(sorted(set(TEX))))
    r=subprocess.run(['node','-e','''const k=require("katex"),a=require("./tex.json");let b=0;const w=console.warn;console.warn=()=>{};for(const[x,d]of a){try{k.renderToString(x,{displayMode:!!d,throwOnError:true,strict:false})}catch(e){b++;console.log(x.slice(0,120)," => ",e.message.slice(0,120))}}console.log(a.length,"formulas,",b,"bad");process.exit(b?1:0)'''],cwd=ROOT,capture_output=True,text=True)
    print(r.stdout,r.stderr[:500]);print(stat)
    for f in OUT.glob('*.html'): print(f.name,f.stat().st_size)
if __name__=='__main__': build()
