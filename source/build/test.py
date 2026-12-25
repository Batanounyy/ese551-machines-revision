import sys,json
from playwright.sync_api import sync_playwright
U='file:///home/claude/rev/site/' if len(sys.argv)<2 else sys.argv[1]
bad=[]
with sync_playwright() as p:
    b=p.chromium.launch()
    for w,h,sch in((390,844,'light'),(1280,860,'dark')):
        pg=b.new_page(viewport={'width':w,'height':h},color_scheme=sch);err=[]
        pg.on('console',lambda m:err.append(m.text) if m.type=='error' and 'ERR_' not in m.text else None);pg.on('pageerror',lambda e:err.append('PE '+str(e)))
        for c in('cv','discrete','energy','mobile'):
            pg.goto(U+c+'.html');pg.wait_for_timeout(300)
            ids=pg.evaluate("[...document.querySelectorAll('.side a')].map(a=>a.hash.slice(1))")
            for i in ids:
                pg.evaluate("h=>location.hash=h",i);pg.wait_for_timeout(60)
                pg.evaluate("document.querySelectorAll('main>article:not([hidden]) details').forEach(d=>d.open=true)")
                r=pg.evaluate("""()=>{const a=document.querySelector('main>article:not([hidden])'),W=innerWidth,o=[];if(document.documentElement.scrollWidth>W+1){for(const e of a.querySelectorAll('*')){const r=e.getBoundingClientRect();if(r.right>W+1&&!e.closest('.tw,.m,pre')){o.push(e.tagName+'.'+e.className+' '+Math.round(r.right));if(o.length>2)break}}o.unshift('OVERFLOW '+document.documentElement.scrollWidth)}
                const t=[...a.querySelectorAll('p,li,td,h2,h3,summary')].filter(e=>!e.querySelector('.m,code')&&/\\$|\\*\\*|\\\\[a-z]|:::|!fig|undefined|NaN/.test(e.textContent)).map(e=>e.textContent.slice(0,70));if(t.length)o.push('RAW '+t[0]);
                if([...a.querySelectorAll('svg path,svg polyline')].some(e=>getComputedStyle(e).fill=='rgb(0, 0, 0)'))o.push('BLACK FILL');const f=[...a.querySelectorAll('.m:not(.d)')].find(e=>e.clientWidth&&!e.closest('.tw')&&e.scrollWidth>e.clientWidth+5);if(f)o.push('WIDE '+f.textContent.slice(0,60));const k=a.querySelectorAll('.katex-error').length;if(k)o.push('KATEX '+k);if(a.querySelectorAll('.m:not([data-r])').length)o.push('unrendered');if(a.textContent.length<60)o.push('short');return o}""")
                if r: bad.append((w,c,i,r))
        bad+= [(w,'console',e) for e in set(err)]
        for f in('index.html','plan.html','machines/index.html','machines/last-minute.html'):
            pg.goto(U+f);pg.wait_for_timeout(400);s=pg.evaluate('document.documentElement.scrollWidth')
            if s>w+1: bad.append((w,f,'overflow',s))
    # behaviour
    pg=b.new_page(viewport={'width':390,'height':844});err=[];pg.on('pageerror',lambda e:err.append(str(e)))
    for c in('cv','discrete','energy','mobile'):
        pg.goto(U+c+'.html#quiz');pg.wait_for_timeout(300)
        for k in range(10):
            pg.click('.panel .opts button[data-ok]');pg.click('.panel .big')
        s=pg.inner_text('.score');assert s=='10 out of 10',s
        pg.goto(U+c+'.html#drill');pg.wait_for_timeout(200)
        for o in pg.eval_on_selector_all('.panel option','e=>e.map(x=>x.value).filter(Boolean)'):
            pg.select_option('.panel select',o)
            for k in range(12):
                pg.click('.new');pg.click('.show');a=pg.inner_text('.res b').split(':')[1].split()[0];pg.fill('.panel input',a);pg.click('.panel form .big')
                if 'Correct' not in pg.inner_text('.res'): bad.append((c,o,a,pg.inner_text('.dq')))
                if 'NaN' in pg.inner_text('.panel') or pg.locator('.panel .katex-error').count(): bad.append((c,o,'nan/katex'))
        pg.goto(U+c+'.html#match');pg.wait_for_timeout(150)
        for k in range(6): pg.click(f'[data-k="{k}"]');pg.click(f'[data-v="{k}"]')
        assert 'Done in 6' in pg.inner_text('.res')
        pg.goto(U+c+'.html#order');pg.goto(U+c+'.html#cards');pg.click('.flash')
    pg.goto(U+'energy.html');pg.click('[data-tab=sheets]');pg.click('#drawer a >> nth=1');pg.wait_for_timeout(200);assert pg.url.endswith('#sheet3'),pg.url
    pg.check('article:not([hidden]) input[data-done]');pg.wait_for_timeout(150);pg.goto(U+'index.html');pg.wait_for_timeout(150);assert '1 of 20' in pg.inner_text('.sheet.energy')
    # day plan with a fixed clock: tick, late list, today, exam day, after the last exam
    for day,late,now in(('2026-12-25',0,1),('2026-12-27',6,1),('2026-12-30',17,1),('2027-02-01',None,0)):
        q=b.new_page(viewport={'width':390,'height':844});q.on('pageerror',lambda e:err.append(str(e)));q.clock.set_fixed_time(day+'T09:00:00')
        q.goto(U+'plan.html');assert q.locator('.day.now').count()==now,day
        if late is not None: assert q.locator('.late li').count()==late,(day,q.locator('.late li').count())
        if day=='2026-12-27':
            q.click('.late li >> nth=0 >> input');assert q.locator('.late li').count()==5;q.reload();assert q.locator('.late li').count()==5 and '1 of ' in q.inner_text('.pbar span')
        q.goto(U+'index.html');x=q.inner_text('.today')+q.inner_text('.count')
        assert {'2026-12-25':'5 days','2026-12-27':'3 days','2026-12-30':'Good luck','2027-02-01':'All four exams'}[day] in x,(day,x)
        q.close()
    pg.goto(U+'discrete.html');assert pg.locator('.road>li').count()==9 and 'Roadmap' in pg.title(),pg.title()
    pg.goto(U+'discrete.html#lec6');pg.wait_for_timeout(200);assert pg.locator('article:not([hidden]) .vid').count()==2 and 'Kruskal' in pg.inner_text('article:not([hidden]) .ar')
    pg.goto(U+'index.html');assert 'Lecture 6' in pg.inner_text('[data-resume]')
    pg.click('.hero [data-search]');pg.fill('#sq','dijkstra');pg.wait_for_timeout(500);n=pg.locator('#sr a').count();assert n>2,n;pg.click('#sr a >> nth=0');pg.wait_for_timeout(400);assert 'discrete.html#' in pg.url
    # known answers in the labs
    pg.goto(U+'energy.html#lab');pg.wait_for_timeout(200);assert '55.13' in pg.inner_text('.labs'),pg.inner_text('.labs')
    pg.goto(U+'mobile.html#lab');pg.wait_for_timeout(200);x=pg.inner_text('.labs');assert '18.66 dB' in x and '15.3 Erlang' in x and '(1, −1, 3, 1)' in x,x
    pg.goto(U+'discrete.html#lab');pg.wait_for_timeout(200);x=pg.inner_text('.labs');assert 'Tautology' in x and 'Halts in s3' in x,x
    for k in range(6): pg.click('.s')
    assert 'Shortest A to F' in pg.inner_text('.gl')
    print([l for l in pg.inner_text('.to').split('\n')][-1])
    bad+=err
print(len(bad));[print(x) for x in bad[:40]]
