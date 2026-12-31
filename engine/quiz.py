"""43-second "Clinical Challenge" quiz Short (question, countdown, answer and rationale in one video).
python3 engine/quiz.py quiz/NN.json 2 8 16.5 -> check frames out/quiz_c.png ; without times -> out/DNA_Quiz_NN.mp4"""
import sys,os,json,re,io,subprocess,hashlib,numpy as np,soundfile as sf
from scipy.signal import butter,sosfilt
HERE=os.path.dirname(os.path.abspath(__file__));sys.path.insert(0,HERE)
S=json.load(open(sys.argv[1]));times=[float(x) for x in sys.argv[2:]];os.makedirs('out',exist_ok=True);TMP='out/quiz_'
import voice as v
from num2words import num2words
v.OWN.update({'spo':'ˌɛs pˌiː ˈoː','abcs':'ˌeː bˌiː sˈiːz','dna':'ɖˌiː ˌɛn ˈeː','indore':'ɪnɖˈoːɾ','sudden':'sˈədən','head':'hˈɛːd','of':'ʌv','nurse':'nˈəːɾs','first':'fˈəːɾst','do':'ɖˈuː'})
v.OWN.update(S.get('phonemes',{}))
def norm(t):
    t=re.sub(r'[*^_]','',t).replace('!','')
    for a,b in (('SpO₂','spo two'),('SpO2','spo two'),('%',' percent'),('/min',' per minute'),('ABCs','abcs')):t=t.replace(a,b)
    t=re.sub(r'\bIV\b','aivee',t);t=re.sub(r'\bIM\b','aiem',t)
    t=re.sub(r'\d+(\.\d+)?',lambda m:num2words(float(m[0]) if '.' in m[0] else int(m[0])),t).replace('-',' ')
    assert not re.search(r"[^A-Za-z\s.,?;:']",t),'Write this line out in words under "say": '+t
    return t
def clip(t,sp):
    f=TMP+'v_'+hashlib.md5((t+str(sp)+str([(w,v.OWN.get(w)) for w in re.findall("[a-z']+",t.lower())])).encode()).hexdigest()[:12]+'.wav'
    if not os.path.exists(f):
        v.say(t,f,31,sp);x,r=sf.read(f);q=np.where(abs(x)>.008)[0];sf.write(f,x[max(0,q[0]-300):q[-1]+400],r)
    return f
R=48000;D=43;N=R*D;vo=np.zeros(N);fx=np.zeros(N);mu=np.zeros(N);rng=np.random.default_rng(1)
def add(b,at,x,g=1):
    k=int(at*R);x=x[:max(0,N-k)];b[k:k+len(x)]+=x*g
def bp(x,a,b):return sosfilt(butter(2,[a,b],'band',fs=R,output='sos'),x)
def lp(x,a):return sosfilt(butter(2,a,'low',fs=R,output='sos'),x)
def hp(x,a):return sosfilt(butter(2,a,'high',fs=R,output='sos'),x)
def n(l):return np.arange(int(R*l))/R
def tone(f,l,d=5):t=n(l);return np.sin(2*np.pi*f*t)*np.exp(-t*d/l)*np.minimum(1,t*500)

say=S.get('say',{});G=lambda k,d:norm(say.get(k,d));LT=['ay','bee','see','dee']
qs=[x.strip() for x in re.findall(r'[^.?]+[.?]+',G('q',S['q']))]
def load(t,sp,tp):
    f=clip(t,sp);subprocess.run(['ffmpeg','-y','-v','error','-i',f,'-af',f'atempo={tp:.4f}','-ar','48000',TMP+'t.wav'],check=True);return sf.read(TMP+'t.wav')[0]
long=[]
def run(name,lines,start,end,gap):
    """Place the lines one after another between start and end, speeding up a little if needed."""
    dur=[sf.info(clip(t,sp)).duration for t,sp in lines];tp=max(1,sum(dur)/(end-start-gap*(len(lines)-1)))
    if tp>1.25:long.append('%s: spoken text is %.0f%% too long'%(name,(tp/1.25-1)*100))
    at=start;o=[]
    for t,sp in lines:
        x=load(t,sp,tp);x=x/np.sqrt(np.mean(x[abs(x)>.02]**2))*.16;add(vo,at,x);o.append(at);at+=len(x)/R+gap
    print('%-9s speed %.2f  ends %.2f'%(name,tp,at-gap));return o
run('intro',[('Clinical challenge! Test your nursing knowledge.',1.18)],.08,2.85,0)
run('question',[(t,1.22) for t in qs],2.9,10.4,.05)
o=run('options',[(norm(x.rstrip('.')+'.'),1.17) for x in say.get('o',S['o'])],10.62,16.72,.05)
run('lock',[('Lock in your answer!',1.1)],16.82,17.95,0)
run('answer',[('The correct answer is, '+LT[S['c']]+'. '+norm(S['o'][S['c']].rstrip('.')+'.'),1.0),('Well done, if you got it right!',1.05)],23.35,29.75,.12)
r=run('rationale',[(G('why',S['why']),1.08),(G('priority',S['priority']),1.18),('Remember, '+G('remember',S['remember'].lower()),1.1)],30.1,39.92,.06)
run('outro',[('Keep practicing! Subscribe to dna indore.',1.1)],40.05,42.8,0)
tm=dict(o=[x-.1 for x in o],pri=r[1],rem=r[2]);vo=hp(vo,80)
# music 120 bpm, scene cuts fall on beats
CH=[(110,[220,261.6,329.6]),(87.3,[174.6,220,261.6]),(130.8,[196,261.6,329.6]),(98,[196,246.9,293.7])]
t=n(.28);kick=np.sin(2*np.pi*(48*t+16*(1-np.exp(-t*28))/4))*np.exp(-t*13)
hat=hp(rng.normal(size=int(R*.05)),8000)*np.exp(-n(.05)*90);clap=bp(rng.normal(size=int(R*.18)),900,4500)*np.exp(-n(.18)*24)
saw=lambda f,l:sum(np.sin(2*np.pi*f*h*n(l))/h for h in range(1,9))
for b in range(86):
    at=b*.5;root,c=CH[(b//4)%4];calm=17<=at<23 or 30<=at<40;off=at<1 or 22.5<=at<23
    if b%4==0:
        l=2.3;q=n(l);en=np.minimum(1,q/.25)*np.minimum(1,(l-q)/.35);add(mu,at,en*lp(sum(saw(f*1.002,l)+saw(f*.998,l) for f in c),900 if calm else 1500),.022)
    if not off:
        if not calm or b%2==0:add(mu,at,kick,.42 if not calm else .28)
        if b%2 and not calm:add(mu,at,clap,.10)
        for s in range(2):add(mu,at+.25*s,lp(saw(root/2*(1 if s==0 else 2),.22),420)*np.exp(-n(.22)*9),.20)
        for s in range(4):add(mu,at+.125*s,hat,(.05 if s%2 else .025)*(.5 if calm else 1))
    for s in range(4):add(mu,at+.125*s,lp(saw(c[(b*4+s)%3]*(2 if (s+b)%3 else 4),.2),2600)*np.exp(-n(.2)*20),.045 if not calm else .025)
# effects
def whoosh(l=.6):q=n(l);x=rng.normal(size=len(q));a=bp(x,300,1500);b=bp(x,1500,6000);u=q/l;return (a*(1-u)+b*u)*np.sin(np.pi*u)**2
for c in (3,10,17,30,40):add(fx,c-.35,whoosh(),.22)
hb=lambda:np.sin(2*np.pi*52*n(.16))*np.exp(-n(.16)*22)
for c in (.1,1.1,2.1):add(fx,c,hb(),.5);add(fx,c+.2,hb(),.32);add(fx,c,tone(988,.12,3),.05)
for c in (3.6,4.6,5.6,6.6,7.6,8.6):add(fx,c,tone(740,.12,3),.035)
for i,c in enumerate(tm['o']):add(fx,c,tone(880*2**(i*2/12),.2),.10);add(fx,c+.05,tone(1320*2**(i*2/12),.2),.06)
add(fx,17,tone(660,.3),.08)
click=bp(rng.normal(size=int(R*.03)),1800,6000)*np.exp(-n(.03)*160)
for i in range(5):add(fx,18+i,click,.7);add(fx,18+i,tone(1000 if i<3 else 1400,.09),.16);add(fx,18.5+i,click,.35)
q=n(1);add(fx,22,bp(rng.normal(size=R),500,7000)*q**3,.16)
t=n(.9);add(fx,23,np.sin(2*np.pi*(45*t+20*(1-np.exp(-t*9))/9))*np.exp(-t*5),.45)
for i,f in enumerate((523.25,659.25,784,1046.5,1318.5)):add(fx,23+i*.075,tone(f,1.3),.15);add(fx,23+i*.075,tone(f*2,.7),.05)
for c in (30.15,tm['pri'],tm['rem']):add(fx,c,tone(1175,.35),.07);add(fx,c+.07,tone(1568,.35),.05)
for i,f in enumerate((392,523.25,659.25,784)):add(fx,40+i*.06,tone(f,1.4),.10)
add(fx,40.9,whoosh(.7),.10)
env=np.sqrt(lp(vo**2,4).clip(0));duck=1-.62*np.minimum(1,env/.08);mu*=duck
T=np.arange(N)/R;fade=np.minimum(1,(D-T)/.6)
print('voice/music rms dB',20*np.log10(np.sqrt((vo[env>.06]**2).mean())/np.sqrt((mu[env>.06]**2).mean())))
m=vo+(mu*.8+fx*.8)*fade;m=np.tanh(m*1.4)/1.4
d=int(.011*R);w=mu*.25;st=np.stack([m+np.roll(w,d)*fade,m-np.roll(w,d)*fade],1);sf.write(TMP+'mix.wav',st,R)

if long:sys.exit('SHORTEN the text or give a shorter version under "say":\n'+'\n'.join(long))
from playwright.sync_api import sync_playwright
from PIL import Image
CUT=[0,3,10,17,23,30,40,43]
def page(p):
    b=p.chromium.launch(args=['--allow-file-access-from-files']);g=b.new_page(viewport={'width':1080,'height':1920});g.goto('file://'+HERE+'/quiz.html');g.evaluate('document.fonts.ready')
    bad=g.evaluate('([d,t])=>setup(d,t)',[S,tm]);g.evaluate('seek(1)');g.wait_for_timeout(500)
    if bad:sys.exit('TOO LONG to be readable, shorten: '+', '.join(bad))
    return b,g
with sync_playwright() as p:
    b,g=page(p);shot=lambda:g.screenshot(type='jpeg',quality=92)
    if times:
        s=Image.new('RGB',(540*len(times),960))
        for i,t in enumerate(times):g.evaluate(f'seek({t})');s.paste(Image.open(io.BytesIO(shot())).resize((540,960)),(540*i,0))
        s.save(TMP+'c.png');b.close();sys.exit()
    out='out/DNA_Quiz_%s.mp4'%S['no'];T=TMP+'tmp.mp4'
    f=subprocess.Popen(['ffmpeg','-y','-v','error','-f','image2pipe','-c:v','mjpeg','-framerate','30','-i','-','-i',TMP+'mix.wav','-vf','scale=out_color_matrix=bt709:out_range=tv,format=yuv420p','-colorspace','bt709','-color_primaries','bt709','-color_trc','bt709','-c:v','libx264','-crf','17','-preset','veryfast','-af','loudnorm=I=-14:TP=-2','-ar','48000','-c:a','aac','-b:a','256k','-t','43','-movflags','+faststart',T],stdin=subprocess.PIPE)
    for k in range(43*30):g.evaluate(f'seek({k}/30)');f.stdin.write(shot())
    f.stdin.close();assert f.wait()==0;os.rename(T,out);b.close();print(out)
