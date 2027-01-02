import sys,json,subprocess,re
sys.path.insert(0,__import__('os').environ['DNA_ENGINE'])
import voice as v,soundfile as sf,numpy as np
v.OWN.update({'bp':'bˌiː pˈiː','patient':'pˈeːʃənʈ','positive':'pˈɔzɪʈˌɪʋ','officer':'ˈɔfɪsəɾ','nursing':'nˈəɾsɪŋ','answer':'ˈaːnsəɾ','dangerous':'ɖˈeːnʤəɾəs','only':'ˈoːnli','dna':'ɖˌiː ˌɛn ˈeː','indore':'ɪnɖˈoːɾ','first':'fˈəːɾst','do':'ɖˈuː','of':'ʌv','bp':'bˌiː pˈiː','paracetamol':'pˌæɾəsˈiːʈəmˌɔl','antibodies':'ˈænʈiːbˌɔɖiːz','saline':'seːlˈIn','donor':'ɖˈoːnəɾ','blood':'blˈəɖ'})
import onnxruntime as ort
v.SS=ort.InferenceSession(__import__('os').path.expanduser('~/dna-cache/kokoro-full/kokoro-multi-lang-v1_0/model.onnx'),providers=['CPUExecutionProvider'])
v.OWN.update({'calcium':'kˈælsɪəm','gluconate':'ɡlˈuːkoːnˌeːʈ','potassium':'poːʈˈæsɪəm','dialysis':'ɖaːIˈælɪsɪs'.replace('aːI','I'),'insulin':'ˈɪnsuːlɪn','dextrose':'ɖˈɛksʈɾoːz','patient':'pˈeːʃənʈ','ecg':'ˌiː sˌiː ʤˈiː','waves':'ʋˈeːʋs','tall':'ʈˈɔːl','tee':'ʈˈiː','cells':'sˈɛls','heart':'hˈaːɾʈ','drug':'ɖɾˈəɡ'})
L=[('hook','This heart could stop any moment!',1.1,.15),
('s1','Dialysis patient. Missed two sessions. Now he feels very weak.',1.2,.4),
('s2','Potassium is seven point two! ecg shows tall tee waves!',1.2,.05),
('q','Nursing officer, which drug goes first?',1.16,.12),
('cd','Only three seconds. Choose!',1.2,1.9),
('ans','Correct answer is bee.',1.14,2.5),
('ans2','Calcium gluconate!',1.02,.1),
('w1','It protects the heart. But it does not lower potassium!',1.18,.45),
('w2','So next, insulin with dextrose pushes potassium into the cells.',1.22,.1),
('n1','And dialysis removes it from the body.',1.2,.1),
('rem','Tall tee waves? Protect the heart first!',1.15,1.1),
('out','Was your answer right? Comment now, and follow dna indore!',1.2,.15)]
t=0;o={};buf=np.zeros(24000*60)
for k,s,sp,gap in L:
    f=f'v/{k}.wav';v.say(s.replace(' O ',' oh ').replace(' B ',' bee '),f,33,sp);x,r=sf.read(f);q=np.where(abs(x)>.008)[0];x=x[max(0,q[0]-300):q[-1]+500]
    x=x/np.sqrt(np.mean(x[abs(x)>.02]**2))*.16
    t+=gap;o[k]=[round(t,3),round(t+len(x)/r,3)];i=int(t*24000);buf[i:i+len(x)]+=x;t+=len(x)/r
o['n2']=[round(o['n1'][0]+.95,3),0];o['end']=round(t+1.1,2);json.dump(o,open('tm.json','w'));print(o)
sf.write('voice.wav',buf[:int(o['end']*24000)],24000)
