"""The site and the dashboard's real routes together: two devices, marks, study time, newest wins."""
import json,re
from playwright.sync_api import sync_playwright
S={'state':None,'focus':[],'down':False};KEY='k'*43
MARKS=[dict(c=c,earned=e,done=d,before=b,final=f,finalGot=0,least=l,**{'pass':60},letters=[[93,'A'],[80,'B'],[60,'Pass']]) for c,e,d,b,f,l in(('discrete',15,20,40,40,12),('cv',14,20,40,40,12),('energy',40,60,0,40,12),('mobile',8,10,30,60,18))]
H={'access-control-allow-origin':'*','access-control-allow-headers':'authorization, content-type','access-control-allow-methods':'GET, PUT, POST'}
def api(r):
    q=r.request
    if S['down']: return r.abort()
    if q.method=='OPTIONS': return r.fulfill(status=204,headers=H)
    if q.headers.get('authorization')!='Bearer '+KEY: return r.fulfill(status=401,headers=H,json={'error':'unknown_key'})
    if q.url.endswith('/data'): return r.fulfill(headers=H,json={'marks':MARKS,'state':S['state']})
    if q.url.endswith('/state') and q.method=='GET': return r.fulfill(headers=H,json={'state':S['state']})
    if q.url.endswith('/state'): S['state']=json.loads(q.post_data)
    else: S['focus'].append(json.loads(q.post_data))
    r.fulfill(headers=H,json={'ok':True})
with sync_playwright() as p:
    b=p.chromium.launch();U='http://localhost:8123/';er=[]
    def device():
        c=b.new_context(viewport={'width':390,'height':844},has_touch=True);c.route('https://dash.example/**',api);g=c.new_page();g.on('pageerror',lambda e:er.append(str(e)));g.clock.install(time='2027-01-02T10:00:00');return g
    a,z=device(),device()
    for g in(a,z):
        g.goto(U+f'me.html#link=https%3A%2F%2Fdash.example~{KEY}');assert 'dash.example' in g.inner_text('.linkc');g.click('.linkc .big');g.wait_for_selector('.mk');assert KEY not in g.url
    t=a.inner_text('.me');assert '20 of 40' in t and '15 of 40' in t and '16 of 40' in t and '29.5 of 60' in t,t[:900]
    a.goto(U);a.click('.nextup .big');a.clock.run_for(26*60000);a.click('.clock .go');assert a.input_value('#fm')=='26';a.click('.mod .big');a.wait_for_timeout(50);a.clock.run_for(3000);a.wait_for_timeout(300)
    assert len(S['focus'])==1 and S['focus'][0]['minutes']==26 and S['focus'][0]['c']=='mobile',S['focus']
    z.goto(U);z.wait_for_timeout(300);assert '1 of 10 done' in z.inner_text('.dayv') and '26 min' in z.inner_text('.stats'),z.inner_text('.planner')[:500]
    # the other device moves a session while the dashboard is away, both keep their points
    S['down']=True;z.evaluate("move('mobile-q1','2027-01-03')");z.evaluate("points(7,'cv','')");a.evaluate("points(3,'cv','')");z.clock.run_for(6000);z.wait_for_timeout(200)
    S['down']=False;z.reload();z.wait_for_timeout(400);a.reload();a.wait_for_timeout(400)
    assert a.evaluate("days()['2027-01-03'].includes('mobile-q1')");z.reload();z.wait_for_timeout(400)
    x,y=a.evaluate('total()'),z.evaluate('total()');assert x==y==5+10+10,(x,y)
    assert 'marks' not in S['state']['k'] and 'link' not in S['state']['k'] and len(S['focus'])==1
    # five devices open at the same time, all changing things, none reloaded. Then everyone must have everything
    D=[device() for _ in range(5)]
    for g in D: g.goto(U+f'me.html#link=https%3A%2F%2Fdash.example~{KEY}');g.click('.linkc .big');g.wait_for_selector('.mk');g.goto(U+'plan.html');g.clock.run_for(60000);g.wait_for_timeout(150) # a minute later than the edits above: the newest edit of a day wins
    ids=['cv-lec5','cv-lec6','cv-lec7','mobile-lec3','mobile-lec4'];before=D[0].evaluate('total()')
    for g,i in zip(D,ids): g.evaluate("i=>{tick(i,true);own('mins','energy-lec1',null);own('when',i,'13:0'+i.length%10)}",i)
    D[0].evaluate("move('mobile-q4','2027-01-03')");D[1].evaluate("move('energy-lec7','2027-01-07')");D[2].evaluate("own('mins','cv-lec2',95)")
    D[3].evaluate("store.set('cv:done',['lec1'])");D[4].evaluate("store.set('cv:done',['lec2'])")
    for _ in range(3):
        for g in D: g.clock.run_for(21000);g.wait_for_timeout(120)
    see="[fin().size,ids.every(i=>fin().has(i)),dateOf('mobile-q4'),dateOf('energy-lec7'),len('cv-lec2'),store.get('cv:done',[]).sort().join(),total(),Object.keys(store.get('when',{})).length]"
    R=[g.evaluate('ids=>'+see,ids) for g in D];assert all(r==R[0] for r in R),R;assert R[0][1:6]==[True,'2027-01-03','2027-01-07',95,'lec1,lec2'] and R[0][6]==before+50,R[0]
    # taking a tick away also reaches the others, and a wiped device gets everything back
    D[2].evaluate("tick('cv-lec5',false)")
    for g in(D[2],D[0]): g.clock.run_for(21000);g.wait_for_timeout(150)
    assert not D[0].evaluate("fin().has('cv-lec5')") and 'Saved on every device' in D[0].inner_text('.planner')
    n=device();n.goto(U);assert 'this device only' in n.inner_text('.planner');n.goto(U+f'me.html#link=https%3A%2F%2Fdash.example~{KEY}');n.click('.linkc .big');n.wait_for_selector('.mk');assert n.evaluate('total()')==D[0].evaluate('total()') and n.evaluate("dateOf('energy-lec7')")=='2027-01-07'
    # progress from before this version is not lost when a device is linked
    o=device();o.goto(U);o.evaluate("()=>{localStorage.setItem('rev:fin','[\"energy-lec1\"]');localStorage.setItem('rev:times','{\"fin\":5}')}");o.goto(U+f'me.html#link=https%3A%2F%2Fdash.example~{KEY}');o.click('.linkc .big');o.wait_for_selector('.mk');o.wait_for_timeout(200);assert 'energy-lec1' in S['state']['k']['fin'] and 'cv-lec6' in S['state']['k']['fin']
    a.goto(U+'me.html');a.evaluate("store.raw('link',{u:'https://dash.example',k:'w'.repeat(43)})");a.reload();a.wait_for_timeout(300);assert 'Link it again' in a.inner_text('.me')
    print('sync ok',er)
