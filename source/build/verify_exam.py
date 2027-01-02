"""Works out every part of the mock finals again in Python, from the given numbers alone, and compares: all sources and new numbers.
Also checks the marks (10 for each question), the formulas, and how answers are marked. Run: python3 verify_exam.py [address of the site]"""
import sys,math,pathlib
from math import log10 as L,floor,ceil,sqrt,pi
from playwright.sync_api import sync_playwright
U=sys.argv[1] if len(sys.argv)>1 else f'file://{pathlib.Path(__file__).resolve().parents[2]}/'
VN=sorted({i*i+i*j+j*j for i in range(12) for j in range(12)}-{0});fl=lambda x:floor(x+1e-9);up=lambda x:ceil(x-1e-9);dB=lambda x:10*L(x);R=lambda d:10**(d/10)
def erl(C,g):
    lo,hi=0,2*C
    for _ in range(80):
        m=(lo+hi)/2;b=1
        for k in range(1,C+1): b=m*b/(k+m*b)
        lo,hi=(m,hi) if b<g else (lo,m)
    return lo
GV=[.01,.005,.002,.001];T={5:[1.36,1.13,.9,.762],10:[4.46,3.96,3.43,3.09],20:[12,11.1,10.1,9.41],24:[15.3,14.2,13,12.2],31:[21.19,19.85,18.2,17.44],40:[29,27.3,25.7,24.5],70:[56.1,53.7,51,49.2],100:[84.1,80.9,77.4,75.2]}
for c,a in T.items():
    for g,x in zip(GV,a): assert abs(erl(c,g)-x)<.011*x+.001,(c,g,erl(c,g),x)
row=lambda K:T[min(c for c in T if c>=K)]
nl=lambda T_,n,z=6:(z*R(T_))**(2/n)/3;nx=lambda x,l=VN:min(v for v in l if v>=x-1e-9);si=lambda N,n,z=6:sqrt(3*N)**n/z;hx=lambda r:3*sqrt(3)/2*r*r
def code(sf,k):
    bits=[(k>>b)&1 for b in range(int(math.log2(sf))-1,-1,-1)];c=[1]
    for b in bits: c=c+[-x if b else x for x in c]
    return c
W4=[[1,1,1,1],[1,1,-1,-1],[1,-1,1,-1],[1,-1,-1,1]]
fs=lambda f,d:32.4+20*L(f)+20*L(d);am=lambda f,h:(1.11*L(f)-.7)*h-(1.56*L(f)-.8);sl=lambda b:44.9-6.55*L(b)
ok=lambda f,d,b,a:69.55+26.16*L(f)-13.82*L(b)-a+sl(b)*L(d);co=lambda f,d,b,a,c:46.3+33.9*L(f)-13.82*L(b)-a+sl(b)*L(d)+c
def sirfix(i,j,n,T,B,w):
    N=i*i+i*j+j*j;s=si(N,n);M=nx(nl(T,n));S=fl(B*1000/(2*w));return[N,s,dB(s),0 if dB(s)>=T else 1,nl(T,n),M,S,fl(S/M)]
def compare(A,S,M,N,c=None,R=None):
    C=c or 2.6*R*R;a=up(A/(M*C));b=up(A/(N*C));return[fl(S/M) if c else C,a,a*S,b,b*S,sqrt(3*M),sqrt(3*N),0,1]
def chain(T,n,B,w,z,A,R_):
    N=nx(nl(T,n));S=fl(B*1000/w);K=fl(S/N);M=up(A/(N*2.6*R_*R_));return[R(T),nl(T,n),N,S,K,K*z,M,K*z*N*M]
def band(a,b,c,d,w,z,N,M,R):
    S=fl((b-a)*1000/w);K=fl(S/N);return[b-a,S,K,K*z,K*z*N,K*z*N*M,sqrt(3*N),sqrt(3*N)*R]
def minR(a,b,T,N=None,i=0,j=0,f=None,P=0,G=0,H=0):
    N=N or i*i+i*j+j*j;k=sqrt(3*N)-1;l=(T-10*b*L(k))/(10*(b-a));return([dB(P)+30+G+H-fs(f,1)] if f else [N,sqrt(3*N)])+[k,10*b*L(k),10*(b-a),l,10**l,2.6*100**l]
def sector(N,n,T,S):
    o,s=dB(si(N,n)),dB(si(N,n,2));M=nx(nl(T,n,2));K=fl(S/M);return[o,0 if o>=T else 1,s,0 if s>=T else 1,nl(T,n,2),M,K,fl(K/3),N/M]
def two(a,b,T,U,n,S,m=None):
    m=m or n;N,M=nx(nl(T,n)),nx(nl(U,m));return[R(T),nl(T,n),N,R(U),nl(U,m),M,fl(S/N),fl(S/M),fl(S/M)/fl(S/N)]
def hand(P,n,h,m,v,w):
    x,y=(10**((P-q)/(10*n)) for q in(h,m));return[h-m,x,y,y-x,v/3.6,(y-x)/v*3.6,(y-x)/w*3.6,0 if w>v else 2]
def margin(P,e,n,m,v,s):
    y=e*10**((P-m)/(10*n));x=y-v/3.6*s;h=P-10*n*L(x/e);return[y,v/3.6,v/3.6*s,x,h,h-m]
def oper(P,l,m,g,L):
    a=l*m/60;o=[a];tt=[]
    for _,z,c in L: u=fl(T[c][g]/a);tt.append(u*z);o+=([T[c][g]] if len(L)==2 else [])+[u,u*z]
    return o+([100*t/P for t in tt] if len(L)==2 else [sum(tt)])+[100*sum(tt)/P]
def city(A,N,R,B,w,g,u,z=0):
    M=up(A/(N*2.6*R*R));S=fl(B*1000/w);K=fl(S/N);E=row(K)[g];t=E*N*M;return[M,S,K,E,t,t/u,t/u/S]+([K*8*N*M] if z else [])
def group(g,C,u=None,l=0,m=0):
    a=u or l*m/60;n=[fl(T[c][g]/a) for c in C];return[GV[g] if u else a]+n+[n[0]/C[0],n[3]/C[3],1]
def free(f,P,e,d): p=dB(P/1e6);t=p+fs(f,e);return[p,fs(f,e),t]+[p-20*L(x/e) for x in d]
def horn(f,w,h,P,d):
    l=3e8/(f*1e9);A=w/100*h/100;g=dB(4*pi*A/l**2);return[l,A,g,dB(P),fs(f*1000,d[0]/1000)]+[dB(P)+2*g-fs(f*1000,x/1000) for x in d]
def slope(P,e,n,m,d): p=dB(P/1e6);q=lambda N,x:p-10*N*L(x/e);return[p]+[q(n,x) for x in d]+[q(m,d[0]),q(m,d[2]),q(m,d[2])+30,q(n,d[2])-q(m,d[2])]
def hata(f,b,h,c,E,u,d):
    hi=f>1500;a=((3.2*L(11.75*h)**2-4.97) if hi else (8.29*L(1.54*h)**2-1.1)) if c else am(f,h);l=lambda x:co(f,x,b,a,3*c) if hi else ok(f,x,b,a);return[int(hi),a,sl(b),l(d[0])]+[E-l(x) for x in d]
def g2u(f,d,F,D,b,h):
    x,y=20*L(F/f),20*L(D/d);H,O=ok(f,d,b,am(f,h)),co(F,D,b,am(F,h),3);return[x,y,x+y,H,O,O-H,O-H-x-y]
def newR(f,d,F,b,h): l,m=co(f,d,b,am(f,h),3),co(F,1,b,am(F,h),3);return[f*d/F,sl(b),l,m,10**((l-m)/sl(b))]
def fit(D,Q,d):
    x=[L(y/100) for y in D];a=sum(p*q for p,q in zip(Q,x));b=sum(v*v for v in x);n=-a/10/b;p=-10*n*L(d*10);return[a,b,n,p,10**(p/10)*1e6]
def link(P,G,f,n,s,A): p=P+G-fs(f,1);g=(p-s)/10/n;return[fs(f,1),p,p-s,g,10**g,2.6*100**g,up(A/(2.6*100**g))]
def spread(C,b,w,z=None):
    S=[sum(W4[c][k]*x for c,x in zip(C,b)) for k in range(4)];o=[S]
    for i in w: o+=[4*b[i],b[i]]
    return o+([0] if z is not None else [])
def ovsf2(s,k,b,t,m,c):
    A,B=code(s,k),code(t,m);X=[x*y for x in b for y in A];Y=[x*y for x in c for y in B];n=max(s,t);S=[X[i]+Y[i] for i in range(n)];o=[t,A,B,S]
    for i,x in enumerate(c): o+=[t*x,x]
    return o
def tree(u,v,x):
    F=next(f for f in(512,256,128,64,32,16,8,4) if 3840/f>=v);s=sum(1/(3840/y) for y in u);return[s,1-s,F,(1-s)*F,(1-s)*F-F*x/3840]
def users(b,c,L):
    G=3840/b;W=fl(3840/c);o=[G,W]
    for e,i in L: n=fl(G/(R(e)*(1+i))+1);o+=([R(e)] if len(L)==2 else [])+[n,min(n,W)]
    return o
def snr(b,P,N,e): G=3840/b;s=P/1000/N;return[G,dB(G),s,dB(s),dB(s*G),R(e),fl(G/R(e)+1)]
def hsdpa(b,c,L): o=3.84*b*c/16;r=[o*sum(l)/len(l) for l in L];return[o,sum(L[0])/len(L[0])]+r+[sum(r)]
def gsm(k,B,N): c=round(B/.2)-1;K=fl(c/N);return[156.25,156.25/.577,1250,8*.577,k*8*.577,c,K,8*K]
def sites(P,B,T,n,z,L=VN): N=nx(nl(T,n),L);c=round(B/.2);K=fl(c/N);C=up(P*1e6/(K*z));return[nl(T,n),N,c,K,K*z,C,up(C/3)]
def cust(B,o,N,z,s): c=round(B/o/.2);k=fl(c/N);t=fl(k/3);return[B/o,c,k,t,t*z,3*t*z,3*t*z*s]
def lte(w,b,m,o): s=w*5*12;r=s*b*14/1000;return[w*5,s,s*.015,(w-s*.015)/2,s*b,r,r*(1-o/100),r*(1-o/100)*m]
import cmath
ift=lambda X:[sum(X[k]*cmath.exp(2j*pi*k*n/4) for k in range(4))/4 for n in range(4)]
def ofdm(B): X,Y=([1 if c=='1' else -1 for c in s] for s in B);a,b=ift(X),ift(Y);return[X,a[0].real,a[1].real,a[1].imag,a[2].real,a[3].imag,b[0].real,b[1].imag,b[2].real]
def qpsk(B): X=[{'11':.25,'01':.75,'00':1.25,'10':1.75}[s] for s in B];a=ift(X);return[X,a[0].real,a[1].real,a[1].imag,a[2].real,a[3].imag]
# answers that stand in the sheets, the midterm, the quizzes and the lectures
KNOWN={('compare',0):[80640,46080],('hand',0):[1000,1467.8,28.1],('free',0):[85.46,35.46,-56.02,-70,-85.58],('users',0):[33,128],('city',0):[18,666,95,84.1,10596.6,353220,95760],('fit',0):[-131.75,3.657,3.6,-55.6,2.75],('spread',0):[-1],('lte',0):[67.2,50.4,201.6],('sirfix',0):[7,7.49,8.75,22.15,400],('oper',0):[153,290,30600,34800],('horn',0):[29.08,67.96,-9.8,-49.8,-69.8],('gsm',0):[156.25,1250,124,17,136],('chain',0):[7,12,96,13],('tree',0):[56],('ofdm',0):[.5,-.5],('minR',0):[-35.5,2.34],('city',1):[2,125,10,3.43,82.3],('slope',0):[-69.03,-80.97,-99.03,-72.04,-112.04],('hsdpa',0):[.72,5.875,4.23,4.95,1.62],('two',0):[6.49,7,3.25,4],('g2u',0):[13,137.7,162.9,25.2],('snr',0):[400,26.02,-18.24,7.78],('sites',0):[8.69,12,10,70,928572,309524],('band',0):[175,43,344,1376,4128000],('band',1):[300,42,336,2352,6350400],('hand',1):[1,4467,5012,545,19.6,16.4],('fit',1):[-93.27,2.783,3.35,-53.7],('ovsf2',0):[4,-4,-1],('oper',1):[142,49700,24570,18795,93065],('newR',0):[2.14,34.41,151.1,139.7,2.15],('users',1):[800,128,160,85,211],('lte',1):[75,900,.75,113.4],('sirfix',1):[16.04,12.05,17.44,19,62,3],('horn',1):[16.22,72.4,-36.95,-56.95,-76.95],('minR',1):[-42.4,1.80],('minR',2):[12,3.2],('tree',1):[.4375,64,36],('qpsk',0):[.875,-.625],('hand',2):[1585,3311,77.7],('oper',2):[77100,40800,30960,148860],('oper',3):[47280,54978,41209,143467],('city',2):[31,19.85,476.4,1191],('group',0):[4,17,50,387],('group',1):[2,8,24,168],('group',2):[11,39,111,809],('fit',2):[-94.31,3.181,2.96,-50.4],('fit',3):[-92.5,2.92,3.17,-37.3],('snr',1):[266.7,-20,4.26],('snr',2):[800,-19.03,10],('users',2):[133.3,76,17,10,33],('users',3):[512,33,102,128],('lte',2):[302.4],('hata',1):[149,-91],('sites',1):[7,56,178572,59524],('tree',2):[76],('ovsf2',1):[16,1]}
same=lambda a,b:(len(a)==len(b) and all(abs(x-y)<1e-9 for x,y in zip(a,b))) if isinstance(a,list) else abs(a-b)<=2e-3*max(1e-9,abs(b)) or abs(a-b)<1e-9
with sync_playwright() as p:
    b=p.chromium.launch();g=b.new_page();er=[];g.on('pageerror',lambda e:er.append(str(e)));g.goto(U+'mobile.html#exams');g.wait_for_timeout(700)
    D=g.evaluate("""()=>{const {QS,mk,gen}=EXAM,o=[];const put=(id,p,i)=>{const Q=mk(id,p);o.push([id,i,p,Q.s.map(s=>s.v),Q.s.map(s=>s.m),Q.q+Q.s.map(s=>s.r+s.h+s.y+s.l).join()])};
      for(const id in QS){QS[id].S.forEach((s,i)=>put(id,s[1],i));for(let k=0;k<80;k++)put(id,QS[id].r(),-1)}return o}""");bad=0;n=0
    for id,i,pr,v,m,tx in D:
        w=globals()[id](**{('R_' if id=='chain' and k=='R' else k):x for k,x in pr.items()});n+=len(v)
        if len(w)!=len(v) or not all(same(float(x) if not isinstance(x,list) else x,y) for x,y in zip(v,w)) or abs(sum(m)-10)>1e-9 or any(q in tx for q in('NaN','undefined','Infinity','null')):
            bad+=1
            if bad<12: print(id,i,pr,'\n  site  ',v,'\n  python',w,'\n  marks',sum(m),[q for q in('NaN','undefined','Infinity','null') if q in tx])
        for k in KNOWN.get((id,i),[]):
            if not any(not isinstance(x,list) and abs(x-k)<=max(.006*abs(k),.02) for x in v): bad+=1;print('not as in the source:',id,i,k,v)
    print(len(D),'large questions,',n,'parts,',bad,'different')
    # every formula can be drawn, for the ten papers and 60 new ones
    f=g.evaluate("""()=>{let b=[];const t=Q=>Q.forEach(q=>q.s.forEach(s=>[s.r,s.h].forEach(x=>{try{katex.renderToString(x,{throwOnError:true,strict:false})}catch(e){b.push(q.id+' '+s.k+' '+x.slice(0,90)+' '+e.message.slice(0,60))}})));for(let i=1;i<11;i++)t(EXAM.ten(i));for(let i=0;i<60;i++)t(EXAM.gen(i*7919));return b}""");print(len(f),'bad formulas',f[:6])
    # marking: a right paper gets 10, each planted mistake is recognised, one wrong value costs half in the parts that follow
    r=g.evaluate("""()=>{const {QS,mk,grade}=EXAM,o=[],W=s=>Array.isArray(s.v)?s.v.join(', '):String(s.v);let slips=0,known=0;for(const id in QS)for(const[,p]of QS[id].S){const Q=mk(id,p),a=Q.s.map(W);Q.s.forEach((s,i)=>{if(grade(Q,i,a).g!==1)o.push([id,s.k,'right answer not accepted',a[i]])});
      Q.s.forEach((s,i)=>{for(const[f,y]of s.z){let v;try{v=f(Q.v)}catch(e){o.push([id,s.k,String(e)]);continue}if(v===undefined||(typeof v==='number'&&!isFinite(v)))continue;const q=Array.isArray(v)?v.join(', '):String(v),z=[...a];z[i]=q;const g=grade(Q,i,z);if(g.g===1){if(!Array.isArray(v)&&Math.abs(v-s.v)>Math.abs(s.v)*.03&&!s.o.t)o.push([id,s.k,'mistake accepted',q,s.v]);continue}slips++;if(g.y===y)known++}})}return{o,slips,known}}""");print('marking:',r['known'],'of',r['slips'],'planted mistakes explained;',len(r['o']),'problems',r['o'][:12])
    c=g.evaluate("""()=>{const Q=EXAM.mk('sirfix',EXAM.QS.sirfix.S[0][1]),a=['7','7.49','8.75','1','22.15','27','400','14'];return a.map((_,i)=>EXAM.grade(Q,i,a))}""");assert [x['g'] for x in c]==[1,1,1,1,1,0,1,.5],c
    print(er);sys.exit(bool(bad or f or r['o'] or er))
