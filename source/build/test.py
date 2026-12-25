import sys,json
from playwright.sync_api import sync_playwright
U='file:///home/claude/rev/site/' if len(sys.argv)<2 else sys.argv[1]
bad=[]
with sync_playwright() as p:
    b=p.chromium.launch()
    for w,h,sch in(() if 'quick' in sys.argv else ((390,844,'light'),(1280,860,'dark'))):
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
        for f in('index.html','plan.html','play.html','me.html','machines/index.html','machines/last-minute.html'):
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
    pg.check('article:not([hidden]) input[data-done]');pg.wait_for_timeout(150);pg.goto(U+'index.html');pg.wait_for_timeout(150);assert '1 of 20 pages' in pg.inner_text('.subject.energy');assert pg.evaluate('total()')>40
    pg.goto(U+'plan.html');assert pg.locator('.map').count()==4 and pg.locator('.map .road>li').count()>30
    def fresh(day,w=390,touch=False,f='index.html'):
        c=b.new_context(viewport={'width':w,'height':844},has_touch=touch);g=c.new_page();g.on('pageerror',lambda e:err.append(str(e)));g.clock.install(time=day);g.goto(U+f);return g
    q=fresh('2026-12-25T09:00:00')
    assert 'Graph basics' in q.inner_text('.nextup') and 'finish at about 5:00 pm' in q.inner_text('.dayv'),q.inner_text('.dayv')[:300]
    # clock: start, focus 50, break, pause, reload, finish later, then done
    q.click('.nextup .big');assert '9:00 to 11:20 am' in q.inner_text('.ses.run'),q.inner_text('.ses.run');q.clock.run_for(49*60000);assert 'Break in' in q.inner_text('.clock');q.clock.run_for(3*60000);assert 'Break, back in' in q.inner_text('.clock') and '50:00' in q.inner_text('.clock')
    q.clock.run_for(9*60000);assert '51:0' in q.inner_text('.clock'),q.inner_text('.clock');q.click('[aria-label=Pause]');q.clock.run_for(3600000);q.reload();assert '51:0' in q.inner_text('.clock') and 'Paused' in q.inner_text('.clock')
    q.click('.clock .ct');assert 'Graph basics' in q.inner_text('.mod.focus');q.click('.mod.focus .seg label >> nth=0');assert q.evaluate('focusSet().f')==25;q.click('.mod.focus .link')
    q.click('.clock .go');q.click('text=Save time, finish later');assert '1 h 9 min left' in q.inner_text('.dayv') or '11:' in q.inner_text('.dayv');assert q.evaluate("need('discrete-lec4')")==69
    q.click('#cdiscrete-lec4');assert '1 of 4 done' in q.inner_text('.dayv') and 'Paths' in q.inner_text('.nextup')
    # forgotten clock asks for the real time
    q.click('.nextup .big');q.clock.run_for(9*3600000);q.click('.clock .go');assert 'really studied' in q.inner_text('.mod.fin') and q.input_value('#fm')=='90';q.click('text=Done with it');q.close()
    # drag: to another day, inside the day, and not past the exam
    for w in(390,1280):
        q=fresh('2026-12-25T09:00:00',w,f='plan.html')
        def drag(id,sel,dy=0):
            q.evaluate("i=>document.querySelector(`[data-id='${i}'] .grip`).scrollIntoView({block:'center',behavior:'instant'})",id);x=q.locator(f'[data-id="{id}"] .grip').bounding_box();q.mouse.move(x['x']+10,x['y']+10);q.mouse.down();q.mouse.move(x['x']+30,x['y']+40);y=q.locator(sel).bounding_box();q.mouse.move(y['x']+y['width']/2,y['y']+y['height']/2+dy,steps=6);q.wait_for_timeout(30);y=q.locator(sel).bounding_box();q.mouse.move(y['x']+y['width']/2,y['y']+y['height']/2+dy);q.mouse.up();q.clock.run_for(50)
        drag('mobile-lec1','[data-date="2026-12-27"]');assert q.evaluate("dateOf('mobile-lec1')")=='2026-12-27',w
        q.click('.toast button');assert q.evaluate("dateOf('mobile-lec1')")=='2026-12-25'
        drag('discrete-lec5','[data-id="discrete-lec4"]',-20);assert q.evaluate("days()['2026-12-25'][0]")=='discrete-lec5',(w,q.evaluate("days()['2026-12-25']"))
        drag('discrete-lec6','[data-date="2026-12-30"]') ;assert q.evaluate("dateOf('discrete-lec6')")=='2026-12-25'
        assert q.locator('.mod[open]').count()==0,'a drag must not open the list'
        q.click('[data-id="discrete-lec6"] .grip');q.select_option('#ed','2026-12-27');q.click('.mod.edit .big');assert q.evaluate("dateOf('discrete-lec6')")=='2026-12-27'
        q.focus('[data-id="discrete-lec5"] .grip');q.keyboard.press('ArrowDown');assert q.evaluate("days()['2026-12-25'][0]")=='discrete-lec4';q.reload();assert q.evaluate("days()['2026-12-25'][0]")=='discrete-lec4';q.close()
    for k in('road','maps'):
        q=fresh('2026-12-25T09:00:00',f='plan.html#'+k);y=q.evaluate("k=>document.getElementById(k).getBoundingClientRect().top",k);assert -5<y<200,(k,y);q.close()
    # times you type yourself: one session, its length, the whole day, another day, the past, undo
    q=fresh('2026-12-25T09:00:00',f='plan.html');row=lambda i:q.inner_text(f'[data-id="{i}"]')
    q.click('[data-id="discrete-lec5"] .ed');assert q.input_value('#et')=='11:30' and q.input_value('#em')=='90';q.fill('#et','15:00');q.fill('#em','45');q.click('.mod.edit .big')
    assert '3:00 to 3:45 pm' in row('discrete-lec5') and '3:55 to 6:15 pm' in row('discrete-lec6') and '9:00 to 11:20 am' in row('discrete-lec4'),q.inner_text('.dayv')
    q.reload();assert '3:00 to 3:45 pm' in row('discrete-lec5');q.click('[data-id="discrete-lec5"] .ed');q.click('.mod.edit .big');assert '3:00 to 3:45 pm' in row('discrete-lec5')
    q.click('[data-id="discrete-lec5"] .ed');q.fill('#et','');q.click('.mod.edit .big');assert '11:30 am to 12:15 pm' in row('discrete-lec5');q.click('.toast button');assert '3:00' in row('discrete-lec5')
    q.click('[data-id="discrete-lec6"] .ed');q.fill('#et','10:00');q.click('.mod.edit .big');assert 'same time' in q.inner_text('.dayv')
    q.click('[data-id="mobile-lec1"] .ed');q.fill('#et','07:00');q.click('.mod.edit .big');assert 'has passed' in q.inner_text('.toast')
    q.click('[data-date="2026-12-26"]');assert '5:00 to 7:' in row('discrete-lec7'),row('discrete-lec7');q.fill('.from input','12:00');q.keyboard.press('Tab');assert '12:00 to 2:' in row('discrete-lec7'),row('discrete-lec7')
    assert q.locator('.rd').count()==25 and '12:00 to 2:' in q.inner_text('.roadall') and q.locator('.rd .exam').count()==4;q.click('.rd >> nth=1 >> button >> nth=1');q.select_option('#ed','2026-12-28');q.click('.mod.edit .big');assert q.evaluate("dateOf('mobile-sheet1')")=='2026-12-28';q.close()
    # missed days
    for day,late in(('2026-12-27',6),('2026-12-30',4),('2027-01-10',9+9),('2027-02-01',0)):
        q=fresh(day+'T09:00:00');n=q.evaluate('late().length')
        if day<'2026-12-30': assert n==late,(day,n)
        if n:
            q.click('text=Fix my plan');assert q.evaluate('late().length')==0;assert q.evaluate("Object.entries(days()).every(([d,l])=>l.every(i=>d<PLAN.exams[SES[i][0]]))"),day
            assert q.evaluate("Object.values(days()).flat().length===Object.keys(SES).length&&new Set(Object.values(days()).flat()).size===Object.keys(SES).length")
        elif day=='2027-02-01': assert 'All four exams are finished' in q.inner_text('.nextup')
        q.close()
    # play
    q=fresh('2026-12-25T09:00:00')
    q.goto(U+'play.html');q.click('.modes button >> nth=0')
    for k in range(10):
        q.click('.panel .opts button[data-ok]' if k else '.panel .opts button:not([data-ok])')
        q.click('.panel .big')
    assert '9 right out of 10' in q.inner_text('.score') and '+20' in q.inner_text('main');q.click('text=All games');assert '1 waiting' in q.inner_text('.modes') and q.locator('.modes button >> nth=0').is_disabled()
    for r in range(2):
        q.click('.modes button >> nth=3');q.click('.panel .opts button[data-ok]');q.click('.panel .big');q.click('text=All games')
    assert 'Empty' in q.inner_text('.modes')
    q.click('.modes button >> nth=2')
    for k in range(3): q.click('.panel .opts button:not([data-ok]) >> nth=0');q.click('.panel .big')
    assert '0 right out of 3' in q.inner_text('.score');q.click('text=All games');q.click('.modes button >> nth=1')
    for k in range(5): q.click('.panel .opts button[data-ok]');q.clock.run_for(400)
    assert '5 right' in q.inner_text('.gt');q.clock.run_for(91000);assert '5 right out of 5' in q.inner_text('.score')
    q.goto(U+'me.html');assert 'Open your dashboard' in q.inner_text('.me') and q.locator('.bdg .y').count()==0,q.inner_text('.bdg')
    # lesson: clock from the page, must filter
    q.goto(U+'mobile.html#lec1');q.click('[data-start=lec1]');assert q.evaluate("store.get('run').id")=='mobile-lec1'
    q.goto(U+'mobile.html#lec3');q.click('article:not([hidden]) [data-must]');assert q.locator('article:not([hidden]) .p3:visible').count()==0 and q.locator('article:not([hidden]) .p1:visible').count()>2;q.click('article:not([hidden]) .focusbox .pg:last-of-type a');q.wait_for_timeout(100);assert q.locator('article:not([hidden]) .p3:visible').count()==1
    q.click('[data-subs]');q.click('#subs a.cv');assert 'cv.html' in q.url;q.close()
    pg.goto(U+'discrete.html');assert pg.locator('.road>li').count()==9 and 'Roadmap' in pg.title(),pg.title()
    pg.goto(U+'discrete.html#lec6');pg.wait_for_timeout(200);assert pg.locator('article:not([hidden]) .vid').count()==2 and 'Kruskal' in pg.inner_text('article:not([hidden]) .ar')
    pg.goto(U+'index.html');assert 'Lecture 6' in pg.inner_text('[data-resume]'),pg.inner_text('.subs')
    pg.click('.hd [data-search]');pg.fill('#sq','dijkstra');pg.wait_for_timeout(500);n=pg.locator('#sr a').count();assert n>2,n;pg.click('#sr a >> nth=0');pg.wait_for_timeout(400);assert 'discrete.html#' in pg.url
    # known answers in the labs
    pg.goto(U+'energy.html#lab');pg.wait_for_timeout(200);assert '55.13' in pg.inner_text('.labs'),pg.inner_text('.labs')
    pg.goto(U+'mobile.html#lab');pg.wait_for_timeout(200);x=pg.inner_text('.labs');assert '18.66 dB' in x and '15.3 Erlang' in x and '(1, −1, 3, 1)' in x,x
    pg.goto(U+'discrete.html#lab');pg.wait_for_timeout(200);x=pg.inner_text('.labs');assert 'Tautology' in x and 'Halts in s3' in x,x
    for k in range(6): pg.click('.s')
    assert 'Shortest A to F' in pg.inner_text('.gl')
    print([l for l in pg.inner_text('.to').split('\n')][-1])
    bad+=err
print(len(bad));[print(x) for x in bad[:40]]
