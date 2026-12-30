"""Works out the answers of the Mobile question types again in Python, from the text of the question alone, and compares.
Run: python3 verify_types.py [address of the site]"""
import re,sys,math,pathlib
import cmath
from math import log10 as L,ceil,floor,pi
from playwright.sync_api import sync_playwright
U=sys.argv[1] if len(sys.argv)>1 else f'file://{pathlib.Path(__file__).resolve().parents[2]}/'
VN=sorted({i*i+i*j+j*j for i in range(12) for j in range(12)}-{0});nxt=lambda x:next(n for n in VN if n>=x-1e-9)
TAB={5:[1.36,1.13,.9,.762],10:[4.46,3.96,3.43,3.09],20:[12,11.1,10.1,9.41],24:[15.3,14.2,13,12.2],40:[29,27.3,25.7,24.5],70:[56.1,53.7,51,49.2],100:[84.1,80.9,77.4,75.2]};G={1:0,.5:1,.2:2,.1:3}
fl=lambda x:floor(x+1e-9);up=lambda x:ceil(x-1e-9)
def ans(k,n,q):
    if k=='reuse': i,j,R=n[:3];N=i*i+i*j+j*j;return N*0+R*math.sqrt(3*N)
    if k=='band': B,w,c,N,sl=n[:5];return fl((B*1000/(2*w)-c)/N)*sl
    if k=='city': A,R,S,N=n[:4];return up(A/(N*2.6*R*R))*S
    if k=='minN': d,e=n[:2];N=nxt((6*10**(d/10))**(2/e)/3);return 10*L((3*N)**(e/2)/6)
    if k=='sir': i,j,e=n[:3];g=n[-1];z=6 if 'six' in q else 2;N=i*i+i*j+j*j;return 0 if 10*L((3*N)**(e/2)/z)>=g else 1
    if k=='minR': N,a,b,T=n[:4];k0=math.sqrt(3*N)-1;return 10**((T-10*b*L(k0))/(10*(b-a)))
    if k=='hand': P,_,e,h,m,v=n[:6];return (10**((P-m)/10/e)-10**((P-h)/10/e))/(v/3.6)
    if k=='margin': P,_,e,m,v,s=n[:6];d=10**(-m/10/e)-v/3.6*s;return -10*e*L(d)-m
    if k=='erl': c,g,l,m,z=n[:5];return fl(TAB[c][G[g]]/(l*m/60))*z
    if k=='oper': P,x,a,y,b,g,l,m=n[:8];A=l*m/60;return 100*(fl(TAB[a][G[g]]/A)*x+fl(TAB[b][G[g]]/A)*y)/P
    if k=='cityT': A,N,R,B,w,g,a=n[:7];S=round(B*1000/w);return TAB[S//N][G[g]]*N*up(A/(N*2.6*R*R))/a/S
    if k=='fspl': P,g,h,f,d,d2=n[:6];return P+g+h-32.4-20*L(f)-20*L(d2)
    if k=='horn': w,h,e,f,P,d=n[:6];l=.3/f;g=10*L(4*pi*w*h/1e4/l/l);return 10*L(P)+2*g-32.4-20*L(f*1000)-20*L(d)
    if k=='logd': _,P,e,a,b,T=n[:6];return 10**((P-T)/10/e)
    if k=='hata':
        f,hb,hm,d,E=n[:5];F=L(f);big='Large' in q;c=f>1500
        a=(3.2*L(11.75*hm)**2-4.97 if c else 8.29*L(1.54*hm)**2-1.1) if big else (1.11*F-.7)*hm-(1.56*F-.8)
        return E-((46.3+33.9*F+(3 if big else 0) if c else 69.55+26.16*F)-13.82*L(hb)-a+(44.9-6.55*L(hb))*L(d))
    if k=='fitn': D,P,e=n[:4],n[4:8],n[-1];x=[L(d/100) for d in D];s=-sum(p*y for p,y in zip(P,x))/10/sum(y*y for y in x);return -10*s*L(e*10)
    if k=='ovsf': u,v=n[:-1],n[-1];return round((1-sum(x/3840 for x in u))*3840/v)
    if k=='wusers': b,e,i,c=n[0],n[1],n[2],n[3];return min(floor(3840/b/(10**(e/10)*(1+i))+1),3840/c)
    if k=='snr': b,P,N=n[:3];return 10*L(P/1000/N*3840/b)
    if k=='hsdpa': b=2 if 'QPSK' in q else 4;r={'¼':.25,'½':.5,'¾':.75}[re.search('[¼½¾]',q).group()];return 3.84*b*r/16*sum(n[-4:])/4
    if k=='gsm': B,N,_,t,z=n[:5];return fl(fl(B*5/N)/3)*t*3*z
    if k=='sites': P,B,d,e=n[:4];N=nxt((6*10**(d/10))**(2/e)/3);return ceil(ceil(P*1e6/(floor(B*5/N)*8))/3)
    if k=='burst': return n[-2]*n[-1]
    if k=='rb': w=n[0];return (w-w*5*12*.015)/2
    if k=='rate': w=n[0];b=2 if 'QPSK' in q else 4 if '16-QAM' in q else 6;m=1 if 'one antenna' in q else int(re.search(r'(\d)×',q).group(1));o=int(re.search(r'(\d+)% overhead',q).group(1));return w*60*b*.014*(1-o/100)*m
    if k=='ifft': X=[1 if c=='1' else -1 for c in re.search(r'bits ([01]{4})',q).group(1)];return (sum(X[m]*cmath.exp(2j*pi*m*3/4) for m in range(4))/4).imag
    if k=='spread':
        C=[list(map(int,c.split(','))) for c in re.findall(r'code \(([^)]*)\)',q)];b=[int(x) for x in re.findall(r'bit (-?1)',q)];s=[sum(c[i]*v for c,v in zip(C,b)) for i in range(4)];w=int(re.search(r'recover user (\d)',q).group(1))-1
        assert sum(x*y for x,y in zip(s,C[w]))/4==b[w];return tuple(s)
    if k=='ids': M,m,C,N,l,i,s=re.findall(r'\d+',q)[:7];return M+m+l
with sync_playwright() as p:
    b=p.chromium.launch();g=b.new_page();g.goto(U+'mobile.html');g.wait_for_timeout(500)
    data=g.evaluate("TYPES.flatMap(T=>Array.from({length:150},()=>{const Q=T.g();return[T.id,Q.q,Q.s.map(s=>s[4])]}))");bad=0;seen={}
    for k,q,s in data:
        q=q.replace('−','-').replace('₀','').replace('x²','');t=re.sub(r'(?<=\d),(?=\d{3}\b)(?=\d{3} people)|(?<=\d),(?=000,\d{3} people)','',q)
        n=[float(x) if '.' in x else int(x) for x in re.findall(r'(?<![\w.])-?\d+(?:\.\d+)?',t)]
        a=ans(k,n,q);w=tuple(s[0]) if k=='spread' else s[-1]
        ok=a==w if isinstance(w,(str,tuple)) else abs(a-w)<=1e-6*max(1,abs(w));seen[k]=seen.get(k,0)+ok
        if not ok:
            bad+=1
            if bad<12: print(k,q,'| python',a,'| site',w)
    print(len(data),'questions,',bad,'different',{k:v for k,v in seen.items() if v<150});sys.exit(bool(bad))
