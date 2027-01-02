import sys,json,subprocess,io,time
from playwright.sync_api import sync_playwright
tm=json.load(open('tm.json'));K=__import__('os').environ.get('REEL_4K')=='1'
def page(p):
    b=p.chromium.launch(args=['--allow-file-access-from-files','--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist'])
    g=b.new_page(viewport={'width':1080,'height':1920},device_scale_factor=2 if K else 1);g.add_init_script('window.RW=%d'%(1620 if K else 1080));g.on('pageerror',lambda e:print('ERR',e));g.on('console',lambda m:print(m.text[:300]) if m.type=='error' else 0);g.goto('file:///'+__import__('os').getcwd()+'/reel.html');g.evaluate('document.fonts.ready');g.evaluate("Promise.all(['100px A','800 40px P','700 40px P','600 30px P'].map(f=>document.fonts.load(f)))");g.evaluate('boot()');print(json.dumps(g.evaluate('tm=>init(tm)',tm)));return b,g
with sync_playwright() as p:
    if sys.argv[1][0]=='c':
        from PIL import Image
        ts=[float(x) for x in sys.argv[3:]];b,g=page(p);s=Image.new('RGB',(480*len(ts),853))
        for i,t in enumerate(ts):
            a=time.time();g.evaluate('t=>seek(t)',t);im=Image.open(io.BytesIO(g.screenshot(type='jpeg',quality=92)));print(t,round(time.time()-a,2));im.save(f'f{t}.jpg',quality=92);s.paste(im.resize((480,853),Image.LANCZOS),(480*i,0))
        s.save(sys.argv[2])
    else:
        a,z,o=int(sys.argv[2]),int(sys.argv[3]),sys.argv[4];b,g=page(p)
        f=subprocess.Popen(['ffmpeg','-y','-v','error','-f','image2pipe','-c:v','mjpeg','-framerate','30','-i','-','-vf','scale=out_color_matrix=bt709:out_range=tv,format=yuv420p','-colorspace','bt709','-color_primaries','bt709','-color_trc','bt709','-c:v','libx264','-crf','18','-preset','veryfast',o+'.tmp.mp4'],stdin=subprocess.PIPE)
        for k in range(a,z):
            open(o+'.n','w').write(str(k-a));g.evaluate('t=>seek(t)',k/30);f.stdin.write(g.screenshot(type='jpeg',quality=93))
        f.stdin.close();assert f.wait()==0;__import__('os').rename(o+'.tmp.mp4',o)
    b.close()
