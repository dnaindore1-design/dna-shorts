import sys,json,os,subprocess,wave,numpy as np
from PIL import Image,ImageDraw,ImageFont,ImageFilter
W,H,FPS=1080,1920,30
HERE=os.path.dirname(os.path.abspath(__file__));S=json.load(open(sys.argv[1]));mode=sys.argv[2];times=[float(x) for x in sys.argv[3:]]
P='/usr/share/fonts/truetype/google-fonts/Poppins-%s.ttf'
F=lambda s,w='Bold':ImageFont.truetype(P%w,s)
INK=(30,22,74);WH=(255,255,255);RED=(214,24,72);YEL=(255,209,64);GR=(16,128,76)
OC=[((37,99,235),(29,64,175)),((147,51,234),(98,24,170)),((214,82,12),(166,52,8)),((219,39,119),(160,20,82))]
def grad(w,h,cs,ang=0):
    y,x=np.mgrid[0:h,0:w].astype(float);t=(x/w*np.cos(ang)+y/h*np.sin(ang));t=(t-t.min())/(t.max()-t.min()+1e-9)
    p=np.linspace(0,1,len(cs));return Image.fromarray(np.dstack([np.interp(t,p,[c[k] for c in cs]) for k in range(3)]).astype('uint8')).convert('RGBA')
def mask(w,h,r):
    m=Image.new('L',(w*2,h*2),0);ImageDraw.Draw(m).rounded_rectangle((0,0,w*2-1,h*2-1),r*2,fill=255);return m.resize((w,h),Image.LANCZOS)
def L():
    i=Image.new('RGBA',(W,H),(0,0,0,0));return i
def box(im,x0,y0,x1,y1,r,fill,border=None,bw=0,shadow=True):
    w,h=x1-x0,y1-y0
    if shadow:
        s=L();s.paste((10,5,40,110),(x0,y0+10),mask(w,h,r));im.alpha_composite(s.filter(ImageFilter.GaussianBlur(10)))
    if border:
        g=border if isinstance(border,Image.Image) else Image.new('RGBA',(w,h),border+(255,))
        im.paste(g.resize((w,h)),(x0,y0),mask(w,h,r));x0+=bw;y0+=bw;w-=2*bw;h-=2*bw;r=max(4,r-bw)
    g=fill.resize((w,h)) if isinstance(fill,Image.Image) else Image.new('RGBA',(w,h),fill+(255,))
    im.paste(g,(x0,y0),mask(w,h,r))
def wrap(t,f,w):
    out=[];l=[]
    for x in t.split():
        if l and f.getlength(' '.join(l+[x]).replace('*',''))>w:out.append(l);l=[x]
        else:l.append(x)
    return out+[l]
def text(d,x,y,t,f,c,w,lh,center=False):
    for l in wrap(t,f,w):
        X=x+(w-f.getlength(' '.join(l).replace('*','')))/2 if center else x
        for a in l:
            d.text((X,y),a.replace('*',''),font=f,fill=RED if '*' in a else c);X+=f.getlength(a.replace('*','')+' ')
        y+=lh
    return y
RAIN=[(255,94,98),(255,170,50),(255,221,80),(60,210,140),(60,170,255),(170,100,255),(255,90,170)]
X0,X1=70,1010
def base(ribbon):
    i=grad(W,H,[(76,29,149),(37,58,170),(8,112,145)],1.1)
    d=L();q=ImageDraw.Draw(d)
    for x,y,r,a in ((980,250,210,26),(90,800,170,22),(1000,1180,240,20),(180,1720,230,24),(860,1760,150,20)):q.ellipse((x-r,y-r,x+r,y+r),fill=(255,255,255,a))
    for x,y in ((960,1650),(140,1610),(930,1830)):
        q.rounded_rectangle((x-9,y-30,x+9,y+30),6,fill=(255,255,255,70));q.rounded_rectangle((x-30,y-9,x+30,y+9),6,fill=(255,255,255,70))
    i.alpha_composite(d)
    fr=grad(W,H,RAIN,.95);m=mask(W-48,H-48,56);inn=mask(W-84,H-84,40)
    M=Image.new('L',(W,H),0);M.paste(m,(24,24));M2=Image.new('L',(W,H),0);M2.paste(inn,(42,42))
    i.paste(fr,(0,0),Image.fromarray(np.clip(np.array(M).astype(int)-np.array(M2),0,255).astype('uint8')))
    box(i,X0,78,X1,262,40,WH)
    lg=Image.open(HERE+'/logo.png').convert('RGBA').resize((164,164),Image.LANCZOS);i.alpha_composite(lg,(84,88))
    d=ImageDraw.Draw(i);d.text((268,106),'Drishti Nursing Academy',font=F(49),fill=INK);d.text((268,176),'Indore',font=F(40,'Medium'),fill=(190,40,100))
    box(i,X0,286,X1,370,42,grad(940,84,[(255,221,80),(255,160,40)]))
    d=ImageDraw.Draw(i);d.text((104,328),ribbon,font=F(40),fill=INK,anchor='lm')
    f=F(32);w=int(f.getlength(S['topic']));d.rounded_rectangle((X1-w-54,298,X1-12,358),30,fill=INK);d.text((X1-33,328),S['topic'],font=f,fill=WH,anchor='rm')
    box(i,X0,1436,X1,1582,30,WH,grad(940,146,RAIN),7);d=ImageDraw.Draw(i)
    d.text((540,1467),'101, 102 First Floor, G, Sachanand Complex,',font=F(31),fill=INK,anchor='mm')
    d.text((540,1507),'Vijay Nagar Square, Indore',font=F(31),fill=INK,anchor='mm')
    d.text((540,1550),'Contact: 7000921956',font=F(35),fill=RED,anchor='mm');return i
def qcard():
    i=L();box(i,X0,394,X1,852,36,WH,grad(940,458,[(255,94,98),(255,190,60),(60,190,255),(170,100,255)],.8),9)
    d=ImageDraw.Draw(i);f=F(47);n=len(wrap(S['q'],f,860));lh=66
    assert n<=6,n;text(d,110,394+(458-n*lh)//2,S['q'],f,INK,860,lh);return i
def opt(k,st=0):
    x=X0+(k%2)*480;y=876+(k//2)*212;w,h=460,194;i=L()
    a,b=OC[k];
    if st==1:a,b=(22,163,90),(8,100,60)
    if st==2:a,b=(92,92,128),(66,66,100)
    box(i,x,y,x+w,y+h,34,grad(w,h,[a,b],.8),YEL if st==1 else WH,8 if st==1 else 5,shadow=st!=2)
    d=ImageDraw.Draw(i);c=WH if st<2 else (205,205,222)
    d.ellipse((x+22,y+55,x+106,y+139),fill=WH if st<2 else (190,190,210))
    d.text((x+64,y+97),'ABCD'[k],font=F(50),fill=b,anchor='mm')
    f=F(36);ls=wrap(S['o'][k],f,w-148);assert len(ls)<=3;yy=y+97-len(ls)*24
    text(d,x+126,yy-2,S['o'][k],f,c,w-148,48);return i
def cta():
    i=L();box(i,X0,1306,X1,1420,34,grad(940,114,[(255,221,80),(255,160,40)]))
    d=ImageDraw.Draw(i);d.text((540,1342),'Comment your answer: A, B, C or D',font=F(42),fill=INK,anchor='mm')
    d.text((540,1392),'Answer and rationale tomorrow',font=F(35),fill=(150,20,60),anchor='mm');return i
def head(t):
    i=L();d=ImageDraw.Draw(i);d.text((540,430),t,font=F(58),fill=YEL,anchor='mm');return i
def block(y,h,hd,body,col,badge):
    i=L();box(i,X0,y,X1,y+h,30,WH,col,6);d=ImageDraw.Draw(i)
    d.ellipse((94,y+h//2-42,178,y+h//2+42),fill=col);d.text((136,y+h//2),badge,font=F(46),fill=WH,anchor='mm')
    n=len(wrap(body,F(36,'Medium'),770));yy=y+(h-(56+n*47))//2-2
    d.text((206,yy),hd,font=F(40),fill=col);e=text(d,206,yy+56,body,F(36,'Medium'),INK,770,47);assert e<=y+h-2,(hd,e,y+h);return i
def rem():
    i=L();box(i,X0,1040,X1,1414,34,grad(940,374,[(255,221,80),(255,160,40)]),WH,6);d=ImageDraw.Draw(i)
    d.text((540,1092),'Remember',font=F(48),fill=(150,20,60),anchor='mm')
    n=len(wrap(S['rem'],F(40),850));assert n<=5;text(d,115,1130+(270-n*54)//2,S['rem'],F(40),INK,850,54,True);return i

sys.path.insert(0,HERE);os.makedirs('out',exist_ok=True);os.chdir('out')
import re,hashlib,soundfile as sf
R=24000
SID=int(os.environ.get('SID','31'));SP=float(os.environ.get('SP','1.04'))
from num2words import num2words
LT=dict(A='ay',B='bee',C='see',D='dee')
def norm(t):
    t=t.replace('*','')
    for a,b in (('/min',' per minute'),('mL/hour','millilitres per hour')):t=t.replace(a,b)
    t=re.sub(r'\bIV\b','aivee',t);t=re.sub(r'\bIM\b','aiem',t);t=re.sub(r'\b1 g\b','one gram',t);t=re.sub(r'\bOption ([ABCD])\b',lambda m:'Option '+LT[m[1]],t)
    t=re.sub(r'\d+(\.\d+)?',lambda m:num2words(float(m[0]) if '.' in m[0] else int(m[0])),t);t=t.replace('-',' ')
    assert not re.search(r'[^A-Za-z\s.,!?;:\']',t),t
    return t
_say=None
def voice(t):
    global _say
    t=norm(t);f='i_'+hashlib.md5((t+str((SID,SP))).encode()).hexdigest()[:12]+'.wav'
    if not os.path.exists(f):
        if _say is None:
            import voice as _v;_say=_v.say
        _say(t,f,SID,SP)
    x,_=sf.read(f);k=np.where(np.abs(x)>.008)[0];return x[max(0,k[0]-600):k[-1]+2400]
V=[]
def speak(at,t):
    x=voice(t);V.append((at,x));return at+len(x)/R
def hook(big,small):
    i=L();box(i,X0,394,X1,1414,40,grad(940,1020,[(49,16,110),(24,40,120)],1.2),YEL,8);d=ImageDraw.Draw(i)
    text(d,110,430,big,F(72),YEL,860,90,True)
    if not S.get('vital'):
        d.text((540,1350),small,font=F(44),fill=WH,anchor='mm');return i
    # IV bag and stand
    d.rounded_rectangle((226,690,240,1290),7,fill=(190,200,230));d.rounded_rectangle((150,1282,316,1300),9,fill=(190,200,230));d.line([(233,694),(330,694),(330,730)],fill=(190,200,230),width=12)
    d.rounded_rectangle((262,730,400,960),30,fill=(225,242,255),outline=WH,width=6);d.rounded_rectangle((270,810,392,952),24,fill=(110,190,255))
    d.rounded_rectangle((276,836,386,900),10,fill=WH);d.text((331,868),S.get('bag','IV'),font=F(27),fill=INK,anchor='mm')
    d.rectangle((324,960,338,1000),fill=WH);d.rounded_rectangle((302,1000,360,1110),16,outline=WH,width=5);d.line([(331,1110),(331,1210),(420,1250),(1000,1250)],fill=(110,190,255),width=8,joint='curve')
    d.rounded_rectangle((470,720,960,1130),34,fill=(12,18,48),outline=WH,width=8);d.rectangle((690,1130,740,1180),fill=WH);d.rounded_rectangle((620,1176,810,1196),10,fill=WH)
    d.text((540,1350),small,font=F(44),fill=WH,anchor='mm');return i
def hookfx(im,t):
    d=ImageDraw.Draw(im)
    if not S.get('vital'):
        z=int(14*np.sin(t*6));r=250+z;d.ellipse((540-r,960-r,540+r,960+r),outline=(255,94,140),width=14);r=205;d.ellipse((540-r,960-r,540+r,960+r),fill=YEL)
        d.text((540,968),'?',font=F(300+z),fill=INK,anchor='mm');return
    u=(t*1.3)%1;y=1012+int(80*u*u);d.ellipse((325,y,337,y+16),fill=(110,190,255));d.rectangle((308,1092,354,1104),fill=(110,190,255))
    xs=np.arange(500,930,3);w=(xs%180)/180.;yy=np.zeros(len(xs))
    for c,s,a in ((.2,.03,-8),(.36,.012,8),(.40,.015,-70),(.445,.013,24),(.66,.045,-14)):yy+=a*np.exp(-((w-c)/s)**2)
    n=int((t/1.8%1)*len(xs));p=[(int(x),int(850+v)) for x,v in zip(xs,yy)]
    for q in (p[:n],p[n+12:]):
        if len(q)>1:d.line(q,fill=(60,230,150),width=6,joint='curve')
    on=int(t*3)%2==0;v=S['vital'];col=(255,80,100) if on else (150,40,70)
    d.rounded_rectangle((500,930,930,1090),22,outline=col,width=6)
    d.text((530,1010),v[0],font=F(48),fill=WH,anchor='lm');d.text((715,1010),v[1],font=F(100),fill=col,anchor='mm');d.text((905,1010),v[2],font=F(38),fill=WH,anchor='rm')
rng=np.random.default_rng(4);CF=[(rng.uniform(-620,620),rng.uniform(-1500,-500),rng.uniform(0,6),RAIN[k%7],rng.uniform(9,17)) for k in range(90)]
def confetti(im,t):
    if not 0<t<2.6:return
    d=ImageDraw.Draw(im)
    for vx,vy,ph,c,z in CF:
        x=540+vx*t;y=1100+vy*t+900*t*t;s=abs(np.cos(ph+t*7))*z+3
        if y<1900:d.rectangle((x-s,y-z*.6,x+s,y+z*.6),fill=c)
A=999;cd=None;HK=None;REV=None;pings=[]
if mode=='q':
    name='Question';B=base('MCQ of the Day')
    e=max(3.0,speak(.25,S['hook'])+.3);HK=e;ev=[(0,e,hook(S['hook'],'Can you answer in 6 seconds?'))]
    ev.append((e,A,qcard()));t=speak(e+.35,S['q'])+.35
    for k in range(4):ev.append((t,A,opt(k)));pings.append(t);t=speak(t+.12,'Option '+'ABCD'[k]+', '+S['o'][k]+'.')+.15
    cd=(t+.1,t+6.1);t=cd[1];ev.append((t,A,cta()));D=speak(t+.45,'Comment your answer. The rationale comes tomorrow.')+1.2
else:
    name='Answer_Rationale';B=base('Answer');c=S['c'];al='ABCD'[c]
    r=speak(.3,S.get('stem','')+' The answer is, Option '+al+'.')+.0;REV=r-.45
    e=speak(r+.15,S['o'][c]+'.')+.7
    ev=[(0,e,qcard())]+[(0,REV,opt(k)) for k in range(4)]+[(REV,e,opt(k,1 if k==c else 2)) for k in range(4)]
    ok=L();box(ok,X0,1306,X1,1420,34,(22,140,80),YEL,6);ImageDraw.Draw(ok).text((540,1363),'Correct answer: '+al,font=F(50),fill=WH,anchor='mm');ev.append((REV+.05,e,ok))
    s1=[];t=e+.15;s0=e
    for n,(a,b) in enumerate(S['why']):s1.append((t,block(486+n*234,216,a,b,GR if n==3 else OC[n][0],str(n+1))));pings.append(t);t=speak(t+.15,a+'. '+b)+.2
    e=t+.5;ev.append((s0,e,head('Why %s is correct'%al)));ev+=[(a,e,b) for a,b in s1]
    ev.append((e,A,head('Why not the others?')));t=speak(e+.1,'Why not the others?')+.1;n=0
    for k in range(4):
        if k!=c:ev.append((t,A,block(486+n*184,168,S['o'][k],S['not'][k],OC[k][0],'ABCD'[k])));pings.append(t);t=speak(t+.15,'Option '+'ABCD'[k]+'. '+S['not'][k])+.2;n+=1
    ev.append((t,A,rem()));pings.append(t);D=speak(t+.15,'Remember. '+S['rem'])+1.5
D=round(D*FPS)/FPS
def ecg(d,t):
    xs=np.arange(80,1000,3);u=(xs%230)/230.
    y=np.zeros(len(xs))
    for c,s,a in ((.2,.03,-14),(.36,.012,14),(.40,.013,-95),(.445,.013,34),(.66,.045,-22)):y+=a*np.exp(-((u-c)/s)**2)
    p=[(int(x),int(1725+v)) for x,v in zip(xs,y)];d.line(p,fill=(110,140,215),width=5,joint='curve')
    n=int((t/3.5%1)*len(p));q=p[max(0,n-75):n+1]
    if len(q)>1:d.line(q,fill=YEL,width=8,joint='curve');x,y=q[-1];d.ellipse((x-12,y-12,x+12,y+12),fill=WH)

BAR=grad(810,36,[(60,210,140),(255,221,80),(255,94,98)])
def frame(t):
    i=B.copy();ecg(ImageDraw.Draw(i),t)
    for a,b,l in ev:
        if not(a<=t<b):continue
        hard=a==0 or a==REV
        o=1 if hard else min(1,(t-a)/.3)
        if b<900 and b!=REV:o=min(o,(b-t)/.18)
        if o>=1:i.alpha_composite(l);continue
        r=l.copy();r.putalpha(l.getchannel('A').point(lambda v:int(v*o)));dy=int(60*(1-o)**2) if t<a+.35 else 0
        i.alpha_composite(r.crop((0,0,W,H-dy)),(0,dy))
    if HK and t<HK-.18:hookfx(i,t)
    if REV:confetti(i,t-REV)
    if cd and cd[0]<=t<cd[1]:
        d=ImageDraw.Draw(i);p=1-(t-cd[0])/(cd[1]-cd[0]);n=int(np.ceil(cd[1]-t-1e-6))
        d.rounded_rectangle((X0,1344,880,1380),18,fill=(30,22,74));w=int(810*p)
        if w>36:i.paste(BAR.crop((0,0,w,36)),(X0,1344),mask(w,36,18))
        z=int(8*(1-((t-cd[0])%1)));d.ellipse((906-z,1310-z,1010+z,1414+z),fill=RED if n<=3 else WH);d.text((958,1362),str(n),font=F(56),fill=WH if n<=3 else INK,anchor='mm')
    return i.convert('RGB')
print(name,'%.1fs'%D,'reveal',REV,'countdown',cd,'hook',HK)
if times:
    s=Image.new('RGB',(540*len(times),960))
    for n,t in enumerate(times):s.paste(frame(t if t>=0 else D+t).resize((540,960),Image.LANCZOS),(540*n,0))
    s.save(name+'_c.png');sys.exit()
N=int(R*D);vo=np.zeros(N);fx=np.zeros(N);mu=np.zeros(N)
def add(b,at,x):k=int(at*R);b[k:k+len(x)]+=x[:max(0,N-k)]
for a,x in V:add(vo,a,x)
vo*=.82/np.abs(vo).max()
def tone(f,l,v):n=np.arange(int(R*l))/R;return v*np.sin(2*np.pi*f*n)*np.exp(-n*5/l)*np.minimum(1,n*400)
for t in pings:add(fx,t,tone(880,.22,.12))
if cd:
    for k in range(6):add(fx,cd[0]+k,tone(1000 if k<3 else 1400,.1,.3))
for at in ([cd[1]] if cd else [REV]):
    for k,f in enumerate((523,659,784,1047)):add(fx,at+k*.08,tone(f,.8,.17))
CH=[(220,261.6,329.6),(174.6,220,261.6),(261.6,329.6,392),(196,246.9,293.7)];b=.5;k=0
while k*b<D:
    c=CH[(k//8)%4]
    if k%8==0:
        n=np.arange(int(R*4.4))/R;env=np.minimum(1,n/.5)*np.minimum(1,(4.4-n)/.5)
        add(mu,k*b,env*sum(np.sin(2*np.pi*f*n)+.4*np.sin(2*np.pi*f*1.003*n) for f in c)*.05)
    add(mu,k*b,tone(c[(0,1,2,1)[k%4]]*2,.45,.09));k+=1
env=np.convolve(np.abs(vo),np.ones(R//4)/(R//4),'same');mu*=1-.6*np.minimum(1,env*14)
mu*=np.minimum(1,(D-np.arange(N)/R)/1.0)
mix=np.tanh((vo+fx+mu*.45)*1.05)*.93
sf.write(name+'.wav',mix,R)
out='DNA_MCQ_%s_%s.mp4'%(S['no'],name)
p=subprocess.Popen(['ffmpeg','-y','-v','error','-f','rawvideo','-pix_fmt','rgb24','-s','1080x1920','-r','30','-i','-','-i',name+'.wav','-c:v','libx264','-crf','18','-preset','veryfast','-pix_fmt','yuv420p','-af','loudnorm=I=-15:TP=-1.5','-ar','48000','-c:a','aac','-b:a','192k','-movflags','+faststart','tmp_'+out],stdin=subprocess.PIPE)
for n in range(round(D*FPS)):p.stdin.write(frame(n/FPS).tobytes())
p.stdin.close();assert p.wait()==0;os.rename('tmp_'+out,out)
