import sys,json
from playwright.sync_api import sync_playwright
import pathlib
U=sys.argv[1] if len(sys.argv)>1 and sys.argv[1]!='quick' else f'file://{pathlib.Path(__file__).resolve().parents[2]}/'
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
                if([...a.querySelectorAll('svg path,svg polyline')].some(e=>getComputedStyle(e).fill=='rgb(0, 0, 0)'))o.push('BLACK FILL');const f=[...a.querySelectorAll('.m:not(.d)')].find(e=>e.clientWidth&&!e.closest('.tw,.wide')&&e.scrollWidth>e.clientWidth+5);if(f)o.push('WIDE '+f.textContent.slice(0,60));const k=a.querySelectorAll('.katex-error').length;if(k)o.push('KATEX '+k);if(a.querySelectorAll('.m:not([data-r])').length)o.push('unrendered');if(a.textContent.length<60)o.push('short');return o}""")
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
            for k in range(4):
                pg.click('.new');pg.click('.show');a=pg.inner_text('.res b').split(':')[1].split()[0];pg.fill('.panel input',a);pg.click('.panel form .big')
                if 'Correct' not in pg.inner_text('.res'): bad.append((c,o,a,pg.inner_text('.dq')))
                if 'NaN' in pg.inner_text('.panel') or pg.locator('.panel .katex-error').count(): bad.append((c,o,'nan/katex'))
        pg.goto(U+c+'.html#match');pg.wait_for_timeout(150)
        for k in range(6): pg.click(f'[data-k="{k}"]');pg.click(f'[data-v="{k}"]')
        assert 'Done in 6' in pg.inner_text('.res')
        pg.goto(U+c+'.html#order');pg.goto(U+c+'.html#cards');pg.click('.flash')
    pg.goto(U+'energy.html');pg.click('[data-tab=sheets]');pg.click('#drawer a >> nth=1');pg.wait_for_timeout(200);assert pg.url.endswith('#sheet3'),pg.url
    pg.check('article:not([hidden]) input[data-done]');pg.wait_for_timeout(150);pg.goto(U+'index.html');pg.wait_for_function("document.querySelector('.subject.energy').innerText.includes('1 of 20 pages')",timeout=4000);assert pg.evaluate('total()')>40
    pg.goto(U+'plan.html');assert pg.locator('.map').count()==4 and pg.locator('.map .road>li').count()>30
    def fresh(day,w=390,f='index.html'):
        c=b.new_context(viewport={'width':w,'height':844});g=c.new_page();g.on('pageerror',lambda e:err.append(str(e)));g.clock.install(time=day);g.goto(U+f);return g
    A='article:not([hidden]) '
    # the two days before Mobile
    q=fresh('2027-01-02T09:00:00')
    assert 'How to solve any question' in q.inner_text('.nextup') and '0 of 10 done' in q.inner_text('.dayv'),q.inner_text('.dayv')[:200]
    assert all(all(x.startswith('mobile') for x in q.evaluate(f"days()['{d}']")) for d in('2027-01-02','2027-01-03'));assert q.evaluate("['lec1','lec1b','lec2','lec3','lec4','lec5','q1','q2','q3','q4','q5','q6','sheet5','mock','rules'].every(p=>['2027-01-02','2027-01-03'].some(d=>days()[d].some(i=>SES[i][3].includes(p))))")
    assert '9:00 am' in q.inner_text('.now') and 'in 2 days' in q.inner_text('.hd .next')
    q.click('.now');assert '1 d 23 h' in q.inner_text('.ckv'),q.inner_text('.ckv');q.click('.ckv .link')
    # study clock: start, break, pause, reload, finish
    q.click('.nextup .big');q.clock.run_for(12*60000);assert '12:0' in q.inner_text('.clock');q.click('[aria-label=Pause]');q.clock.run_for(3600000);q.reload();assert 'Paused' in q.inner_text('.clock')
    q.click('.clock .go');q.click('text=Done with it');assert '1 of 10 done' in q.inner_text('.dayv')
    assert q.evaluate('late().length')==0;q.close();q=fresh('2027-01-03T09:00:00');n=q.evaluate('late().length');assert n==10,n;q.click('text=Fix my plan');assert q.evaluate('late().length')==0;q.close()
    # at night the day is planned from the morning
    q=fresh('2027-01-02T00:50:00');assert '10:00 am' in q.inner_text('[data-id="mobile-method"]') or '10:00 to' in q.inner_text('[data-id="mobile-method"]'),q.inner_text('.dayv')[:300];assert q.evaluate("hhmm(times(days()['2027-01-03'],'2027-01-03')['mobile-lec4'][0])")=='09:00';q.close()
    # moving a session and typing a time
    for w in(390,1280):
        q=fresh('2027-01-02T09:00:00',w,'plan.html');i='mobile-q3'
        q.evaluate("i=>document.querySelector(`[data-id='${i}'] .grip`).scrollIntoView({block:'center',behavior:'instant'})",i);x=q.locator(f'[data-id="{i}"] .grip').bounding_box();q.mouse.move(x['x']+10,x['y']+10);q.mouse.down();q.mouse.move(x['x']+30,x['y']-30)
        t=q.locator('[data-date="2027-01-03"]').bounding_box();q.mouse.move(t['x']+20,t['y']+20,steps=6);q.wait_for_timeout(30);t=q.locator('[data-date="2027-01-03"]').bounding_box();q.mouse.move(t['x']+20,t['y']+20);q.mouse.up();q.clock.run_for(50)
        assert q.evaluate("dateOf('mobile-q3')")=='2027-01-03',w;q.click('.toast button');assert q.evaluate("dateOf('mobile-q3')")=='2027-01-02'
        q.click('[data-id="mobile-q1"] .ed >> nth=1');q.fill('#et','15:00');q.fill('#em','45');q.click('.mod.edit .big');assert '3:00 to 3:45 pm' in q.inner_text('[data-id="mobile-q1"]');q.close()
    # a device that moved days in the old plan starts clean, and keeps what was finished
    q=fresh('2027-01-02T09:00:00');q.evaluate("localStorage.setItem('rev:planv','\"old\"');localStorage.setItem('rev:fin','[\"mobile-lec1\"]');localStorage.setItem('rev:when','{\"mobile-q1\":\"15:00\"}')");q.reload();assert q.evaluate("Object.keys(store.get('when',{})).length")==0 and q.evaluate("fin().has('mobile-lec1')");q.close()
    # lesson: ticks, progress bar, questions from the ticked parts, hard list, full screen, Arabic
    for w in(390,1280):
        q=fresh('2027-01-02T09:00:00',w,'mobile.html#lec1b');q.wait_for_timeout(300);n=q.locator(A+'[data-part]').count();assert n>=7,n
        assert q.locator(A+'details.part[open]').count()==1;q.click(A+'details.part >> nth=3 >> summary >> nth=0')
        q.check(A+'[data-part="lec1b.4"]');assert q.evaluate("[...document.querySelectorAll('article:not([hidden]) details.part')].map(d=>d.open).join()")=='true,false,false,false',w
        assert f'1 of {n} done' in q.inner_text(A+'.lbar');q.reload();q.wait_for_timeout(200);assert q.is_checked(A+'[data-part="lec1b.4"]')
        q.click(A+'[data-all]');assert q.locator(A+'details.part[open]').count()==4;q.reload();q.wait_for_timeout(200);assert q.locator(A+'details.part[open]').count()==4;q.click(A+'[data-all]');assert q.locator(A+'details.part[open]').count()==0;q.goto(U+'mobile.html#lec1b.2');q.reload();q.wait_for_timeout(200);assert q.evaluate("document.getElementById('lec1b.2').closest('details').open");q.goto(U+'mobile.html#lec1b.1');q.wait_for_timeout(150)
        q.click(A+'.lbar .big');assert q.locator('.plst input:checked').count()==1;q.click('.askq .big');tot=int(q.inner_text('.askq .gt').split(' of ')[1].split(',')[0]);assert tot>=6,tot
        for k in range(tot):
            if q.locator('.askq .opts').count(): q.click('.askq .opts button[data-ok]')
            else: q.click('.askq .tell')
            q.click('.askq .row .big >> nth=-1')
        t=q.inner_text('.askq');assert 'right' in t and 'Read these parts again' in t,t;q.click('.askq .link')
        q.click(A+'.fl[aria-pressed] >> nth=0');q.click(A+'.lbar [data-fs]');q.wait_for_timeout(300);assert q.locator('.fbar').is_visible() and not q.locator('.hd').is_visible() and q.evaluate('document.documentElement.scrollWidth')<=w+1;q.click('.fbar .big >> nth=-1');q.wait_for_timeout(200);assert q.locator('.hd').is_visible()
        assert q.locator(A+'.tr[lang]:visible').count()==0,'Arabic is hidden until asked';q.click(A+'details.part >> nth=0 >> .arb');k=q.locator(A+'.tr[lang]:visible').count();assert k>2
        q.click(A+'.arp');assert q.locator(A+'.tr[lang]:visible').count()>k;q.click(A+'.arp');assert q.locator(A+'.tr[lang]:visible').count()==0;q.keyboard.press('a');assert q.locator(A+'.tr[lang]:visible').count()>k;q.keyboard.press('a')
        # every Mobile chapter: every sentence has its Arabic, every symbol has both names, and the title of the part stays on screen
        miss=q.evaluate("[...document.querySelectorAll('#v-lec1b .part :is(p,li,td,.opts button),:is(#v-lec1,#v-lec2,#v-lec3,#v-lec4,#v-lec5) .part :is(p,li)')].filter(e=>!e.closest('.tr,.prl,[data-do],[data-app],.stp,.sym,.hint,.src,.bt')&&!e.querySelector('.tr[lang]')).map(e=>{const c=e.cloneNode(true);for(const m of c.querySelectorAll('.m'))m.remove();return c.textContent.trim()}).filter(t=>/[a-z]{3}/.test(t))");assert not miss,miss[:5]
        assert q.evaluate("[...document.querySelectorAll('.sym tbody tr')].every(r=>/[a-z]{2}/i.test(r.cells[1].textContent)&&/[\u0600-\u06ff]{2}/.test(r.cells[1].textContent))") and q.locator('.sym tbody tr').count()>290
        q.evaluate("[...document.querySelectorAll('#v-lec1b h3')].find(x=>x.textContent=='Check the candidates').scrollIntoView({block:'start',behavior:'instant'})");q.wait_for_timeout(250);top=0 if w<961 else 60
        bar=lambda:q.evaluate("(()=>{const s=document.querySelector('#v-lec1b .part[open]>summary');return [Math.round(s.getBoundingClientRect().top),s.querySelector('.at').textContent]})()");t,at=bar();assert t==top and at.endswith('From dB to the cluster size N › Check the candidates'),(t,at)
        y=q.evaluate('scrollY');r=q.locator('#v-lec1b .part >> nth=0 >> summary >> nth=0 >> .arb').bounding_box();q.mouse.click(r['x']+9,r['y']+9);q.wait_for_timeout(200);assert bar()[0]==top and q.evaluate('scrollY')>y and 'Check the candidates' in bar()[1],bar();q.mouse.click(r['x']+9,r['y']+9)
        # Sheets 1 and 2: the numbers are named before the steps, every step has a rule, a substitution and a reason, and still opens one at a time
        q.goto(U+'mobile.html#sheet1');q.wait_for_selector('#v-sheet1:visible');assert q.evaluate("['sheet1',10,'sheet2',8].every((id,i,a)=>{if(i%2)return true;const w=[...document.querySelectorAll('#v-'+id+' .work.q')];return w.length===a[i+1]&&w.every(x=>x.querySelector('.sol .giv table')&&[...x.querySelectorAll('.sol>div>ol>li')].every(l=>l.querySelector('em')&&/Rule:[^]*Substitute:/.test(l.textContent)))})")
        q.click('#v-sheet1 .work.q:has-text("1.1.") .sol>summary');assert q.locator('#v-sheet1 .work.q:has-text("1.1.") .sol ol>li:visible').count()==1 and q.locator('#v-sheet1 .work.q:has-text("1.1.") .giv:visible').count()==1
        # the Chapter 1 summary: no Arabic, a reason under every step, and the PDF it offers is there
        q.goto(U+'mobile.html#sum1');q.wait_for_selector('#v-sum1:visible');assert q.evaluate("(()=>{const v=document.querySelector('#v-sum1'),s=[...v.querySelectorAll('.type ol>li')];return !/[\u0600-\u06ff]/.test(v.innerText)&&v.querySelectorAll('.type').length===18&&s.length>90&&s.every(x=>x.querySelector('em'))})()")
        assert (pathlib.Path(__file__).resolve().parents[2]/q.get_attribute('#v-sum1 a[download]','href')).exists()
        q.goto(U+'mobile.html#sheet1');q.wait_for_timeout(150);q.evaluate("document.querySelectorAll('#v-sheet1 .work')[3].scrollIntoView({block:'start',behavior:'instant'});scrollBy(0,140)");q.wait_for_timeout(200);assert q.evaluate("[...document.querySelectorAll('#v-sheet1 .work>h3')].some(x=>Math.round(x.getBoundingClientRect().top)==%d)"%top);q.goto(U+'mobile.html#lec1b.1');q.wait_for_timeout(150)
        q.click('.pkb');assert q.locator('.pock .box').count()>=6 and q.locator('.pock .katex').count()>10;q.select_option('.conv select','5');q.fill('.conv input','90');assert '25 m/s' in q.inner_text('.conv');q.click('.pock .tb')
        q.goto(U+'me.html');assert 'Three kinds of interference' in q.inner_text('.hard');q.close()
    # every tick marks the page as done; a solution opens one step at a time
    q=fresh('2027-01-02T09:00:00',f='mobile.html#sheet4');q.wait_for_timeout(200)
    for c in q.query_selector_all(A+'[data-part]'): c.check()
    assert q.is_checked(A+'input[data-done]');q.goto(U+'mobile.html#sheet5');q.wait_for_timeout(200);q.click(A+'.work.q:has-text("4.3.") .sol>summary');assert q.locator(A+'.work.q:has-text("4.3.") .sol ol>li:visible').count()==1;q.click(A+'.work.q:has-text("4.3.") .stp .big');assert q.locator(A+'.work.q:has-text("4.3.") .sol ol>li:visible').count()==2
    q.click(A+'[data-sols]');assert q.locator(A+'.stp:visible').count()==0;q.close()
    # solve with me: every type, typed answers, then the readiness goes up
    q=fresh('2027-01-02T09:00:00',f='mobile.html#solver');q.wait_for_timeout(200)
    typ="""()=>{const T=document.querySelector('.panel select').value;return T}"""
    for i in q.evaluate('TYPES.map(x=>x.id)'):
        q.evaluate("i=>{const g=TY[i].g;TY[i].g=()=>window.CUR=g()}",i);q.select_option('.panel select',i)
        for s in q.evaluate("CUR.s.map(s=>{const o=s[6]||{};return o.o?['o',s[4]]:['t',o.l?s[4].join(', '):o.s?s[4]:String(+s[4].toPrecision(6))]})"):
            if s[0]=='o': q.click(f'.si label >> nth={s[1]}')
            else: q.fill('.sv',s[1])
            q.click('.sf .big')
        assert 'Every step was yours' in q.inner_text('.slv .res'),(i,q.inner_text('.slv'))
    assert q.evaluate("Math.round(100*store.get('ready')[1])")==60
    q.click('.panel .ghost');q.fill('.sv','999999') if q.locator('.sv').count() else None;q.close()
    # mock finals: right, kept after a reload, one wrong value carried on, empty (verify_exam.py checks the numbers and the marking)
    q=fresh('2027-01-02T09:00:00',f='mobile.html#exams');q.wait_for_timeout(200);assert q.locator('.ex10 .ch').count()==10
    def write(P):
        a=q.evaluate("n=>{const o={};(n>10?EXAM.gen(n):EXAM.ten(n)).forEach((Q,i)=>Q.s.forEach((s,k)=>o[i+'.'+k]=s.o.l?s.v.join(', '):String(s.v)));return o}",P)
        for k,v in a.items():
            e=q.locator(f'[data-k="{k}"]');e.select_option(v) if e.evaluate('e=>e.tagName')=='SELECT' else e.fill(v)
        return a
    for n in range(1,11):
        q.click(f'[data-n="{n}"]');assert 'left' in q.inner_text('.mc') and q.locator('.mq6').count()==4;a=write(n)
        if n==1:
            q.reload();q.wait_for_timeout(200);q.click('[data-n="1"]');k=list(a)[1];assert q.input_value(f'[data-k="{k}"]')==a[k],'answers are kept'
        q.click('.hi');assert '40 out of 40' in q.inner_text('.score') and q.locator('.kp.ok').count()==len(a),(n,q.inner_text('.score'));assert not q.locator('.katex-error').count();q.click('.mn')
    assert 'Solved: 10 of 10. Average of the best marks: 40 of 40' in q.inner_text('.mkx') and q.evaluate("store.get('exbest')[7]")==40
    q.click('[data-n="3"]');assert 'of 40' in q.inner_text('.score');q.click('.ag');write(3);q.fill('[data-k="0.5"]','27');q.fill('[data-k="0.7"]','14');q.click('.hi')
    assert 'Why yours is wrong' in q.inner_text('.kp.miss') and 'You get half of the marks' in q.inner_text('.kp.half') and 'Right answer: 25' in q.inner_text('.kp.miss'),q.inner_text('.mkd')
    q.click('.ag');q.click('.hi');assert 'boxes are empty' in q.inner_text('.mkx .res');q.click('.hi');assert q.inner_text('.score')=='0 out of 40' and q.evaluate("store.get('exbest')[3]")==40
    q.goto(U+'mobile.html#mock');q.wait_for_timeout(200);q.click('.nw');x=q.inner_text('.mq6');m=q.evaluate("store.get('mock').seed");write(m);q.reload();q.wait_for_timeout(200);q.click('.ol');assert q.inner_text('.mq6')==x,'the same paper after a reload';q.click('.hi');assert '40 out of 40' in q.inner_text('.score')
    q.click('.nx');assert q.evaluate("store.get('mock').seed")!=m and q.locator('.mq6').count()==4;q.close()
    # games
    q=fresh('2027-01-02T09:00:00',f='mobile.html#mistake');q.wait_for_timeout(200)
    for k in range(6): q.click('.mist .ch >> nth=0');q.click('.panel .big')
    assert 'out of 6' in q.inner_text('.score');q.goto(U+'mobile.html#which');q.wait_for_timeout(150)
    for k in range(8): q.click('.panel .opts button >> nth=0');q.click('.panel .res .big')
    assert 'out of 8' in q.inner_text('.score');q.goto(U+'mobile.html#units');q.click('.panel .big');q.clock.run_for(300)
    for k in range(6): q.click('.panel .opts button:enabled >> nth=0');q.clock.run_for(1300)
    q.clock.run_for(70000);assert 'Best' in q.inner_text('.panel')
    q.goto(U+'mobile.html#explain');q.wait_for_timeout(200)
    for k in range(q.locator('.pickr .chip').count()):
        q.click(f'.pickr .chip >> nth={k}');q.wait_for_timeout(60);t=q.inner_text('.hold');assert len(t)>60 and 'NaN' not in t and 'undefined' not in t,t
        for r in q.query_selector_all('.hold input[type=range]'):
            for v in('min','max'): r.evaluate("(e,v)=>{e.value=e[v];e.dispatchEvent(new Event('input',{bubbles:true}))}",v)
        t=q.inner_html('.hold');assert 'NaN' not in t and 'undefined' not in t and 'Infinity' not in t,k
    # the networks can be filled, and the numbers of the course come out of the pictures
    for a in('gsm','umts','lte'):
        q.click('.pickr [data-k=build]');q.click(f'.hold .seg input[value={a}]',force=True)
        for _ in range(40):
            if q.locator('.tray .ch:enabled').count()==0: break
            for c in range(q.locator('.tray .ch:enabled').count()):
                n=q.locator('.tray .ch:enabled').count();q.click(f'.tray .ch:enabled >> nth={c}')
                if q.locator('.tray .ch:enabled').count()<n: break
        assert 'Finished' in q.inner_text('.hold .say') or 'Perfect' in q.inner_text('.hold .say'),a
    q.click('.pickr [data-k=cells]');assert '18.7 dB' in q.inner_text('.hold .say') and q.locator('.hold .hot').count()==7,q.inner_text('.hold .say')
    q.click('.pickr [data-k=grid]');assert '33.6 Mb/s' in q.inner_text('.hold')
    q.click('.pickr [data-k=ofdm]');assert 'x(1) = 0.5 + 0.5j' in q.inner_text('.hold .say'),q.inner_text('.hold .say');q.close()
    # play
    q=fresh('2027-01-02T09:00:00');q.goto(U+'play.html');q.click('.modes button >> nth=0')
    for k in range(10):
        q.click('.panel .opts button[data-ok]' if k else '.panel .opts button:not([data-ok])');q.click('.panel .big')
    assert '9 right out of 10' in q.inner_text('.score') and '+20' in q.inner_text('main');q.goto(U+'me.html');assert 'Open your dashboard' in q.inner_text('.me');q.close()
    pg.goto(U+'discrete.html#lec6');pg.wait_for_timeout(200);assert pg.locator('article:not([hidden]) .vid').count()==2 and 'Kruskal' in pg.text_content('article:not([hidden]) .ar')
    pg.click('.hd [data-search]');pg.fill('#sq','handoff time');pg.wait_for_timeout(500);assert pg.locator('#sr a').count()>2;pg.keyboard.press('Escape')
    pg.goto(U+'energy.html#lab');pg.wait_for_timeout(200);assert '55.13' in pg.inner_text('.labs')
    pg.goto(U+'mobile.html#lab');pg.wait_for_timeout(200);x=pg.inner_text('.labs');assert '18.66 dB' in x and '15.3 Erlang' in x and '(1, −1, 3, 1)' in x,x
    pg.goto(U+'discrete.html#lab');pg.wait_for_timeout(200);x=pg.inner_text('.labs');assert 'Tautology' in x and 'Halts in s3' in x,x
    bad+=err
print(len(bad));[print(x) for x in bad[:40]]
