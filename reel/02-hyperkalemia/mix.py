import json,numpy as np,soundfile as sf
from scipy.signal import butter,sosfilt,resample_poly
T=json.load(open('tm.json'));R=48000;D=T['end'];N=int(D*R);rng=np.random.default_rng(3)
Q=T['q'][0]-.1;CD=T['cd'][1]-.15;AN=T['ans'][0]-.1;ST=T['ans2'][0]-.05;W0=T['w1'][0]-.1;BG=T['w1'][0]+(T['w1'][1]-T['w1'][0])*.38;W1=T['w2'][0]-.1;S1=T['s1'][0]-.1;SH=T['s1'][0]+(T['s1'][1]-T['s1'][0])*.6;S2=T['s2'][0]-.05;N1=T['n1'][0];N2=T['n2'][0];RE=T['rem'][0];OU=T['out'][0]-.12
f0=lambda x:np.tanh((x+.35*sosfilt(butter(2,[110,260],'band',fs=R,output='sos'),x)+.3*sosfilt(butter(2,[2800,7000],'band',fs=R,output='sos'),x))*1.5)/1.5
v,_=sf.read('voice.wav');v=resample_poly(v,2,1);vo=np.zeros(N);v=f0(v);vo[:min(N,len(v))]=v[:N]
f=lambda x,t,a:sosfilt(butter(2,a,t,fs=R,output='sos'),x);n=lambda l:np.arange(int(R*l))/R
st=np.zeros((N,2));mu=np.zeros((N,2))
def add(b,at,x,g=1,pan=0):
    k=int(at*R)
    if k<0:x=x[-k:];k=0
    x=x[:max(0,N-k)];b[k:k+len(x),0]+=x*g*(1-max(0,pan));b[k:k+len(x),1]+=x*g*(1+min(0,pan))
noise=lambda l:rng.normal(size=int(R*l))
def boom(l=1.6,a=42,g=70):q=n(l);return np.tanh(2.2*np.sin(2*np.pi*(a*q+g*(1-np.exp(-q*16))/16))*np.exp(-q*3/l*1.4))+f(noise(l),'low',240)*np.exp(-q*14)*1.3
def hit(l=.5):q=n(l);return f(noise(l),'band',[500,5000])*np.exp(-q*22)*.6+np.sin(2*np.pi*(60*q+5*(1-np.exp(-q*40))))*np.exp(-q*12)
def whoosh(l=.6,lo=250,hi=6500):q=n(l);u=q/l;x=noise(l);return (f(x,'band',[lo,1400])*(1-u)+f(x,'band',[1400,hi])*u)*np.sin(np.pi*u**1.5)**2
def riser(l):q=n(l);u=q/l;ph=2*np.pi*np.cumsum(110*2**(u*2.3))/R;return (f(np.sign(np.sin(ph))+np.sign(np.sin(ph*1.008)),'low',2600)*.16+f(noise(l),'band',[900,9000])*.35)*u**2.4
def heart(g=1):q=n(.22);a=np.sin(2*np.pi*(46*q+1.1*(1-np.exp(-q*40))))*np.exp(-q*17);o=np.zeros(int(R*.5));o[:len(a)]+=a;k=int(.2*R);o[k:k+len(a)]+=a*.62;return np.tanh(o*1.7)
beep=lambda fr,l=.11:np.sin(2*np.pi*fr*n(l))*np.minimum(1,n(l)*300)*np.minimum(1,(l-n(l))*200)
def pop():q=n(.45);return f(noise(.45),'band',[180,2600])*np.exp(-q*17)*1.2+np.sin(2*np.pi*(180*q-150*q*q))*np.exp(-q*15)*.9
bell=lambda fr,l=1.6:sum(np.sin(2*np.pi*fr*m*n(l))*np.exp(-n(l)*(2.6+m))/m for m in(1,2,3.01))
saw=lambda fr,l:sum(np.sin(2*np.pi*fr*h*n(l)+h)/h for h in range(1,10))
# dark pad and pulse bass
def pad(at,l,ch,cut,g):
    q=n(l);e=np.minimum(1,q/.35)*np.minimum(1,(l-q)/.4)
    for p,d in((-.6,.997),(.6,1.004)):add(mu,at,f(sum(saw(c*d,l) for c in ch),'low',cut)*e,g,p)
Dm=[73.4,146.8,174.6,220];Bb=[58.3,116.5,174.6,233.1];Gm=[49,98,146.8,233.1];A=[55,110,164.8,207.7];F_=[87.3,174.6,220,261.6];C_=[65.4,130.8,196,261.6]
pad(0,S1+.1,Dm,500,.03);pad(S1-.1,S2-S1+.1,Dm,600,.03);pad(S2,Q-S2+.1,Bb,750,.034);pad(Q,CD-1.6-Q,Gm,650,.03);pad(CD-1.7,AN-CD+1.8,A,900,.036)
pad(AN,ST-AN+.1,F_,1300,.026);pad(ST,W0-ST,F_,1900,.03);pad(W0-.1,BG-W0+.1,Gm,700,.03);pad(BG,W1-BG,A,800,.034);pad(W1-.1,2.9,Dm,800,.032);pad(W1+2.7,N1-W1-2.7,A,900,.032);pad(N1-.1,2.5,F_,1700,.027);pad(N1+2.3,RE-N1-2.3,C_,1700,.027);pad(RE-.1,1.8,Bb,1500,.03);pad(RE+1.6,OU-RE-1.6,C_,1800,.032);pad(OU,D-OU,F_,2400,.034)
b=.469;k=0;t=S1
kick=np.sin(2*np.pi*(46*n(.3)+5*(1-np.exp(-n(.3)*30))))*np.exp(-n(.3)*12);hat=f(noise(.05),'high',8000)*np.exp(-n(.05)*80);clap=f(noise(.2),'band',[900,5000])*np.exp(-n(.2)*22)
while t<D-1.6:
    calm=Q<t<Q+4.6;stop=CD<t<ST+.3
    if not stop:
        add(mu,t,kick,.2 if calm else .36)
        if k%2 and not calm:add(mu,t,clap,.075)
        for s in range(4):add(mu,t+s*b/4,hat,.02+.02*(s==2),(-1)**s*.4)
        root=(73.4 if t<S2 else 58.3 if t<Q else 49 if t<CD else 87.3 if t<W1 else 73.4 if t<N1 else 87.3 if t<RE else 65.4)
        for s in range(2):add(mu,t+s*b/2,f(saw(root,.2),'low',360)*np.exp(-n(.2)*9),.13)
    t+=b;k+=1
# effects
add(st,0,boom(),.62);add(st,.3,hit(),.3);add(st,.5,boom(1.1),.6);add(st,.7,hit(),.3);add(st,.9,riser(.8),.5)
add(st,1.5,whoosh(1.0),.75);add(st,1.7,boom(.9,38),.5)
for x in(1.75,2.2):add(st,x,heart(),.5)
add(st,S1,hit(),.35)
for x in np.arange(S1+.2,SH,.72):add(st,x,beep(980),.055,.3)
add(st,SH-.3,whoosh(.4),.35);add(st,SH,boom(1),.4)
q=n(S2-SH);add(st,SH,f(rng.normal(size=len(q)),'band',[1800,5200])*(.5+.5*np.sign(np.sin(2*np.pi*12*q)))*np.minimum(1,q*6),0);add(st,SH+.1,heart(),.6);add(st,SH+.75,heart(),.6)
for x in np.arange(S2,Q,.95):add(st,x,beep(1180),.075,.3)
for x in np.arange(S2+.9,Q,.66):add(st,x,beep(760,.2),.06,-.3);add(st,x+.22,beep(610,.2),.06,-.3)
for x in(S2+.15,S2+2.0):add(st,x,hit(),.5);add(st,x,boom(.7),.34)
add(st,Q-.45,whoosh(.55),.4);add(st,Q+.05,hit(),.3);add(st,Q+.66,boom(1.2),.55)
for i in range(4):add(st,Q+.45+i*.3,whoosh(.32),.34,(-1)**i*.6);add(st,Q+.75+i*.3,bell(440*2**([0,3,7,10][i]/12),.7),.055)
add(st,CD-1.7,whoosh(.5),.3);s3=(AN-CD)/3
for i in range(3):add(st,CD+i*s3,heart(),.85);add(st,CD+i*s3,beep([880,880,1175][i],.14),.15);add(st,CD+(i+.5)*s3,heart(),.5)
add(st,AN-2.3,riser(2.3),.62)
add(st,AN,boom(1,50),.6);add(st,AN+.1,whoosh(.7),.45)
for i,x in enumerate((659.25,987.8,1318.5)):add(st,AN+.05+i*.07,bell(x),.08,(i-1)*.3)
add(st,ST,boom(2,40,90),.85);add(st,ST+.3,hit(),.35)
for i,x in enumerate((523.25,659.25,784,1046.5,1318.5)):add(st,ST+.8+i*.06,bell(x),.07,(i-2)*.25)
add(st,ST-.1,whoosh(.45),.4);add(st,ST+.72,boom(.5,70),.35);add(st,ST+.7,f(noise(.08),'band',[1500,7000])*np.exp(-n(.08)*60),.5)
add(st,W0-.4,whoosh(.5),.4);add(st,W0+.47,boom(1),.4);add(st,BG-.35,riser(.35),.3);add(st,BG,hit(),.45);add(st,BG+.6,boom(1.6,40,80),.75);add(st,W1-.5,whoosh(.6),.5)
for i in range(20):x=W1+1.2+i/20*(N1-W1-1.6);add(st,x,bell(880*2**([0,3,5,7,10][i%5]/12),.5),.035,(-1)**i*.5);add(st,x,pop(),.06,(-1)**i*.4)
add(st,ST+.3,riser(1.3),.25)
for i,x in enumerate((1046.5,1318.5,1568,2093)):add(st,ST+1.2+i*.08,bell(x,1.8),.05,(i-1.5)*.3)
for x in np.arange(0,1.7,.75):add(st,x,heart(),.9)
add(st,N1-.45,whoosh(.5),.38)
for i,x in enumerate((N1+.6,N2+.1,N2+1.25)):add(st,x-.1,whoosh(.3),.3);add(st,x+.1,bell([659.25,784,1046.5][i],1),.07)
add(st,RE-.5,whoosh(.5),.35);add(st,RE,hit(),.4);add(st,RE+.3,hit(),.4);add(st,RE+.68,boom(1.6,40,90),.75);add(st,RE+.98,boom(1.2,48),.5)
add(st,OU-.6,riser(.6),.4);add(st,OU,boom(1.8,44),.5)
for i,x in enumerate((349.2,440,523.25,698.5,880,1046.5)):add(st,OU+.05+i*.07,bell(x,2),.06,(i-2.5)*.25)
# glue: duck under the voice
vo=f(vo,'high',85);env=np.sqrt(np.maximum(0,f(vo**2,'low',5)));dk=np.minimum(1,env/.07);mu*=(1-.5*dk)[:,None];st*=(1-.42*dk)[:,None]
fade=np.minimum(1,(D-np.arange(N)/R)/.7)[:,None];m=(mu*.95+st*.62)*fade+vo[:,None]*1.35
sf.write('mix.wav',np.tanh(m*1.3)/1.3,R);on=env>.05;rm=lambda x:20*np.log10(np.sqrt(np.mean(x**2)))
print('voice over bed dB',rm(vo[on]*1.35)-rm(((mu*.95+st*.62)[on]).mean(1)),'peak',abs(m).max())
