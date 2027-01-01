import json,numpy as np,soundfile as sf
from scipy.signal import butter,sosfilt,resample_poly
T=json.load(open('tm.json'));R=48000;D=T['end'];N=int(D*R);rng=np.random.default_rng(3)
Q=T['q'][0]-.1;CD=T['cd'][1]-.15;AN=T['ans'][0]-.1;W1=T['w1'][0];N1=T['n1'][0];N2=T['n2'][0];RE=T['rem'][0];OU=T['out'][0]-.12
v,_=sf.read('voice.wav');v=resample_poly(v,2,1);vo=np.zeros(N);vo[:min(N,len(v))]=v[:N]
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
pad(0,2.5,Dm,500,.03);pad(2.3,3.5,Dm,600,.03);pad(5.6,3.6,Bb,750,.034);pad(Q,4.9,Gm,650,.03);pad(CD-1.6,AN-CD+1.6,A,900,.036)
pad(AN,W1-AN,F_,1900,.03);pad(W1-.1,2.8,Dm,800,.032);pad(W1+2.6,N1-W1-2.6,A,900,.032);pad(N1-.1,2.4,F_,1700,.027);pad(N1+2.2,RE-N1-2.2,C_,1700,.027);pad(RE-.1,1.8,Bb,1500,.03);pad(RE+1.6,OU-RE-1.6,C_,1800,.032);pad(OU,D-OU,F_,2400,.034)
b=.469;k=0;t=2.4
kick=np.sin(2*np.pi*(46*n(.3)+5*(1-np.exp(-n(.3)*30))))*np.exp(-n(.3)*12);hat=f(noise(.05),'high',8000)*np.exp(-n(.05)*80);clap=f(noise(.2),'band',[900,5000])*np.exp(-n(.2)*22)
while t<D-1.6:
    calm=Q<t<Q+4.6;stop=CD<t<AN+.3
    if not stop:
        add(mu,t,kick,.2 if calm else .36)
        if k%2 and not calm:add(mu,t,clap,.075)
        for s in range(4):add(mu,t+s*b/4,hat,.02+.02*(s==2),(-1)**s*.4)
        root=(73.4 if t<5.6 else 58.3 if t<Q else 49 if t<CD else 87.3 if t<W1 else 73.4 if t<N1 else 87.3 if t<RE else 65.4)
        for s in range(2):add(mu,t+s*b/2,f(saw(root,.2),'low',360)*np.exp(-n(.2)*9),.13)
    t+=b;k+=1
# effects
add(st,0,boom(),.62);add(st,.12,hit(),.3);add(st,.5,hit(),.3);add(st,.62,boom(1.1),.6);add(st,.75,riser(.72),.5)
add(st,1.28,whoosh(1.0),.75);add(st,1.45,boom(.9,38),.5)
for x in(1.5,1.95):add(st,x,heart(),.5)
add(st,2.33,hit(),.35)
for x in np.arange(2.6,5.5,.72):add(st,x,beep(980),.055,.3)
for x in np.arange(5.55,Q,.44):add(st,x,beep(1180),.075,.3)
for x in np.arange(6.6,Q,.66):add(st,x,beep(760,.2),.06,-.3);add(st,x+.22,beep(610,.2),.06,-.3)
for x in(5.6,6.5):add(st,x,hit(),.5);add(st,x,boom(.7),.34)
add(st,Q-.45,whoosh(.55),.4);add(st,Q+.05,hit(),.3);add(st,Q+.66,boom(1.2),.55)
for i in range(4):add(st,Q+.9+i*.42,whoosh(.32),.34,(-1)**i*.6);add(st,Q+1.2+i*.42,bell(440*2**([0,3,7,10][i]/12),.7),.055)
add(st,CD-1.7,whoosh(.5),.3);s3=(AN-CD)/3
for i in range(3):add(st,CD+i*s3,heart(),.85);add(st,CD+i*s3,beep([880,880,1175][i],.14),.15);add(st,CD+(i+.5)*s3,heart(),.5)
add(st,AN-2.3,riser(2.3),.62)
add(st,AN,boom(2,40,90),.85);add(st,AN+.3,hit(),.35)
for i,x in enumerate((523.25,659.25,784,1046.5,1318.5)):add(st,AN+.5+i*.06,bell(x),.07,(i-2)*.25)
add(st,AN+.28,f(noise(.08),'band',[1500,7000])*np.exp(-n(.08)*60),.5)
add(st,W1-.5,whoosh(.6),.5)
for i,x in enumerate((22.05,22.95,23.75,24.6,25.25)):add(st,x,pop(),.55,[-.5,.5,-.4,.4,0][i]);add(st,x,boom(.6,50),.26);add(st,x-.5,riser(.5),.14)
add(st,N1-.45,whoosh(.5),.38)
for i,x in enumerate((N1+.45,N2+.1,N2+1.35)):add(st,x-.1,whoosh(.3),.3);add(st,x+.1,bell([659.25,784,1046.5][i],1),.07)
add(st,RE-.5,whoosh(.5),.35);add(st,RE,hit(),.4);add(st,RE+.36,hit(),.4);add(st,RE+.72,boom(1.6,40,90),.75);add(st,RE+1.08,boom(1.2,48),.5)
add(st,OU-.6,riser(.6),.4);add(st,OU,boom(1.8,44),.5)
for i,x in enumerate((349.2,440,523.25,698.5,880,1046.5)):add(st,OU+.05+i*.07,bell(x,2),.06,(i-2.5)*.25)
# glue: duck under the voice
vo=f(vo,'high',85);env=np.sqrt(np.maximum(0,f(vo**2,'low',5)));dk=np.minimum(1,env/.07);mu*=(1-.5*dk)[:,None];st*=(1-.42*dk)[:,None]
fade=np.minimum(1,(D-np.arange(N)/R)/.7)[:,None];m=(mu*.95+st*.62)*fade+vo[:,None]*1.35
sf.write('mix.wav',np.tanh(m*1.3)/1.3,R);on=env>.05;rm=lambda x:20*np.log10(np.sqrt(np.mean(x**2)))
print('voice over bed dB',rm(vo[on]*1.35)-rm(((mu*.95+st*.62)[on]).mean(1)),'peak',abs(m).max())
