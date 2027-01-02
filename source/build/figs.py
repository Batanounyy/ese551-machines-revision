"""SVG drawings. Width 360 so text stays readable on a phone. Colours are CSS variables."""
import math,json
W=360
def esc(s): return s.replace('&','&amp;').replace('<','&lt;')
def T(x,y,s,a='middle',c='',f='var(--ink)',z=13,b=0,i=0):
    st=(' font-weight="700"' if b else '')+(' font-style="italic"' if i else '')
    return f'<text x="{x:.1f}" y="{y:.1f}" text-anchor="{a}" font-size="{z}" fill="{f}"{st}>{esc(s)}</text>'
def H(*a,**k): return T(*a,**k).replace('<text ','<text paint-order="stroke" stroke="var(--card)" stroke-width="4" ')
def B(x,y,w,h,s='',f='var(--fa)',z=13,r=4,st='var(--ink)',b=0,sw=1.4,d=''):
    o=f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{r}" fill="{f}" stroke="{st}" stroke-width="{sw}"'+(f' stroke-dasharray="{d}"' if d else '')+'/>'
    ls=s.split('\n') if s else []
    for k,l in enumerate(ls): o+=T(x+w/2,y+h/2+z*.35+(k-(len(ls)-1)/2)*(z+2),l,z=z,b=b)
    return o
def L(x1,y1,x2,y2,c='var(--ink)',w=1.6,d='',ar=0):
    o=f'<line x1="{x1:.1f}" y1="{y1:.1f}" x2="{x2:.1f}" y2="{y2:.1f}" stroke="{c}" stroke-width="{w}"'+(f' stroke-dasharray="{d}"' if d else '')+' stroke-linecap="round"/>'
    if ar: o+=AH(x1,y1,x2,y2,c)
    if ar==2: o+=AH(x2,y2,x1,y1,c)
    return o
def AH(x1,y1,x2,y2,c='var(--ink)',s=7):
    t=math.atan2(y2-y1,x2-x1);p=[(x2,y2)]+[(x2-s*math.cos(t+k),y2-s*math.sin(t+k)) for k in(.42,-.42)]
    return '<polygon points="'+' '.join(f'{a:.1f},{b:.1f}' for a,b in p)+f'" fill="{c}"/>'
def A(*a,**k): return L(*a,ar=1,**k)
def P(d,c='var(--ink)',w=1.8,f='none',da=''):
    return f'<path d="{d}" fill="{f}" stroke="{c}" stroke-width="{w}"'+(f' stroke-dasharray="{da}"' if da else '')+' stroke-linejoin="round" stroke-linecap="round"/>'
def PL(pts,c='var(--ink)',w=1.8,f='none',da='',close=0): return P('M'+'L'.join(f'{x:.1f} {y:.1f}' for x,y in pts)+('Z' if close else ''),c,w,f,da)
def C(x,y,r,f='var(--fa)',st='var(--ink)',w=1.5,s='',z=13,b=0):
    return f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{r}" fill="{f}" stroke="{st}" stroke-width="{w}"/>'+(T(x,y+z*.35,s,z=z,b=b) if s else '')
def S(h,body,label): return f'<svg viewBox="0 0 {W} {h}" role="img" aria-label="{esc(label)}">{body}</svg>'
ac,mu,hl,fb,fc,bad,ok='var(--c)','var(--mute)','var(--hl)','var(--fb)','var(--fc)','var(--bad)','var(--ok)'
F={}
def fig(n,h,label):
    def d(fn): F[n]=S(h,fn(),label); return fn
    return d
def fn(f,x0,x1,n=80): return [(x0+(x1-x0)*k/n,f(k/n)) for k in range(n+1)]
def grid(x,y,m,s,z=12,fill=None,hi=()):
    o=''
    for r,row in enumerate(m):
        for c,v in enumerate(row): o+=B(x+c*s,y+r*s,s,s,str(v),f=(fill(r,c,v) if fill else (hl if (r,c) in hi else 'var(--card)')),z=z,r=0,sw=1)
    return o
# ---------- computer vision
@fig('pinhole',190,'Pinhole camera with similar triangles')
def _():
    o=L(10,95,350,95,c=mu,w=1,d='4 4')+A(40,95,40,25,c=ac,w=3)+T(24,62,'H',b=1,f=ac)
    o+=L(230,20,230,88,w=4)+L(230,102,230,165,w=4)+L(320,50,320,140,w=2)+A(320,95,320,128,c=ac,w=3)+T(336,116,'h',b=1,f=ac)
    o+=L(40,25,320,128.2,c=bad,w=1.3)+T(135,184,'Z (distance to the object)',z=12)+L(40,170,230,170,w=1,ar=2)+T(275,184,'f',z=13,b=1)+L(230,170,320,170,w=1,ar=2)
    return o+T(230,14,'pinhole',z=12)+T(318,42,'sensor',z=12)+T(180,150,'h / f = H / Z',z=14,b=1)
@fig('formation',150,'Scene, sampling grid and quantised matrix')
def _():
    import random
    o=B(6,24,92,92,'',f=fc)+C(52,70,28,f=ac)+T(52,16,'scene',z=12)+A(102,70,126,70)
    o+=''.join(B(130+c*23,24+r*23,23,23,'',r=0,sw=.8,f=(ac if (c-1.5)**2+(r-1.5)**2<2 else fc)) for r in range(4) for c in range(4))+T(176,16,'sampling',z=12)+A(226,70,250,70)
    m=[[210,205,207,211],[204,60,58,206],[208,57,61,203],[212,206,209,210]]
    return o+grid(254,24,m,25,z=10.5)+T(304,16,'quantization',z=12)+T(176,138,'cut space into pixels',z=11.5,f=mu)+T(304,144,'round to 0…255',z=11.5,f=mu)
@fig('conv',200,'A 3 by 3 kernel over an image gives one output number')
def _():
    m=[[10,10,10,80,80],[10,10,10,80,80],[10,10,10,80,80],[10,10,10,80,80]]
    k=[[-1,0,1]]*3
    o=grid(6,30,m,27,z=11,hi=[(r,c) for r in range(3) for c in range(1,4)])+T(73,20,'image',z=12)+T(152,76,'×',z=18)+grid(166,30,k,25,z=12,fill=lambda r,c,v:'var(--fa)')+T(203,20,'kernel',z=12)+T(256,76,'=',z=18)
    o+=B(272,45,66,46,'210',f=hl,z=17,b=1)+T(305,36,'one pixel',z=12)
    return o+T(180,168,'(80 − 10) + (80 − 10) + (80 − 10) = 210',z=13.5,b=1)+T(180,188,'then move one step and repeat',z=12,f=mu)
@fig('aliasing',150,'A fast wave sampled too slowly looks like a slow wave')
def _():
    f=lambda t:70-38*math.sin(2*math.pi*9*t); g=lambda t:70+38*math.sin(2*math.pi*1*t)
    o=PL(fn(f,10,350,360),c=mu,w=1.3)+PL(fn(g,10,350),c=bad,w=2.4,da='7 4')
    for k in range(11): o+=C(10+340*k/10,f(k/10),4.5,f=hl)
    return o+T(10,134,'grey: real fast wave',a='start',z=12)+T(350,134,'red: what the samples show',a='end',z=12,f=bad)
@fig('pyramid',190,'Gaussian pyramid, each level half the size')
def _():
    o='';y=164
    for s,l,x in((150,'G0: 512 × 512',85),(75,'G1: 256 × 256',210),(38,'G2: 128 × 128',290),(19,'G3',340)):
        o+=B(x-s/2,y-s,s,s,'',f='var(--fa)')+T(x,y+17,l if s>50 else l[:2],z=11.5)
    return o+T(262,30,'blur, then keep every 2nd pixel',z=12)+A(163,60,196,82)+A(250,112,272,122)
@fig('edge1d',190,'Intensity step, first derivative spike, second derivative zero crossing')
def _():
    sg=lambda t:1/(1+math.exp(-(t-.5)*28))
    o=PL(fn(lambda t:52-38*sg(t),80,350),c=ac,w=2.4)+PL(fn(lambda t:112-38*4*sg(t)*(1-sg(t)),80,350),c=bad,w=2.4)
    d2=lambda t:sg(t)*(1-sg(t))*(1-2*sg(t))*10.4
    o+=PL(fn(lambda t:162-20*d2(t),80,350),c='var(--ink)',w=2.2)+L(80,162,350,162,c=mu,w=1,d='3 4')+L(215,8,215,184,c=mu,w=1,d='4 4')
    return o+T(4,36,'intensity',a='start',z=12)+T(4,104,'1st derivative',a='start',z=11.5)+T(4,166,'2nd derivative',a='start',z=11)+T(222,80,'peak',a='start',z=12,f=bad)+T(222,184,'zero crossing',a='start',z=12)
@fig('canny',150,'Canny stages')
def _():
    o='';n=['gradient','NMS','2 thresholds','hysteresis']
    for k in range(4):
        x=4+k*90;o+=B(x,20,80,90,'',f='var(--card)')
        c=[(x+12,95),(x+25,70),(x+42,52),(x+68,38)]
        if k==0:o+=PL(c,c=mu,w=13)
        if k==1:o+=PL(c,w=2)+PL([(x+50,92),(x+66,84)],w=2,c=mu)
        if k==2:o+=PL(c[:3],w=3,c=ac)+PL(c[2:],w=2.4,c='var(--warn)',da='4 3')+PL([(x+50,92),(x+66,84)],w=2.4,c='var(--warn)',da='4 3')
        if k==3:o+=PL(c,w=3,c=ac)
        o+=T(x+40,14,str(k+1),z=12,b=1)+T(x+40,126,n[k],z=12)
    return o+T(180,146,'solid = strong, dashed = weak. Weak stays only if it touches strong.',z=10.6,f=mu)
@fig('hough',180,'Image points become curves that meet at one point in rho theta space')
def _():
    o=B(6,14,150,130,'',f='var(--card)')+L(20,130,142,30,c=ac,w=2)
    pts=[(38,115.2),(81,80),(120,48)]
    cs=[bad,'var(--warn)',ok]
    for (x,y),c in zip(pts,cs):o+=C(x,y,5,f=c)
    o+=T(81,162,'image (x, y)',z=12)+B(196,14,158,130,'',f='var(--card)')+T(275,162,'ρ against θ',z=12)
    th0=math.atan2(142-20,130-30);rh=20*math.cos(th0)+130*math.sin(th0)
    for (x,y),c in zip(pts,cs):
        q=[]
        for k in range(61):
            t=math.pi*k/60;r=x*math.cos(t)+y*math.sin(t);q.append((196+158*k/60,79-r*.42))
        o+=PL(q,c=c,w=2)
    X=196+158*th0/math.pi;Y=79-rh*.42
    return o+C(X,Y,7,f='none',w=2.4)+T(X+4,Y-13,'the line',z=12,b=1)+T(180,178,'three pixels vote for the same (ρ, θ)',z=12,f=mu)
@fig('window',135,'Window on a flat area, an edge and a corner')
def _():
    o=''
    for k,(n,s) in enumerate((('flat','no change'),('edge','change one way'),('corner','change both ways'))):
        x=8+k*118;o+=B(x,6,108,84,'',f='var(--card)')
        if k==1:o+=f'<rect x="{x+54}" y="7" width="53" height="82" fill="{ac}" opacity=".55"/>'
        if k==2:o+=f'<rect x="{x+54}" y="45" width="53" height="44" fill="{ac}" opacity=".55"/>'
        o+=f'<rect x="{x+39}" y="{30}" width="30" height="30" fill="none" stroke="{bad}" stroke-width="2.5"/>'
        o+=(L(x+32,45,x+14,45,c=bad,ar=1)+L(x+76,45,x+94,45,c=bad,ar=1) if k else '')+(L(x+54,24,x+54,10,c=bad,ar=1)+L(x+54,66,x+54,82,c=bad,ar=1) if k==2 else '')
        o+=T(x+54,108,n,z=13,b=1)+T(x+54,125,s,z=12,f=mu)
    return o
@fig('harris',215,'Flat, edge and corner regions in the eigenvalue plane')
def _():
    o=f'<path d="M50 180L50 14L112 14Q104 118 50 138Z" fill="{fb}"/><path d="M50 180L330 180L330 122Q160 134 92 180Z" fill="{fb}"/><path d="M118 14L330 14L330 116Q150 128 118 14Z" fill="{fc}"/>'
    o+=f'<path d="M50 180L50 140Q88 146 90 180Z" fill="var(--fa)"/>'+A(50,180,345,180)+A(50,180,50,8)+T(344,198,'λ₁',z=14,i=1)+T(34,20,'λ₂',z=14,i=1)
    return o+T(232,64,'corner',z=15,b=1)+T(232,84,'both large, R > 0',z=12)+T(78,50,'edge',z=13,b=1)+T(78,67,'R < 0',z=12)+T(255,152,'edge',z=13,b=1)+T(255,169,'R < 0',z=12)+T(66,170,'flat',z=12,b=1)+T(180,212,'edge = one large, one small eigenvalue',z=11.5,f=mu)
@fig('sift',175,'SIFT: 16 by 16 patch, 4 by 4 cells, 8 bins, 128 numbers')
def _():
    import random;random.seed(4);o=''
    for r in range(4):
        for c in range(4):
            x,y=8+c*32,14+r*32;o+=B(x,y,32,32,'',r=0,f='var(--card)',sw=1)
            for k in range(8):
                t=k*math.pi/4;s=4+random.random()*10;o+=L(x+16,y+16,x+16+s*math.cos(t),y+16+s*math.sin(t),c=ac,w=1.6)
    o+=T(72,160,'4 × 4 cells',z=12)+A(145,78,180,78)
    for k,h in enumerate((30,62,18,44,26,70,38,14)):o+=B(192+k*13,120-h,11,h,'',f=ac,r=0,sw=.8)
    return o+T(244,138,'8 directions per cell',z=12)+T(260,164,'4 × 4 × 8 = 128 numbers',z=13,b=1)
@fig('ratio',160,'A clear best match and an ambiguous one')
def _():
    o=''
    for k,(q,a,b,t,c) in enumerate((('A',.15,.60,'0.15 / 0.60 = 0.25: accept',ok),('B',.33,.40,'0.33 / 0.40 = 0.83: reject',bad))):
        y=14+k*74;o+=C(18,y+22,12,s=q,b=1)
        o+=B(46,y,a*380,16,'',f=c,r=2)+T(52+a*380,y+13,f'{a:.2f} best',a='start',z=12)+B(46,y+22,b*380,16,'',f='var(--fa)',r=2)+T(52+b*380 if b<.5 else 40+b*380,y+35,f'{b:.2f} second',a='start' if b<.5 else 'end',z=12)+T(46,y+56,t,a='start',z=13,b=1,f=c)
    return o
@fig('transforms',130,'A square under translation, rigid, similarity, affine and homography')
def _():
    o='';sq=[(-17,-17),(17,-17),(17,17),(-17,17)]
    rt=lambda t,s=1:lambda x,y:(s*(x*math.cos(t)-y*math.sin(t)),s*(x*math.sin(t)+y*math.cos(t)))
    fs=[('translate',2,lambda x,y:(x+7,y-7)),('rigid',3,rt(.45)),('similarity',4,rt(.45,1.35)),('affine',6,lambda x,y:(x+.55*y,.8*y-.1*x)),('homography',8,lambda x,y:((x*1.3)/(1+.012*y),(y*1.2)/(1+.012*y)))]
    for k,(n,d,f) in enumerate(fs):
        x=36+k*72;o+=PL([(x+a,48+b) for a,b in sq],c=mu,w=1.2,da='3 3',close=1)+PL([(x+f(a,b)[0],48+f(a,b)[1]) for a,b in sq],c=ac,w=2.4,f='var(--fa)',close=1)+T(x,100,n,z=11.5)+T(x,118,f'{d} DoF',z=12.5,b=1)
    return o
@fig('homography',165,'A flat scene from two viewpoints, or a camera that only rotates')
def _():
    o=PL([(30,20),(150,20),(150,30),(30,30)],f='var(--fa)',close=1)+T(90,14,'flat wall',z=12)
    for x in(45,135):o+=PL([(x-10,122),(x+10,122),(x,104)],f=ac,close=1)+L(x,104,60 if x<90 else 50,32,c=mu,w=1,d='4 3')+L(x,104,130 if x<90 else 125,32,c=mu,w=1,d='4 3')
    o+=A(60,132,120,132,c=bad)+T(90,154,'any move, planar scene',z=12,b=1)+L(180,8,180,150,c=mu,w=1,d='2 5')
    for t in(-.75,-.25,.25,.75):
        o+=A(270,112,270+80*math.sin(t),112-80*math.cos(t),c=ac if abs(t)<.5 else mu,w=1.6)
    return o+C(270,112,11,f=ac)+P('M240 134Q270 146 300 134',c=bad)+AH(286,141,301,133,c=bad)+T(270,160,'rotation only, any scene',z=12,b=1)
@fig('ransac',165,'RANSAC: a line through two inliers wins over one through an outlier')
def _():
    pts=[(22,120),(42,108),(60,99),(80,88),(100,76),(120,66),(140,54)];out=[(50,40),(125,120),(90,132)];o=''
    for k in(0,1):
        X=k*182;o+=B(X+4,4,170,134,'',f='var(--card)')
        a,b=((50,40),(125,120)) if k==0 else (pts[0],pts[5]);m=(b[1]-a[1])/(b[0]-a[0]);y=lambda x:a[1]+m*(x-a[0])
        n=0
        o+=L(X+22,y(18),X+150,y(146),c=bad if k==0 else ok,w=2.2)
        for p in pts+out:
            i=abs(p[1]-y(p[0]))/math.hypot(1,m)<6;n+=i;o+=C(X+p[0]+4,p[1],5,f=(ok if k else 'var(--warn)') if i else 'var(--fa)')
        o+=T(X+89,157,f'{n} inliers: '+('drop it' if k==0 else 'keep it'),z=13,b=1,f=bad if k==0 else ok)
    return o
@fig('camera',135,'World point to camera frame to pixel')
def _():
    o=B(4,34,84,50,'world\n(X, Y, Z)')+A(90,59,136,59)+T(113,48,'[R | t]',z=12.5,b=1,f=ac)+B(138,34,84,50,'camera\n(Xc, Yc, Zc)',z=12)+A(224,59,270,59)+T(247,48,'K',z=14,b=1,f=ac)+B(272,34,84,50,'pixel\n(u, v)')
    return o+T(113,104,'where it stands',z=12,f=mu)+T(113,119,'extrinsics, 6 DoF',z=12,f=mu)+T(247,104,'what is inside',z=12,f=mu)+T(247,119,'intrinsics',z=12,f=mu)+T(180,18,'then divide by Zc',z=12)
@fig('bayer',165,'RGGB Bayer mosaic')
def _():
    o='';col={'R':'#d84a3a','G':'#3f9b55','B':'#3a6fd0'}
    for r in range(4):
        for c in range(6):
            k='RG'[c%2] if r%2==0 else 'GB'[c%2];o+=f'<rect x="{8+c*32}" y="{8+r*32}" width="32" height="32" fill="{col[k]}" stroke="var(--card)" stroke-width="2"/>'+T(24+c*32,29+r*32,k,f='#fff',b=1)
    o+=f'<rect x="8" y="8" width="64" height="64" fill="none" stroke="var(--ink)" stroke-width="3.5"/>'
    return o+T(214,32,'25% red',a='start',b=1)+T(214,54,'50% green',a='start',b=1)+T(214,76,'25% blue',a='start',b=1)+T(214,106,'each pixel is missing',a='start',z=12,f=mu)+T(214,122,'2 of its 3 colours',a='start',z=12,f=mu)+T(104,156,'the pattern repeats every 2 × 2',z=12)
@fig('gamma',195,'Gamma curve: code against light')
def _():
    f=lambda t:165-150*t**(1/2.2)
    o=A(50,165,335,165)+A(50,165,50,6)+PL(fn(f,50,320),c=ac,w=2.8)+L(50,165,320,15,c=mu,w=1.2,d='5 4')
    for v in(.13,.59):
        x=50+270*v;y=f(v);o+=L(x,165,x,y,c=bad,w=1.2,d='4 3')+L(50,y,x,y,c=bad,w=1.2,d='4 3')+C(x,y,4,f=bad)+T(x,181,f'{v}',z=12)+T(44,y+4,'100' if v<.5 else '200',a='end',z=12)
    return o+T(330,181,'light',z=12)+T(56,12,'code',a='start',z=12)+T(238,112,'dashed: linear',z=12,f=mu,a='start')
@fig('isp',150,'RAW to JPEG pipeline')
def _():
    n=['RAW','black level','demosaic','white\nbalance','colour\nmatrix','gamma','sharpen','JPEG'];o=''
    for k,s in enumerate(n):
        r,c=divmod(k,4);x=4+c*90;y=14+r*70;o+=B(x,y,74,42,s,f=(hl if s=='gamma' else 'var(--fa)'),z=12.5)
        if c<3:o+=A(x+75,y+21,x+89,y+21)
    return o+PL([(311,56),(311,70),(41,70),(41,82)],w=1.6)+AH(41,74,41,84)+T(180,144,'before gamma everything is linear light',z=12,f=mu)
@fig('splits',95,'Train 60, validation 20, test 20 percent')
def _():
    return B(4,10,208,40,'train 60%',f='var(--fa)',b=1)+B(212,10,70,40,'val 20%',f=fb,b=1,z=12.5)+B(282,10,74,40,'test 20%',f=fc,b=1,z=12.5)+T(108,72,'fit the weights',z=12)+T(247,72,'choose',z=12)+T(319,72,'judge once',z=12)+T(319,88,'at the end',z=12,f=mu)
@fig('curves',165,'Healthy, overfitting and underfitting curves')
def _():
    o='';g=[('healthy',lambda t:1-math.exp(-5*t)*.9-.08,lambda t:.86-math.exp(-5*t)*.8),('overfitting',lambda t:1-math.exp(-5*t)*.9-.02,lambda t:.62*(1-math.exp(-8*t))-.22*max(0,t-.35)),('underfitting',lambda t:.42*(1-math.exp(-6*t)),lambda t:.38*(1-math.exp(-6*t)))]
    for k,(n,a,b) in enumerate(g):
        x=8+k*119;o+=L(x,120,x+104,120,c=mu,w=1.2)+L(x,120,x,14,c=mu,w=1.2)+PL(fn(lambda t:120-100*a(t),x,x+102),c=ac,w=2.4)+PL(fn(lambda t:120-100*b(t),x,x+102),c=bad,w=2.4,da='6 4')+T(x+52,137,n,b=1)
    return o+T(180,158,'accuracy over epochs: solid = train, dashed = validation',z=11.5,f=mu)
@fig('confusion',175,'Confusion matrix with TP, FN, FP and TN')
def _():
    o=T(206,14,'predicted',z=12)+T(150,32,'yes',b=1)+T(262,32,'no',b=1)+T(30,96,'truth',z=12)+T(76,72,'yes',b=1)+T(76,128,'no',b=1)
    o+=B(96,40,108,54,'TP\ncaught',f='var(--okf)')+B(206,40,108,54,'FN\nmissed',f='var(--badf)')+B(96,96,108,54,'FP\nfalse alarm',f='var(--badf)')+B(206,96,108,54,'TN\ncorrectly quiet',f='var(--okf)',z=12)
    return o+T(150,168,'precision reads this column',z=11,f=mu)+T(286,168,'recall reads the top row',z=11,f=mu)
@fig('cnn',165,'CNN: spatial size shrinks while channels grow')
def _():
    o='';d=[(4,84,3,'32×32×3','input'),(76,84,9,'32×32×32','conv'),(150,54,9,'16×16×32','pool'),(218,54,16,'16×16×64','conv'),(288,32,16,'8×8×64','pool')]
    for k,(x,s,n,a,b) in enumerate(d):
        for i in range(0,n,3 if n>3 else 1):
            q=i*1.7;o+=f'<rect x="{x+q:.1f}" y="{70-s/2-q*.5+8:.1f}" width="{s*.5:.1f}" height="{s}" fill="var(--fa)" stroke="var(--ink)" stroke-width="1"/>'
        o+=T(x+s*.25+6,138,a,z=10.8)+T(x+s*.25+6,154,b,z=12,b=1)
        if k<4:o+=A(x+s*.5+n*1.6+3,72,d[k+1][0]-3,72)
    return o
@fig('pool',135,'2 by 2 max pooling')
def _():
    m=[[1,3,2,1],[4,6,5,0],[7,2,1,8],[0,1,3,4]];cs=['var(--fa)',fb,fc,'var(--okf)']
    q=lambda r,c:cs[(r//2)*2+c//2]
    return grid(24,8,m,29,z=14,fill=lambda r,c,v:q(r,c))+A(156,66,214,66)+T(185,54,'max',b=1)+grid(228,30,[[6,5],[7,8]],36,z=16,fill=lambda r,c,v:cs[r*2+c])
@fig('transfer',120,'Frozen backbone and a new trainable head')
def _():
    return B(4,30,50,46,'photo',f='var(--card)',z=12)+A(56,53,72,53)+B(74,18,180,70,'pretrained backbone\nedges → textures → parts',f=fc,z=12.5)+A(256,53,274,53)+B(276,30,80,46,'new head',f=hl,b=1)+T(164,106,'frozen: 0 weights change',z=12,f=mu)+T(316,96,'trained',z=12,b=1)
# ---------- discrete
def NOT(x,y): return PL([(x,y-11),(x,y+11),(x+20,y)],f='var(--fa)',close=1)+C(x+24,y,4,f='var(--card)')
def AND(x,y,h=15): return P(f'M{x} {y-h}h14a{h} {h} 0 0 1 0 {2*h}h-14Z',f='var(--fa)')
def OR(x,y,h=15): return P(f'M{x} {y-h}h8q18 0 26 {h}q-8 {h} -26 {h}h-8q9 -{h} 0 -{2*h}Z',f='var(--fa)')
@fig('gates',230,'NOT, AND, OR gates and a combined circuit')
def _():
    o=''
    o+=L(14,32,36,32)+NOT(36,32)+L(64,32,88,32)+T(8,27,'p',z=13,i=1)+T(98,27,'¬p',z=13)+T(52,62,'NOT',b=1)
    o+=L(134,25,156,25)+L(134,39,156,39)+AND(156,32)+L(185,32,204,32)+T(128,24,'p',i=1)+T(128,46,'q',i=1)+T(216,26,'p ∧ q',z=12)+T(170,62,'AND',b=1)
    o+=L(256,25,282,25)+L(256,39,282,39)+OR(278,32)+L(312,32,330,32)+T(250,24,'p',i=1)+T(250,46,'q',i=1)+T(340,26,'p ∨ q',z=12)+T(294,62,'OR',b=1)
    o+=L(8,76,352,76,c=mu,w=1,d='2 5')
    o+=T(12,108,'p',i=1,z=15)+T(12,144,'q',i=1,z=15)+T(12,196,'r',i=1,z=15)+L(24,104,146,104)+L(24,140,62,140)+NOT(62,140)+PL([(90,140),(120,140),(120,122),(146,122)])+AND(146,113)+T(116,157,'¬q',z=12.5)
    o+=PL([(175,113),(210,113),(210,140),(240,140)])+T(196,105,'p ∧ ¬q',z=12)+L(24,192,62,192)+NOT(62,192)+PL([(90,192),(210,192),(210,154),(240,154)])+T(116,209,'¬r',z=12.5)+OR(236,147)+L(270,147,292,147)
    return o+T(296,186,'(p ∧ ¬q) ∨ ¬r',z=12.5,b=1)
@fig('circuit5',180,'OR of p and not r, with not q and r')
def _():
    o=T(10,40,'p',i=1,z=15)+T(10,88,'r',i=1,z=15)+T(10,146,'q',i=1,z=15)+L(22,36,150,36)+L(22,84,60,84)+NOT(76,68)+PL([(60,84),(60,68),(76,68)])+C(60,84,3,f='var(--ink)')+PL([(104,68),(128,68),(128,52),(150,52)])+AND(150,44)
    o+=L(22,142,76,142)+NOT(76,142)+PL([(104,142),(128,142),(128,134),(150,134)])+PL([(60,84),(60,112),(128,112),(128,118),(150,118)])+AND(150,126)
    o+=PL([(179,44),(214,44),(214,78),(246,78)])+PL([(179,126),(214,126),(214,92),(246,92)])+OR(242,85)+L(276,85,300,85)
    return o+T(196,34,'p ∧ ¬r',z=12.5)+T(196,146,'¬q ∧ r',z=12.5)+T(326,89,'out',b=1)
@fig('venn',130,'Five Venn diagrams')
def _():
    o='';n=['A ∪ B','A ∩ B','A − B','Aᶜ','A ⊕ B']
    for k in range(5):
        x=36+k*72;a,b=(x-9,48),(x+9,48);r=19
        bg=ac if k==3 else 'none'
        o+=f'<rect x="{x-33}" y="16" width="66" height="64" fill="{ac if k==3 else "var(--card)"}" stroke="var(--ink)"/>'
        c=lambda p,f,st='none':f'<circle cx="{p[0]}" cy="{p[1]}" r="{r}" fill="{f}" stroke="{st}" stroke-width="1.5"/>'
        h=math.sqrt(r*r-81);lens=f'<path d="M{x} {48-h:.1f}A{r} {r} 0 0 1 {x} {48+h:.1f}A{r} {r} 0 0 1 {x} {48-h:.1f}Z" fill="%s"/>'
        if k==0:o+=c(a,ac)+c(b,ac)
        if k==1:o+=lens%ac
        if k==2:o+=c(a,ac)+c(b,'var(--card)')
        if k==3:o+=c((x,48),'var(--card)','var(--ink)')+T(x,53,'A',z=12)
        if k==4:o+=c(a,ac)+c(b,ac)+lens%'var(--card)'
        if k!=3:o+=c(a,'none','var(--ink)')+c(b,'none','var(--ink)')
        o+=T(x,102,n[k],b=1)
    return o+T(180,124,'coloured = included',z=12,f=mu)
@fig('domino',140,'Falling dominoes as induction')
def _():
    o=L(8,100,352,100,w=2)
    for k in range(8):
        x=30+k*42;t=[62,48,34,20,8,0,0,0][k]
        o+=f'<rect x="{x}" y="42" width="11" height="58" rx="2" fill="{ac if t else "var(--fa)"}" stroke="var(--ink)" stroke-width="1.4" transform="rotate({t} {x+11} 100)"/>'
    return o+A(8,40,26,52,c=bad,w=2.4)+T(36,122,'basis: P(n₀)',z=12.5,b=1)+T(228,122,'step: P(k) falls, so P(k+1) falls',z=12.5,b=1)
@fig('special',150,'K5, C5, W5, Q3 and K3,2')
def _():
    o='';ring=lambda x,y,r,n:[(x+r*math.sin(2*math.pi*k/n),y-r*math.cos(2*math.pi*k/n)) for k in range(n)]
    def g(p,e): return ''.join(L(*p[a],*p[b],w=1.3) for a,b in e)+''.join(C(x,y,4,f=ac,w=1) for x,y in p)
    p=ring(36,52,29,5);o+=g(p,[(a,b) for a in range(5) for b in range(a)])
    p=ring(108,52,29,5);cy=[(k,(k+1)%5) for k in range(5)];o+=g(p,cy)
    p=ring(180,52,29,5)+[(180,52)];o+=g(p,cy+[(k,5) for k in range(5)])
    p=[(230,40),(264,40),(264,74),(230,74),(244,26),(278,26),(278,60),(244,60)];o+=g(p,[(0,1),(1,2),(2,3),(3,0),(4,5),(5,6),(6,7),(7,4),(0,4),(1,5),(2,6),(3,7)])
    p=[(306,30),(325,30),(344,30),(315,78),(336,78)];o+=g(p,[(a,b) for a in range(3) for b in(3,4)])
    for x,n,s in((36,'K₅','10 edges'),(108,'C₅','5 edges'),(180,'W₅','10 edges'),(254,'Q₃','12 edges'),(325,'K₃,₂','6 edges')):o+=T(x,112,n,b=1,z=15)+T(x,132,s,z=12,f=mu)
    return o
@fig('tape',150,'Turing machine head over a tape')
def _():
    t=['B','0','1','0','1','1','0','B'];o=''
    for k,s in enumerate(t):o+=B(20+k*40,70,40,38,s,f=hl if k==2 else 'var(--card)',r=0,z=16)
    return o+B(90,8,60,32,'s₀',b=1,z=15)+A(120,42,120,66,w=2.4)+T(160,20,'state, reads 1',a='start',z=12.5)+T(160,37,'rule (s₀, 1, s₁, 1, R)',a='start',z=12.5,f=ac,b=1)+T(120,130,'write 1',z=12.5)+A(150,126,192,126,c=ac)+T(200,130,'move right, state s₁',a='start',z=12.5)
# ---------- energy
def coil(x,y1,y2,n=5):
    s=(y2-y1)/n;return ''.join(P(f'M{x-13} {y1+k*s+s*.2:.1f}L{x+13} {y1+k*s+s*.8:.1f}',c='var(--cu)',w=4) for k in range(n))
@fig('core',205,'Rectangular core with a coil and an air gap')
def _():
    o=f'<path fill-rule="evenodd" d="M70 22H290V182H70ZM106 58H254V146H106Z" fill="var(--steel)" stroke="var(--ink)" stroke-width="1.6"/><rect x="250" y="94" width="44" height="14" fill="var(--card)"/>'+L(254,94,290,94)+L(254,108,290,108)
    o+=PL([(272,94),(272,40),(88,40),(88,164),(272,164),(272,108)],c=ac,w=2,da='7 5')+AH(150,40,190,40,c=ac)+coil(88,70,134)+A(34,76,70,76,c=bad)+T(40,68,'I',b=1,f=bad)+T(40,140,'N turns',z=12)
    return o+T(180,34,'φ',b=1,f=ac,z=15)+T(312,105,'gap',z=12.5)+T(178,92,'IN =',b=1,z=14)+T(178,112,'H l (core)',z=13)+T(178,130,'+ H l (gap)',z=13)+T(180,200,'dashed = mean path, through the middle of the material',z=11.5,f=mu)
@fig('twoloop',200,'Core with three arms and two loops')
def _():
    o=f'<path fill-rule="evenodd" d="M50 20H310V172H50ZM80 50H165V142H80ZM195 50H280V142H195Z" fill="var(--steel)" stroke="var(--ink)" stroke-width="1.6"/>'
    o+=PL([(180,35),(65,35),(65,157),(180,157)],c=ac,w=2,da='7 5')+PL([(180,35),(180,157)],c=bad,w=2,da='7 5')+PL([(180,35),(295,35),(295,157),(180,157)],c=ok,w=2,da='7 5')
    o+=AH(100,35,130,35,c=ac)+AH(180,80,180,102,c=bad)+AH(220,35,250,35,c=ok)+coil(65,66,126)+C(180,35,4,f='var(--ink)')
    return o+T(122,90,'φ₁',f=ac,b=1,z=15)+T(122,112,'loop 1',z=12)+T(207,100,'φ₂',f=bad,b=1,z=15)+T(244,78,'loop 2',z=12)+T(266,104,'φ₃',f=ok,b=1,z=15)+T(180,192,'φ₁ = φ₂ + φ₃',b=1,z=14)
@fig('bh',190,'B-H curves of three materials')
def _():
    o=A(40,165,345,165)+A(40,165,40,8);v=[('sheet steel',1.55,9,ac),('cast steel',1.5,4,ok),('cast iron',1.0,1.9,bad)]
    for n,m,k,c in v:
        o+=PL(fn(lambda t:165-88*m*(1-math.exp(-k*t)),40,300),c=c,w=2.4)+T(304,165-88*m*(1-math.exp(-k))+(-3 if n=='sheet steel' else 9 if n=='cast steel' else 3),n,a='start',z=10.5,f=c,b=1)
    t=.36;y=165-88*(1-math.exp(-1.9*t));x=40+260*t
    return o+L(40,y,x,y,d='4 3',c=bad,w=1.3)+A(x,y,x,163,c=bad,w=1.3)+T(34,y+4,'0.5',a='end',z=12)+T(x+4,181,'1550',z=12)+T(28,16,'B',b=1)+T(345,181,'H',b=1)+T(60,22,'shape only, use the course curve for numbers',a='start',z=11,f=mu)
@fig('hyst',225,'Hysteresis loop with saturation, remanence and coercivity')
def _():
    cx,cy=180,108;o=A(24,cy,340,cy)+A(cx,212,cx,8)
    up='M70 182C150 180 208 176 214 108C222 44 250 34 296 32';dn='M296 32C214 34 152 40 146 108C140 172 110 182 70 182'
    o+=P(up,c=ac,w=2.8)+P(dn,c=ac,w=2.8)+AH(150,176,176,163,c=ac)+AH(214,44,190,52,c=ac)
    yr=47
    o+=C(296,32,6,f=bad)+T(300,22,'1 saturation',a='middle',b=1,z=12.5)
    # remanence point: on descending branch at H=0
    o+=C(180,56,6,f=bad)+T(168,40,'2 remanence',a='end',b=1,z=12.5)+C(146,108,6,f=bad)+T(136,128,'3 coercivity',a='end',b=1,z=12.5)
    return o+T(192,16,'B',b=1,a='start')+T(338,126,'H',b=1)+T(180,222,'remanence: H = 0.  Coercivity: B = 0.',z=12,f=mu)
def Rz(x1,y,x2,s,below=0):
    n=6;m=(x2-x1)/n;p=[(x1,y)]+[(x1+m*(k+.5),y+(-6 if k%2==0 else 6)) for k in range(n)]+[(x2,y)];return PL(p)+T((x1+x2)/2,y+(24 if below else -12),s,z=12.5)
def Xz(x1,y,x2,s,below=0):
    n=4;m=(x2-x1)/n;return P(f'M{x1} {y}'+''.join(f'a{m/2} {m/2} 0 0 1 {m} 0' for _ in range(n)))+T((x1+x2)/2,y+(20 if below else -14),s,z=12.5)
def Rv(x,y1,y2,s,a='start'):
    n=6;m=(y2-y1)/n;p=[(x,y1)]+[(x+(-6 if k%2==0 else 6),y1+m*(k+.5)) for k in range(n)]+[(x,y2)];return PL(p)+T(x+(12 if a=='start' else -12),(y1+y2)/2+4,s,a=a,z=12.5)
def Xv(x,y1,y2,s,a='start'):
    n=4;m=(y2-y1)/n;return P(f'M{x} {y1}'+''.join(f'a{m/2} {m/2} 0 0 1 0 {m}' for _ in range(n)))+T(x+(14 if a=='start' else -8),(y1+y2)/2+4,s,a=a,z=12.5)
def eqc(V,I1,Rc,Xm,Req,Xeq,I2,load):
    o=PL([(20,48),(96,48)])+PL([(20,172),(338,172)])+C(20,48,3.5,f='var(--ink)')+C(20,172,3.5,f='var(--ink)')+T(20,114,V,b=1,z=14)+AH(40,48,62,48,c=bad)+T(52,38,I1,f=bad,b=1)
    o+=PL([(96,48),(188,48)])+L(96,48,96,76)+Rv(96,76,130,Rc,'end')+L(96,130,96,172)+L(144,48,144,76)+Xv(144,76,130,Xm)+L(144,130,144,172)
    o+=Rz(188,48,236,Req)+L(236,48,256,48)+Xz(256,48,304,Xeq)+PL([(304,48),(338,48),(338,76)])+AH(304,48,328,48,c=bad)+T(326,38,I2,f=bad,b=1)+Rv(338,76,130,'','end')+L(338,130,338,172)+T(322,100,load[0],a='end',z=12.5)+T(322,116,load[1],a='end',z=12.5)
    return o+T(120,192,'core branch',z=12,f=mu)+T(262,192,'windings and load',z=12,f=mu)
F['eqim']=S(200,eqc("V₁","I₁","Rc","Xm","Req","Xeq","I₂′",("R₂′(1−s)","s"))+L(268,104,322,104,w=1),'Induction machine equivalent circuit referred to the stator')
F['eqimr']=S(200,eqc("V₁′","I₁′","Rc′","Xm′","R₁′+R₂","X₁′+X₂","I₂",("R₂(1−s)","s"))+L(272,104,322,104,w=1),'Induction machine equivalent circuit referred to the rotor')
F['eqpt']=S(200,eqc("Vp","Ip","Rc","Xm","Req","Xeq","I′s",("load","a² ZL")),'Transformer equivalent circuit referred to the primary')
@fig('pfim',205,'Induction motor power flow')
def _():
    o='';st=[('Pin',62),('Pg = Pd',52),('Pm',42),('Pout',34)];x=4
    xs=[4,112,206,292]
    for k,(n,h) in enumerate(st):
        x=xs[k];w=(xs[k+1]-xs[k]) if k<3 else 58;y=70-h/2
        o+=f'<path d="M{x} {y}h{w-10}l10 {h/2}l-10 {h/2}h-{w-10}Z" fill="{["var(--fa)",fb,fc,"var(--okf)"][k]}" stroke="var(--ink)" stroke-width="1.4"/>'+T(x+w/2-3,75,n,b=1)
    for x,n,s in((58,'Pcu,s','stator copper'),(88,'Pcore','core'),(196,'Pcu,r','rotor copper'),(284,'Prot','rotational')):
        y=132 if n!='Pcore' else 162
        o+=A(x,98 if x<100 else 92,x,y,c=bad,w=2.2)+T(x if x!=58 else 46,y+15,n,z=13,b=1,f=bad)+T(x if x!=58 else 46,y+30,s,z=11.5,f=mu)
    return o+T(160,24,'air gap',z=12,f=mu)+T(180,14,'')+T(250,24,'shaft side',z=12,f=mu)
# ---------- mobile
def hexa(x,y,r,f,s='',z=12): return PL([(x+r*math.cos(k*math.pi/3),y+r*math.sin(k*math.pi/3)) for k in range(6)],f=f,w=1.2,close=1)+(T(x,y+z*.36,s,z=z,b=1) if s else '')
def clusters(r=17):
    o='';col=['var(--fa)',fb,fc];off=[(0,0),(0,-1),(1,-1),(1,0),(0,1),(-1,1),(-1,0)]
    pos=lambda q,p:(180+1.5*r*q,118+math.sqrt(3)*r*(p+q/2));cs=[(0,0),(2,1),(-1,3),(-3,2),(-2,-1),(1,-3),(3,-2)]
    for k,(a,b) in enumerate(cs):
        for i,(q,p) in enumerate(off):
            x,y=pos(a+q,b+p);o+=hexa(x,y,r,hl if i==0 else col[[0,1,2,1,2,1,2][k]],'AGBCDEF'[i])
    x0,y0=pos(0,0);x1,y1=pos(*cs[1]);return o+A(x0,y0,x1,y1,c=bad,w=2.6)+H((x0+x1)/2+4,(y0+y1)/2-7,'D',f=bad,b=1,z=15)
F['cluster']=S(238,clusters(),'Seven clusters of seven hexagonal cells')
@fig('handoff',205,'Signal strength of two base stations and the handoff margin')
def _():
    y1=lambda t:30+128*t**.8;y2=lambda t:30+128*(1-t)**.8
    o=A(40,170,350,170)+A(40,170,40,10)+PL(fn(y1,44,340),c=ac,w=2.6)+PL(fn(y2,44,340),c=ok,w=2.6)
    inv=lambda y:((y-30)/128)**1.25;h,m=110,138
    for y,n in((h,'P handoff'),(m,'P min')):o+=L(40,y,345,y,c=mu,w=1.2,d='5 4')+T(48,y-4,n,a='start',z=12)
    xa,xb=44+296*inv(h),44+296*inv(m);o+=C(xa,h,4.5,f=bad)+C(xb,m,4.5,f=bad)+L(xa,h,xa,170,c=bad,w=1.2,d='3 3')+L(xb,m,xb,170,c=bad,w=1.2,d='3 3')+L(xa,180,xb,180,c=bad,ar=2)+T((xa+xb)/2,197,'Δd = v Δt',b=1,f=bad)
    return o+T(62,24,'BS1',b=1,f=ac,a='start')+T(338,24,'BS2',b=1,f=ok,a='end')+L(150,h,150,m,c=bad,ar=2)+T(158,129,'ΔP',a='start',b=1,f=bad)+T(60,190,'distance',z=12,f=mu)
RING=[(180+92*math.cos(math.radians(30+60*k)),118+92*math.sin(math.radians(30+60*k))) for k in range(6)]
@fig('tier',236,'Your cell and the six cells of the first ring that use the same frequency')
def _():
    o=C(180,118,92,f='none',st=mu,w=1.2).replace('<circle','<circle stroke-dasharray="4 5"')+hexa(180,118,25,hl)
    for x,y in RING: o+=hexa(x,y,25,'var(--line)')
    x,y=RING[5];px,py=180-25,118
    return o+A(180,118,x,y,c=bad,w=2.6)+H((180+x)/2-4,(118+y)/2-9,'D',f=bad,b=1,z=16)+L(180,118,px,py,w=2.6,c=ac)+H(168,110,'R',f=ac,b=1,z=15)+C(px,py,4.5,f=ac)+T(px-9,py+5,'phone',a='end',z=12.5,f=ac,b=1)+C(180,118,4,f='var(--ink)')+T(180,160,'tower',z=12)
@fig('sector',236,'120 degree sectors: only two of the six cells send towards the phone')
def _():
    def cut(x,y,f): return P(f'M{x:.1f} {y:.1f}L{x+12.5:.1f} {y-21.65:.1f}L{x+25:.1f} {y:.1f}L{x+12.5:.1f} {y+21.65:.1f}Z',f=f,w=1.2)+L(x,y,x-25,y,w=1)
    o=hexa(180,118,25,'var(--card)')+cut(180,118,hl)
    for k,(x,y) in enumerate(RING):
        on=k in(2,3);o+=hexa(x,y,25,'var(--card)')+cut(x,y,bad if on else 'var(--line)')
        if on: d=math.hypot(180-x,118-y);o+=A(x+(180-x)*27/d,y+(118-y)*27/d,180-(180-x)*22/d,118-(118-y)*22/d,c=bad,w=2.4)
    return o+C(194,118,4.5,f=ac)+T(212,123,'phone',a='start',z=12.5,f=ac,b=1)
@fig('fading',180,'Path loss, shadowing and multipath')
def _():
    a=lambda t:26+110*t;b=lambda t:a(t)+13*math.sin(9*t+1);c=lambda t:b(t)+7*math.sin(95*t)*math.sin(31*t+.5)
    o=A(36,152,350,152)+A(36,152,36,8)+PL(fn(c,40,340,300),c=mu,w=1.1)+PL(fn(b,40,340),c=ac,w=2.6)+PL(fn(a,40,340),c=bad,w=2,da='7 4')
    return o+T(30,18,'Pr',a='end',b=1)+T(335,168,'log d',b=1)+T(190,24,'dashed: path loss',a='start',z=12,f=bad)+T(190,42,'thick: + shadowing',a='start',z=12,f=ac)+T(190,60,'thin: + multipath',a='start',z=12)
@fig('burst',120,'GSM normal burst')
def _():
    o='';x=4
    for w,s,b,f in((22,'T','3',fb),(88,'data','57','var(--okf)'),(14,'S','1',fc),(78,'training','26',hl),(14,'S','1',fc),(88,'data','57','var(--okf)'),(22,'T','3',fb),(26,'G','8.25','var(--card)')):
        o+=B(x,26,w,44,s,f=f,r=0,z=12.5)+T(x+w/2,86,b,z=12);x+=w
    return o+L(4,14,356,14,ar=2,w=1.2)+T(180,10,'')+T(180,112,'T tail, S stealing flag, G guard. Numbers = bits, total 156.25',z=11.5,f=mu)
@fig('gsm',285,'GSM network architecture')
def _():
    o=B(4,28,152,196,'',f='none',st=mu,d='5 4')+T(80,20,'RSS (radio)',b=1)+B(164,28,192,196,'',f='none',st=mu,d='5 4')+T(260,20,'NSS (switching)',b=1)
    o+=B(12,150,40,40,'MS\nME+SIM',z=10)+B(72,46,46,30,'BTS')+B(72,150,46,40,'BTS')+B(72,98,46,32,'BSC',f=fb,b=1)+B(126,98,26,32,'TR\nAU',z=10.5)
    o+=L(95,76,95,98)+L(95,130,95,150)+P('M52 168L60 162L58 172L71 168',c=bad,w=1.8)+T(60,206,'Um',z=12,f=bad,b=1)+T(104,144,'Abis',a='start',z=11.5,f=bad,b=1)+L(118,114,126,114)+PL([(152,114),(206,114)],w=2)+H(162,107,'A',z=12.5,f=bad,b=1)
    o+=B(206,96,54,36,'MSC',f=fb,b=1,z=14)+B(290,98,58,32,'GMSC')+L(260,114,290,114,w=2)
    for x,y,s in((176,42,'HLR'),(240,42,'VLR'),(304,42,'AuC'),(212,166,'EIR')):o+=B(x,y,44,28,s,f=fc)
    o+=L(198,70,222,96)+L(262,70,240,96)+L(304,56,284,56)+PL([(220,56),(228,56),(228,84),(290,84),(290,62),(304,62)],w=0)+L(233,132,233,166)
    o=o.replace(L(304,56,284,56),'')+PL([(198,42),(198,34),(326,34),(326,42)],w=1.4)
    o+=PL([(319,130),(319,240)])+B(268,240,88,32,'PSTN, ISDN',f='var(--card)',z=12)+B(60,240,150,32,'OSS: OMC-B, OMC-S',f='var(--okf)',z=12)+L(95,190,95,240,c=mu,w=1.2,d='4 3')+PL([(196,240),(196,132),(210,132)],c=mu,w=1.2,da='4 3')
    return o
@fig('areas',170,'Nested GSM service areas')
def _():
    o=''
    for k,(s,f) in enumerate((('national service area (MCC, CC)','var(--card)'),('PLMN: one operator (MNC, NDC)','var(--fa)'),('MSC / VLR area',fc),('location area (LAC)',fb),('cell (CI)',hl))):
        o+=B(4+k*18,4+k*24,352-k*36,162-k*30,'',f=f)+T(180,21+k*24,s,z=12.5,b=k==3)
    return o
@fig('gsmch',250,'Tree of GSM logical channels')
def _():
    o=B(4,108,50,30,'logical',z=12)
    def br(y,s,ks,yy):
        r=PL([(54,123),(62,123),(62,y),(70,y)],w=1.3)+B(70,y-14,72,28,s,f=fb,z=12)
        for (n,d),Y in zip(ks,yy):r+=PL([(142,y),(152,y),(152,Y),(162,Y)],w=1.2)+B(162,Y-11,60,22,n,f={'↓':fc,'↑':hl,'↕':'var(--okf)'}[d[0]],z=12)+T(230,Y+4,d,a='start',z=11.5)
        return r
    o+=br(20,'TCH',[('TCH/F, H','↕ speech, data')],[20])
    o+=br(76,'BCH',[('FCCH','↓ frequency'),('SCH','↓ time, BSIC'),('BCCH','↓ cell info')],[50,76,102])
    o+=br(156,'CCCH',[('PCH','↓ paging'),('RACH','↑ mobile asks'),('AGCH','↓ channel given')],[130,156,182])
    o+=br(222,'DCCH',[('SDCCH','↕ setup, SMS')],[212])
    return o.replace(T(230,216,'↕ setup, SMS',a='start',z=11.5),T(230,216,'↕ setup, SMS',a='start',z=11.5))+PL([(142,222),(152,222),(152,238),(162,238)],w=1.2)+B(162,227,60,22,'S / FACCH',f='var(--okf)',z=11)+T(230,242,'↕ slow / fast control',a='start',z=11.5)
@fig('dsss',185,'Spreading and despreading of a spectrum')
def _():
    o='';
    for k,(x,t) in enumerate(((6,'data'),(128,'in the air'),(250,'after despreading'))):
        o+=L(x,110,x+102,110,w=1.4)+L(x,110,x,20,w=1.4)
        if k!=1:o+=P(f'M{x+36} 110Q{x+51} -40 {x+66} 110Z',f='var(--fa)',c=ac,w=2)
        else:o+=P(f'M{x+4} 110Q{x+12} 88 {x+24} 86H{x+80}Q{x+92} 88 {x+100} 110Z',f='var(--fa)',c=ac,w=2)+L(x+2,78,x+102,78,c=bad,w=1.4,d='4 3')+T(x+52,70,'noise level',z=11.5,f=bad)
        o+=T(x+51,128,t,z=12.5,b=1)
    return o+T(118,150,'× code',b=1,f=ac)+A(96,158,142,158,c=ac)+T(240,150,'× same code',b=1,f=ac)+A(218,158,264,158,c=ac)+T(180,180,'wider by SF, lower by SF. Total energy is the same.',z=12,f=mu)
@fig('ovsf',190,'OVSF code tree to spreading factor 4')
def _():
    o='';n={1:[(8,95,'1')],2:[(86,48,'1 1'),(86,142,'1 −1')],4:[(196,24,'1 1 1 1'),(196,72,'1 1 −1 −1'),(196,118,'1 −1 1 −1'),(196,166,'1 −1 −1 1')]}
    o+=L(52,95,86,48)+L(52,95,86,142)+L(146,48,196,24)+L(146,48,196,72)+L(146,142,196,118)+L(146,142,196,166)
    for sf,l in n.items():
        w={1:44,2:60,4:100}[sf]
        for x,y,s in l:o+=B(x,y-14,w,28,s,f=['var(--fa)',fb,fc][[1,2,4].index(sf)])
    return o+T(30,188,'SF 1',z=12,b=1)+T(116,188,'SF 2',z=12,b=1)+T(330,28,'SF 4',z=12,b=1)+T(64,60,'(C, C)',z=11.5,a='end',f=mu)+T(64,140,'(C, −C)',z=11.5,a='end',f=mu)
@fig('umts',255,'UMTS architecture with interfaces')
def _():
    o=T(40,16,'UE',b=1)+T(150,16,'UTRAN',b=1)+T(290,16,'core network',b=1)+B(84,24,128,190,'',f='none',st=mu,d='5 4')+B(222,24,134,190,'',f='none',st=mu,d='5 4')
    o+=B(14,56,52,30,'USIM',f=fc)+B(14,140,52,34,'ME',f=fc)+L(40,86,40,140)+T(46,117,'Cu',a='start',b=1,f=bad)
    for y in(38,82,136,180):o+=B(92,y,50,26,'Node B',z=11.5)
    for y in(56,154):o+=B(164,y,42,32,'RNC',f=fb,b=1)
    o+=L(142,51,164,68)+L(142,95,164,78)+L(142,149,164,166)+L(142,193,164,176)+L(185,88,185,154)+T(190,125,'Iur',a='start',b=1,f=bad)+T(150,122,'Iub',b=1,f=bad)+P('M66 157L78 150L76 161L91 152',c=bad,w=1.8)+H(76,178,'Uu',b=1,f=bad)
    o+=B(232,46,48,30,'MSC',b=1)+B(302,46,48,30,'GMSC',z=12)+B(232,164,48,30,'SGSN',b=1,z=12.5)+B(302,164,48,30,'GGSN',z=12.5)+B(262,100,62,36,'HLR AuC\nEIR',f=fc,z=11)
    o+=L(280,61,302,61)+L(280,179,302,179)+L(256,76,280,100)+L(256,164,280,136)+L(206,68,232,62)+L(206,174,232,178)+H(220,54,'Iu',b=1,f=bad)+L(326,46,326,40,w=0)
    return o+PL([(326,194),(326,226)])+T(326,242,'Internet',z=12.5)+T(256,242,'top row: calls → PSTN',z=11.5,f=mu,a='middle').replace('x="256.0"','x="190.0"')
@fig('pc',150,'Inner and outer loop power control')
def _():
    o=B(6,40,66,50,'UE',b=1,z=15)+B(148,40,70,50,'Node B',b=1)+B(290,40,64,50,'RNC',f=fb,b=1,z=15)
    return o+A(146,54,74,54,c=ac)+T(110,46,'TPC bits',z=12,f=ac,b=1)+A(74,76,146,76)+T(110,92,'signal',z=12)+A(288,54,220,54,c=bad)+T(254,46,'SIR target',z=11.5,f=bad,b=1)+A(220,76,288,76)+T(254,92,'BLER',z=12)+L(20,114,204,114,c=ac,ar=2)+T(112,134,'inner loop, 1500 per second',z=12.5,b=1,f=ac)+L(218,114,340,114,c=bad,ar=2)+T(282,134,'outer loop, 10 ms',z=12.5,b=1,f=bad)
@fig('lte',225,'LTE architecture')
def _():
    o=B(4,24,146,176,'',f='none',st=mu,d='5 4')+T(77,16,'E-UTRAN',b=1)+B(160,24,196,176,'',f='none',st=mu,d='5 4')+T(258,16,'EPC (core)',b=1)
    o+=B(84,52,52,32,'eNB',b=1)+B(84,138,52,32,'eNB',b=1)+L(110,84,110,138)+T(116,115,'X2',a='start',b=1,f=bad)+B(12,96,42,30,'UE',f=fc)+P('M54 106L68 98L66 110L83 78',c=bad,w=1.8)+T(48,84,'LTE-Uu',z=11.5,f=bad,b=1)
    o+=B(178,46,54,34,'MME',f=fb,b=1)+B(286,46,54,34,'HSS',f=fc)+B(178,142,54,34,'S-GW',b=1)+B(286,142,54,34,'P-GW',b=1)
    o+=L(136,64,178,62,d='5 3')+H(156,54,'S1-MME',z=10.5,b=1,f=bad)+L(136,72,178,150,d='')+L(136,156,178,160)+H(157,182,'S1-U',z=11.5,b=1,f=bad)+L(232,63,286,63,d='5 3')+T(259,56,'S6a',z=12,b=1,f=bad)+L(205,80,205,142,d='5 3')+T(210,115,'S11',a='start',z=12,b=1,f=bad)+L(232,159,286,159)+T(259,152,'S5',z=12,b=1,f=bad)+L(136,150,178,74,d='5 3')
    return o+PL([(313,176),(313,206)])+T(300,219,'SGi: Internet',z=12,b=1)+T(110,219,'dashed = control, solid = user data',z=11.5,f=mu)
@fig('ofdm',185,'OFDM transmitter and receiver chain')
def _():
    o='';t=['modu-\nlator','S/P','IFFT','P/S','add\nCP','DAC'];r=['demod','P/S','FFT','S/P','remove\nCP','ADC']
    for y,n,d in((26,t,1),(116,r,0)):
        for k,s in enumerate(n):
            x=6+k*54;o+=B(x,y,44,42,s,f=hl if 'FFT' in s else fb if 'CP' in s else 'var(--fa)',z=12,b='FFT' in s)
            if k<5:o+=(A(x+45,y+21,x+53,y+21) if d else A(x+53,y+21,x+45,y+21))
    return o+T(6,18,'transmitter: bits in',a='start',z=12.5,b=1)+T(6,176,'receiver: bits out',a='start',z=12.5,b=1)+PL([(320,47),(340,47),(340,137),(324,137)],c=bad)+AH(340,137,321,137,c=bad)+T(334,96,'channel',a='end',z=12.5,b=1,f=bad)
@fig('grid',235,'LTE resource block of 12 subcarriers and 7 symbols')
def _():
    o='';s=15
    for r in range(12):
        for c in range(14):o+=f'<rect x="{66+c*s}" y="{14+r*s}" width="{s}" height="{s}" fill="{hl if (r,c)==(5,3) else "var(--fa)" if c<7 else "var(--card)"}" stroke="var(--mute)" stroke-width=".7"/>'
    o+=f'<rect x="66" y="14" width="{7*s}" height="{12*s}" fill="none" stroke="{bad}" stroke-width="2.6"/>'
    o+=L(58,14,58,194,ar=2,w=1.2)+T(52,92,'12 sub-',a='end',z=11)+T(52,106,'carriers',a='end',z=11)+T(52,122,'180 kHz',a='end',z=11,b=1)+L(66,204,171,204,ar=2,w=1.2)+T(118,220,'slot 0.5 ms = 7 symbols',z=11,b=1)+L(171,204,276,204,ar=2,w=1.2)+T(236,220,'next slot',z=11)
    return o+L(118,96,284,60,c='var(--ink)',w=1.2)+T(288,58,'1 RE',a='start',b=1,z=12.5)+T(288,74,'2, 4, 6 bits',a='start',z=11.5)+T(282,130,'red frame:',a='start',z=11.5)+T(282,146,'1 RB, 84 RE',a='start',z=11.5,b=1)
@fig('chain',250,'Blocks of a digital wireless transmitter and the channel')
def _():
    t=[('format',1),('source\nencode',0),('encrypt',0),('channel\nencode',0),('multi-\nplex',0),('pulse\nmodulate',1),('bandpass\nmodulate',1),('spread',0),('multiple\naccess',0),('transmit\n(XMT)',1)];o=''
    for k,(n,e) in enumerate(t):
        x,y=4+(k%5)*71,26+(k//5)*72;o+=B(x,y,62,46,n,f=fc if e else 'var(--card)',z=12,b=e)
        if k%5<4: o+=A(x+62,y+23,x+71,y+23)
    o+=PL([(319,72),(319,85),(35,85),(35,96)])+AH(35,86,35,98)+T(4,16,'information in',a='start',z=12.5,b=1)
    o+=PL([(319,144),(319,160)])+B(120,160,236,30,'channel: loss, noise, interference, fading',f=fb,z=11.5)+AH(319,148,319,160)+L(120,175,60,175)+A(60,175,60,206)+T(4,226,'receiver: the same blocks backwards, the essential ones are',a='start',z=12)+T(4,243,'receive, demodulate and sample, detect, format',a='start',z=12,b=1)
    return o
@fig('hotypes',236,'Four types of handoff by the network level')
def _():
    o='';X=(45,135,225,315)
    for k,x in enumerate(X): o+=hexa(x,70,30,'var(--fa)','cell '+str(k+1),z=12)+B(x-27,114,54,24,'BTS')+L(x,97,x,114)
    o+=P('M34 42C22 14 62 14 54 40',c=bad)+AH(58,26,54,42,c=bad)+T(44,12,'1 intra-cell',b=1,f=bad,z=11.5)
    for x,n in((45,'2 intra-BSS'),(135,'3 inter-BSS'),(225,'4 inter-MSC')): o+=P(f'M{x+22} 44Q{x+45} 24 {x+68} 44',c=bad)+AH(x+58,35,x+69,45,c=bad)+T(x+47,27,n,b=1,f=bad,z=11.5)
    o+=B(63,156,54,24,'BSC A',f=fb)+B(198,156,54,24,'BSC B',f=fb)+B(288,156,54,24,'BSC C',f=fb)+L(45,138,80,156)+L(135,138,100,156)+L(225,138,225,156)+L(315,138,315,156)
    return o+B(128,200,60,26,'MSC 1',b=1)+B(285,200,60,26,'MSC 2',b=1)+L(90,180,146,200)+L(225,180,172,200)+L(315,180,315,200)+L(188,213,285,213)
@fig('softho',222,'Soft handoff: T ADD, T DROP and the drop timer')
def _():
    o=A(36,168,354,168)+A(36,168,36,8);X=lambda t:40+300*t
    for y,n in((58,'T_ADD'),(116,'T_DROP')): o+=L(36,y,348,y,c=mu,w=1.2,d='5 4')+T(42,y-5,n,a='start',z=12,f=mu,b=1)
    o+=PL([(X(t/60),26+118*(t/60)**1.6) for t in range(61)],c=ac,w=2.6)+PL([(X(t/60),150-125*(t/60)**.8) for t in range(61)],c=ok,w=2.6)
    a,d,e=X(.682),X(.844),X(.96)
    for k,(x,y) in enumerate(((a,58),(d,116),(e,26+118*.96**1.6))): o+=L(x,y,x,176,c=bad,w=1.2,d='3 3')+C(x,y,9,f='var(--card)',st=bad,s='124'[k],z=12,b=1)
    o+=T((d+e)/2,163,'timer',z=11.5,f=bad,b=1)+T(70,20,'BS1',a='start',b=1,f=ac)+T(338,18,'BS2',a='end',b=1,f=ok)
    o+=T(36,200,'active set:',a='start',z=12,b=1)+T(160,200,'BS1',z=12.5,b=1,f=ac)+T((a+e)/2,200,'BS1 + BS2',z=12.5,b=1)+T(e+6,216,'BS2',z=12.5,b=1,f=ok)
    return o+L(a,186,a,206,c=mu,w=1.2)+L(e,186,e,206,c=mu,w=1.2)
@fig('fft4',230,'Signal flow graph of the 4-point FFT')
def _():
    y=(34,80,140,186);o=''
    for k,n in enumerate(('0','2','1','3')): o+=T(26,y[k]+5,f'x({n})',b=1)+C(50,y[k],3,f='var(--ink)')+L(50,y[k],108,y[k])
    for a,b in((0,1),(2,3)):
        o+=L(56,y[a],120,y[b],c=ac)+L(56,y[b],120,y[a],c=bad)
    for k in range(4): o+=C(126,y[k],11,f='var(--card)',s='+',b=1)+L(137,y[k],236,y[k])
    for k in(1,3): o+=H(106,y[k]+16,'−',b=1,f=bad,z=16)
    o+=B(150,y[2]-13,42,26,'× 1',f=hl,z=12)+B(150,y[3]-13,42,26,'× −j',f=hl,z=12.5,b=1)
    for a,b in((0,2),(1,3)): o+=L(200,y[a],250,y[b],c=ac)+L(200,y[b],250,y[a],c=bad)
    for k in range(4): o+=C(256,y[k],11,f='var(--card)',s='+',b=1)+A(267,y[k],300,y[k])+T(326,y[k]+5,f'X({k})',b=1)
    for k in(2,3): o+=H(238,y[k]+16,'−',b=1,f=bad,z=16)
    return o+T(180,222,'− means: subtract this line',z=12,f=bad)
OLD=json.load(open(__import__('pathlib').Path(__file__).parent/'figs_old.json'))
def get(n):
    if n.startswith('m:'): return OLD[n[2:]].replace('<svg ','<svg class="old" ')
    return F[n]
if __name__=='__main__':
    css=''':root{--ink:#17263b;--mute:#55657a;--c:#2f6fb0;--hl:#ffe066;--fa:#dbe8f5;--fb:#fdeccb;--fc:#dff0e2;--bad:#c02f1d;--ok:#1d7a45;--okf:#d8efdf;--badf:#fbdcd6;--warn:#b86e00;--card:#fff;--steel:#c9d1d8;--cu:#b9692c}body{margin:0;font-family:"Atkinson Hyperlegible Next",sans-serif;display:grid;grid-template-columns:repeat(4,370px);gap:10px;background:#fff}figure{margin:0;border:1px solid #ccc}'''
    open('/home/claude/rev/build/figs.html','w').write('<meta charset=utf-8><style>'+css+'</style>'+''.join(f'<figure id="{k}">{v}<figcaption>{k}</figcaption></figure>' for k,v in F.items()))
    print(len(F))
