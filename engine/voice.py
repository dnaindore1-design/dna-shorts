import soundfile as sf,re,os
CACHE=os.environ.get('DNA_CACHE',os.path.expanduser('~/dna-cache'))
D=CACHE+'/kokoro-int8-multi-lang-v1_0/'
LEX={}
for l in open(D+'lexicon-us-en.txt',encoding='utf8'):
    w,*p=l.split();LEX.setdefault(w,p)
VOC={l.split(' ')[0] for l in open(D+'tokens.txt',encoding='utf8')}
OWN={'throat':'θɾˈoːʈ','stridor':'sʈɾˈIɖɔːɾ','epiglottitis':'ˌɛpɪɡlɔʈˈIʈɪs','epiglottis':'ˌɛpɪɡlˈɔʈɪs','hib':'hˈɪb','safe':'sˈeːf','a':'ə','ay':'ˈeː','bee':'bˈiː','see':'sˈiː','dee':'ɖˈiː','aivee':'ˌIʋˈiː','aiem':'ˌIˈɛm','gluconate':'ɡlˈuːkoːnˌeːʈ','the':'də','first':'fˈəːɾsʈ','nurse':'nˈəɾs','one':'wˈən','antidote':'ˈænʈiːdˌoːʈ','delay':'dɪlˈeː','respiration':'ɹˌɛspɪɾˈeːʃən','respirations':'ɹˌɛspɪɾˈeːʃəns','source':'sˈoːɾs','would':'wˈʊɖ','option':'ˈɔpʃən','hour':'ˈaːʋəɾ','grams':'ɡɾˈæms','millilitres':'mˈɪliːlˌiːʈəɾs','of':'ˈɔf','patellar':'pəʈˈɛlaːɾ','reflexes':'ɾˈiːflɛksɪz','reflex':'ɾˈiːflɛks','her':'hˈəɾ','respiratory':'ɾɛspˈɪɾeːʈɾi','severe':'sɪʋˈiːɾ','magnesium':'mæɡnˈiːʃɪjəm'}
M={'A':['e','ː'],'O':['o','ː'],'T':['ʈ'],'ɾ':['ʈ'],'t':['ʈ'],'d':['ɖ'],'θ':['t','ʰ'],'ð':['d'],'w':['ʋ'],'v':['ʋ'],'ɹ':['ɾ'],'ɜ':['ə'],'ʌ':['ə'],'ɑ':['a','ː'],'ᵻ':['ɪ'],'ɚ':['ə','ɾ'],'ᵊ':['ə']}
B=None
def ph(w):
    if w in OWN:return list(OWN[w])
    p=LEX.get(w)
    if p is None:
        global B
        if B is None:
            import espeakng_loader as e
            from phonemizer.backend.espeak.wrapper import EspeakWrapper as W
            W.set_library(e.get_library_path());W.set_data_path(e.get_data_path())
            from phonemizer.backend import EspeakBackend;B=EspeakBackend('en-us',with_stress=True)
        t=B.phonemize([w])[0].strip()
        for a,b in (('eɪ','A'),('oʊ','O'),('aɪ','I'),('aʊ','W'),('ɔɪ','Y'),('tʃ','ʧ'),('dʒ','ʤ'),('ɝ','ɜɹ'),('g','ɡ')):t=t.replace(a,b)
        p=[c for c in t if c in VOC and c not in 'ː'];print('espeak:',w,t)
    o=[]
    for k,c in enumerate(p):
        o+=[c] if (k==0 and c in 'ɹw') else M.get(c,[c])
        if c=='i' and (k==0 or p[k-1] in 'ˈˌ' or 'ˈ' in p[max(0,k-3):k]):o.append('ː')
    return o

import numpy as np,onnxruntime as ort
TK={}
for l in open(D+'tokens.txt',encoding='utf8'):
    l=l.rstrip('\n');k,v=l.rsplit(' ',1);TK[k if k else ' ']=int(v)
VO=np.fromfile(D+'voices.bin',dtype=np.float32).reshape(-1,510,256);SS=None
def ipa(t):
    t=t.replace('-',' ');o=''
    for x in re.findall(r"[A-Za-z']+|[.,!?;:]",t):
        o+=x if x in '.,!?;:' else (' ' if o else '')+''.join(ph(x.lower()))
    return o
def say(t,f,sid=31,sp=.95):
    global SS
    if SS is None:SS=ort.InferenceSession(D+'model.int8.onnx',providers=['CPUExecutionProvider'])
    parts=[p for p in re.findall(r'[^.!?]+[.!?]*',t) if re.search('[A-Za-z]',p)];out=[]
    for p in parts:
        q=ipa(p.strip());ids=[TK[c] for c in q if c in TK];mis=[c for c in q if c not in TK]
        if mis:print('missing',mis)
        a=SS.run(None,{'tokens':np.array([[0]+ids+[0]],dtype=np.int64),'style':VO[sid if sid<100 else 31][len(ids)][None].astype(np.float32),'speed':np.array([sp],dtype=np.float32)})[0].reshape(-1)
        k=np.where(np.abs(a)>.01)[0];out+=[a[max(0,k[0]-500):k[-1]+1500],np.zeros(int(24000*.22),np.float32)]
    x=np.concatenate(out);sf.write(f,x,24000);return len(x)/24000
