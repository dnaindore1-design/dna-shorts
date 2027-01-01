"""Poster: python3 engine/poster.py vacancies/NN.json -> out/DNA_Vacancy_NN_Poster.png (4:5) and _Tall.png (9:16)"""
import sys,os,json
from playwright.sync_api import sync_playwright
H=os.path.dirname(os.path.abspath(__file__))
def page(p,d,tall,scale=1):
    b=p.chromium.launch(args=['--allow-file-access-from-files']);g=b.new_page(viewport={'width':1080,'height':1920 if tall else 1350},device_scale_factor=scale);g.goto('file://'+H+'/poster.html');g.evaluate('document.fonts.ready')
    bad=g.evaluate('([d,t])=>setup(d,t)',[d,tall]);g.wait_for_load_state('networkidle');g.evaluate('document.fonts.ready');g.evaluate("document.querySelector('#he').decode()")
    if bad:print('CHECK, does not fit:',bad)
    return b,g
if __name__=='__main__':
    d=json.load(open(sys.argv[1]));os.makedirs('out',exist_ok=True)
    with sync_playwright() as p:
        for t,n in((False,'Poster'),(True,'Tall')):
            b,g=page(p,d,t,2 if not t else 1);g.evaluate('seek(8)');g.screenshot(path=f"out/DNA_Vacancy_{d['no']}_{n}.png");b.close()
