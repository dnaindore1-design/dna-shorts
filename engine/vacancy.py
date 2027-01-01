"""Vacancy poster and 20-second Short. python3 engine/vacancy.py vacancies/NN.json -> out/DNA_Vacancy_NN.png and .mp4"""
import sys,os,json,subprocess,numpy as np,soundfile as sf
from playwright.sync_api import sync_playwright
H=os.path.dirname(os.path.abspath(__file__));d=json.load(open(sys.argv[1]));os.makedirs('out',exist_ok=True);o='out/DNA_Vacancy_'+d['no'];L=20;R=48000
# soft original background music
N=R*L;m=np.zeros(N);C=[(110,[220,277.2,329.6]),(146.8,[220,293.7,370]),(98,[196,246.9,293.7]),(164.8,[207.7,246.9,329.6])]
def add(at,x,g):
    k=int(at*R);x=x[:max(0,N-k)];m[k:k+len(x)]+=x*g
n=lambda l:np.arange(int(R*l))/R
for b in range(L*2):
    r,c=C[(b//4)%4];q=n(.3);add(b*.5,np.sin(2*np.pi*(50*q+.6*(1-np.exp(-q*28))))*np.exp(-q*13),.3)
    q=n(.45);add(b*.5,np.sin(np.pi*r*q)*np.exp(-q*5)*np.minimum(1,q*200),.2)
    for s in range(4):
        q=n(.5);f=c[(b+s)%3]*(2 if s%2 else 4);add(b*.5+s*.125,(np.sin(2*np.pi*f*q)+.3*np.sin(4*np.pi*f*q))*np.exp(-q*11)*np.minimum(1,q*400),.07)
    if b%4==0:
        q=n(2.2);e=np.minimum(1,q/.3)*np.minimum(1,(2.2-q)/.5);add(b*.5,e*sum(np.sin(2*np.pi*f*q) for f in c),.04)
t=np.arange(N)/R;sf.write(o+'.wav',np.tanh(m)*np.minimum(1,(L-t)/1.2),R)
with sync_playwright() as p:
    b=p.chromium.launch(args=['--allow-file-access-from-files']);g=b.new_page(viewport={'width':1080,'height':1920});g.goto('file://'+H+'/vacancy.html');g.evaluate('document.fonts.ready')
    ok=g.evaluate('d=>setup(d)',d);g.wait_for_timeout(600);g.evaluate('document.fonts.ready');g.evaluate('seek(10)');g.screenshot(path=o+'.png')
    if not ok:sys.exit('Too much text: shorten rows or note')
    f=subprocess.Popen(['ffmpeg','-y','-v','error','-f','image2pipe','-c:v','mjpeg','-framerate','30','-i','-','-i',o+'.wav','-vf','format=yuv420p','-c:v','libx264','-crf','18','-preset','veryfast','-af','loudnorm=I=-16:TP=-2','-ar','48000','-c:a','aac','-b:a','192k','-t',str(L),'-movflags','+faststart',o+'_t.mp4'],stdin=subprocess.PIPE)
    for k in range(30*L):g.evaluate(f'seek({k}/30)');f.stdin.write(g.screenshot(type='jpeg',quality=92))
    f.stdin.close();assert f.wait()==0;os.rename(o+'_t.mp4',o+'.mp4');b.close();print(o+'.mp4')
