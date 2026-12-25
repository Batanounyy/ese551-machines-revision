#!/usr/bin/env python3
"""Writes the plan, videos, roadmaps, header, scripts and the four small pages into the built site at the repository root,
without the markdown files. Use it when only plan.py, the scripts or the style changed. Run: python3 apply.py"""
import re,sys,types,json,shutil,pathlib
sys.modules['figs']=types.SimpleNamespace()  # figures are already drawn in the pages
sys.modules['markdown_it']=types.SimpleNamespace(MarkdownIt=lambda *a,**k:types.SimpleNamespace(enable=lambda *a,**k:None))
import build,plan
ROOT=pathlib.Path(__file__).parent;SITE=ROOT.parent.parent
build.OUT=SITE
titles={};stat={};maproad={}
art=lambda h,i:re.search(rf'<article id="v-{re.escape(i)}" .*?</article>\n',h,re.S)
for c,name,_ in build.COURSES:
    f=SITE/f'{c}.html';h=f.read_text()
    T={i:t for i,t in re.findall(r'<li><a href="#([^"]+)"><b>(.*?)</b><span>',h)}
    assert 'roadmap' in T and len(T)>10,c
    titles[c]=T
    stat[c]=dict(n=len(T)-1,work=h.count('<section class="work'),q=h.count('class="mcq"'))
    rm=build.roadmap(c,name,T)
    maproad[c]=re.sub(r'<p class="row">.*?</p>','',rm).replace('href="#',f'href="{c}.html#')
    old=re.search(r'assets/style\.css\?(\w+)',h).group(1)
    # header and subjects menu
    a=h.index('<a class="skip"');b=h.index('</dialog>',h.index('<dialog id="subs"'))+len('</dialog>')
    h=h[:a]+build.header(c)+h[b:]
    # roadmap view: the new order
    m=art(h,'roadmap');x=m.group(0)
    i=x.index('</header>')+len('</header>');j=x.index('<nav class="pn"')
    x=x[:i]+rm+x[j:]
    x=re.sub(r'<p class="src">[^<]*</p>','<p class="src">In lecture order, with the time set by marks and past exams</p>',x,1)
    h=h[:m.start()]+x+h[m.end():]
    # videos of each lecture
    for i in plan.VID[c]:
        m=art(h,i);x=m.group(0);n=x.count('<section class="vids"')
        assert n==1,(c,i,n)
        x=re.sub(r'<section class="vids" aria-label="Videos">.*?</section>',lambda _:build.videos(c,i),x,count=1,flags=re.S)
        h=h[:m.start()]+x+h[m.end():]
    h=h.replace('?'+old,'?'+build.VER)
    f.write_text(h);print(c,stat[c],'videos',len(plan.VID[c]))
build.shell(stat,maproad)
(SITE/'assets/plan.js').write_text('window.PLAN='+json.dumps(build.plandata(titles),ensure_ascii=False,separators=(',',':')))
for f in('style.css','app.js','home.js','play.js','me.js','practice.js','icon.svg'):
    shutil.copy(ROOT/f,SITE/'assets/')
print('version',build.VER)
