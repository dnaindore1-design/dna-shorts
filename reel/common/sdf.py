import numpy as np,base64,json
from scipy.ndimage import gaussian_filter as gfi
from skimage.measure import marching_cubes
def cap(P,a,b,ra,rb=None):
    a,b=np.array(a,float),np.array(b,float);rb=ra if rb is None else rb;pa=P-a;ba=b-a;h=np.clip((pa@ba)/(ba@ba),0,1);return np.linalg.norm(pa-h[...,None]*ba,axis=-1)-(ra+(rb-ra)*h)
def ell(P,c,r):r=np.array(r,float);q=(P-np.array(c,float));k0=np.linalg.norm(q/r,axis=-1);k1=np.linalg.norm(q/(r*r),axis=-1)+1e-9;return k0*(k0-1)/k1
def smin(a,b,k):h=np.clip(.5+.5*(b-a)/k,0,1);return b+(a-b)*h-k*h*(1-h)
def smax(a,b,k):return -smin(-a,-b,k)
def U(k,*d):
    o=d[0]
    for x in d[1:]:o=smin(o,x,k)
    return o
def grid(lo,hi,s):
    ax=[np.arange(l,h+s,s) for l,h in zip(lo,hi)];return np.stack(np.meshgrid(*ax,indexing='ij'),-1).astype(np.float32)
def mesh(f,lo,hi,s):
    G=grid(lo,hi,s);D=gfi(f(G),.9);v,t,n,_=marching_cubes(D,0,spacing=(s,)*3);v=v+np.array(lo);return v,t,None
M={}
def put(name,v,t):M[name]=dict(p=base64.b64encode(v.astype('<f4').tobytes()).decode(),i=base64.b64encode(t.astype('<u4').tobytes()).decode());print(name,len(v),len(t))
# gloved right hand closing the clamp (clamp at the origin)
def hand(P):
    F=None
    for y,l,r in((.50,1.0,.135),(.19,1.06,.142),(-.13,1.02,.136),(-.42,.9,.12)):
        f=U(.05,cap(P,(1.12,y*.95,-.34),(.42,y,-.50),r*1.12,r*1.04),cap(P,(.42,y,-.50),(-.28*l,y*.96,-.44),r*1.04,r),cap(P,(-.28*l,y*.96,-.44),(-.40*l,y*.9,-.06),r,r*.86));f=smin(f,ell(P,(.42,y,-.50),(r*1.1,)*3),.04)
        F=f if F is None else smin(F,f,.035)
    palm=U(.2,cap(P,(1.12,.44,-.28),(1.9,.24,-.1),.24,.27),cap(P,(1.12,.14,-.3),(1.9,.04,-.1),.25,.3),cap(P,(1.12,-.16,-.28),(1.9,-.12,-.1),.24,.29),cap(P,(1.14,-.4,-.26),(1.9,-.24,-.08),.2,.26))
    th=U(.07,cap(P,(1.62,.16,.06),(.98,.38,.44),.25,.18),cap(P,(.98,.38,.44),(.46,.36,.56),.175,.155),cap(P,(.46,.36,.56),(.10,.26,.47),.155,.125))
    w=cap(P,(1.85,-.02,-.06),(3.1,-.5,-.05),.37,.40);h=U(.2,smin(F,palm,.13),th);h=smin(h,w,.22)
    h-= .008*np.sin(P[...,0]*16+P[...,1]*7)*np.exp(-((P[...,0]-2.1)**2)/.25)
    cuff=np.maximum(np.abs(cap(P,(2.6,-.31,-.05),(3.05,-.48,-.05),.46,.5))-.02,-(P[...,0]-2.62));cuff=np.maximum(cuff,P[...,0]-3.02);return smin(h,cuff,.03)
v,t,_=mesh(hand,(-.75,-.85,-.95),(3.1,.95,.95),.019);put('hand',v,t)
def sleeve(P):return np.maximum(cap(P,(2.9,-.42,-.05),(5.2,-1.35,-.1),.56,.72),-(P[...,0]-2.95))+.02*np.sin(P[...,0]*9+P[...,1]*5+np.sin(P[...,2]*4))
v,t,_=mesh(sleeve,(2.7,-2.4,-1.1),(5.3,.6,1.1),.05);put('sleeve',v,t)
# patient half sitting in bed: head away from the camera (-z), feet to +z
H=np.array([.04,1.80,-1.80])
def head(P):
    Q=P-H;c,s=np.cos(.22),np.sin(.22);y=Q[...,1]*c-Q[...,2]*s;z=Q[...,1]*s+Q[...,2]*c;a=.16;x=Q[...,0]*np.cos(a)-z*np.sin(a);z=Q[...,0]*np.sin(a)+z*np.cos(a);return np.stack([x,y,z],-1)
def skin(P):
    q=head(P);d=ell(q,(0,.05,-.02),(.305,.37,.35));d=smin(d,ell(q,(0,-.19,.08),(.215,.23,.235)),.12)
    d=smin(d,cap(q,(0,.06,.315),(0,-.07,.385),.032,.05),.05);d=smin(d,ell(q,(0,-.085,.35),(.066,.04,.05)),.03)
    for s in(-1,1):
        d=smin(d,cap(q,(s*.05,.115,.315),(s*.17,.11,.255),.032,.026),.05);d=smax(d,-ell(q,(s*.11,.045,.345),(.07,.045,.06)),.05);d=smin(d,ell(q,(s*.11,.04,.268),(.062,.046,.05)),.018);d=smin(d,ell(q,(s*.15,-.06,.215),(.075,.07,.07)),.08);d=smin(d,ell(q,(s*.305,.0,-.02),(.035,.09,.055)),.03)
    d=smin(d,cap(q,(-.06,-.2,.29),(.06,-.2,.29),.028),.03);d=smin(d,ell(q,(0,-.33,.235),(.085,.06,.06)),.07)
    d=smin(d,cap(P,(.03,1.62,-1.86),(0,1.32,-1.62),.17,.2),.10);d=smin(d,cap(P,(-.42,1.28,-1.5),(.42,1.28,-1.5),.15),.14)
    for s in(-1,1):
        e=(s*.93,.66,-.42);w=(s*.66,.72,.58);d=smin(d,cap(P,(s*.84,.86,-.82),e,.15,.125),.05);d=smin(d,cap(P,e,w,.125,.078),.05)
        p=U(.06,cap(P,w,(s*.56,.74,.84),.085,.10));
        for k,(dx,l) in enumerate(((-.085,.25),(-.03,.30),(.028,.285),(.08,.22))):p=smin(p,cap(P,(s*.56+dx,.75,.88),(s*.53+dx*1.25,.69,.90+l),.036,.028),.028)
        p=smin(p,cap(P,(s*.47,.74,.72),(s*.36,.72,.93),.04,.03),.04);d=smin(d,p,.05)
    return d
v,t,_=mesh(skin,(-1.25,.4,-2.4),(1.25,2.55,1.35),.0185);put('skin',v,t)
def hair(P):
    q=head(P);d=ell(q,(0,.085,-.055),(.335,.385,.365))-.006*np.sin(q[...,0]*60+np.sin(q[...,1]*22)*2);cut=q[...,2]*.9-.17+ (-.55)*(q[...,1]-.20)+.02*np.sin(q[...,0]*34);d=smax(d,cut,.03);return smax(d,-(q[...,1]+.17),.03)
v,t,_=mesh(hair,(-.6,1.5,-2.5),(.7,2.6,-1.2),.012);put('hair',v,t)
def gown(P):
    d=U(.16,cap(P,(-.33,1.17,-1.42),(.33,1.17,-1.42),.27),cap(P,(0,1.0,-1.2),(0,.5,.1),.46,.44),cap(P,(-.2,.98,-1.15),(.2,.98,-1.15),.40))
    for s in(-1,1):d=smin(d,cap(P,(s*.56,1.16,-1.38),(s*.86,.80,-.74),.215,.235),.09)
    d+=.016*np.sin(P[...,0]*7+np.sin(P[...,2]*5+P[...,1]*3)*1.6)+.010*np.sin(P[...,2]*13+P[...,0]*5)
    neck=ell(P,(0,1.5,-1.42),(.25,.26,.27));return smax(d,-neck,.03)
v,t,_=mesh(gown,(-1.3,0,-2.0),(1.3,1.7,.8),.026);put('gown',v,t)
def brow(P):
    q=head(P);d=None
    for s in(-1,1):
        for a,b,ra,rb in(((.052,.135,.338),(.115,.158,.318),.010,.013),((.115,.158,.318),(.185,.135,.262),.013,.005)):
            x=cap(q,(s*a[0],a[1],a[2]),(s*b[0],b[1],b[2]),ra,rb);d=x if d is None else smin(d,x,.01)
        for a,b in(((.058,.024,.306),(.11,.008,.322)),((.11,.008,.322),(.166,.026,.290))):d=np.minimum(d,cap(q,(s*a[0],a[1],a[2]),(s*b[0],b[1],b[2]),.0065))
    return d
v,t,_=mesh(brow,(-.3,1.6,-1.8),(.4,2.15,-1.3),.0055);put('brow',v,t)
def strap(P):
    q=head(P);return U(.01,*[cap(q,a,b,.011) for s in(-1,1) for a,b in(((s*.165,-.11,.26),(s*.262,-.085,.165)),((s*.262,-.085,.165),(s*.322,-.03,-.02)))])
v,t,_=mesh(strap,(-.45,1.4,-2.0),(.5,2.1,-1.3),.008);put('strap',v,t)
def mask(P):
    q=head(P);o=U(.06,ell(q,(0,-.13,.33),(.175,.185,.17)),ell(q,(0,.0,.35),(.10,.12,.115)));return np.maximum(np.abs(o)-.011,-(q[...,2]-.235))
v,t,_=mesh(mask,(-.3,1.4,-1.9),(.45,2.3,-1.1),.0105);put('mask',v,t)
c=np.array([0,-.14,.50]);import itertools
# mask tube start in world space (approximate search)
G=grid((-.3,1.4,-1.9),(.45,2.3,-1.0),.02);print('mask tip',G.reshape(-1,3)[np.argmin(np.linalg.norm(head(G).reshape(-1,3)-c,axis=1))])
# blanket: a cloth over the legs and belly
X,Z=np.meshgrid(np.linspace(-1.75,1.75,220),np.linspace(-.35,3.7,260),indexing='ij');P=np.zeros(X.shape);
leg=lambda cx:np.sqrt(np.maximum(0,(.30-.02*Z)**2-(X-cx-.03*Z)**2))*(Z<3.35)
body=np.maximum.reduce([leg(-.27),leg(.25),np.sqrt(np.maximum(0,.56**2-X**2))*np.clip((1.1-Z)/1.0,0,1)*.9]);feet=np.maximum(np.exp(-((X+.33)**2+(Z-3.05)**2)/.03),np.exp(-((X-.33)**2+(Z-3.05)**2)/.03))*.42
from scipy.ndimage import gaussian_filter as gf
Y=gf(np.maximum(body*.95,feet),(6.5,5.5))+.12;Y+=.022*np.sin(X*9+np.sin(Z*2.2)*2.2)+.018*np.sin(Z*6+X*5+np.sin(X*6))+.012*np.sin(X*17-Z*8)+.007*np.sin(X*31+np.sin(Z*9)*2)+.006*np.sin(Z*27+np.sin(X*11)*2.4);Y+=.16*np.exp(-((Z+.28)/.1)**2)*.6
e=np.clip((abs(X)-1.28)/.47,0,1);Y=Y*(1-e**2)-1.05*e**1.3;Xx=np.sign(X)*np.minimum(abs(X),1.34+.05*np.sin(Z*6)*e);e2=np.clip((Z-3.4)/.3,0,1);Y=Y*(1-e2)-.9*e2;Zz=np.minimum(Z,3.45+.03*np.sin(X*8))
v=np.stack([Xx,Y,Zz],-1).reshape(-1,3);a,b=X.shape;I=np.arange(a*b).reshape(a,b);q=np.stack([I[:-1,:-1],I[:-1,1:],I[1:,:-1],I[1:,:-1],I[:-1,1:],I[1:,1:]],-1).reshape(-1,3);put('blanket',v,q)
open('mesh.js','w').write('export default '+json.dumps(M))
