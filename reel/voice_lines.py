import sys,json,subprocess,re
sys.path.insert(0,__import__('os').path.join(__import__('os').path.dirname(__import__('os').path.abspath(__file__)),'..','engine'))
import voice as v,soundfile as sf,numpy as np
v.OWN.update({'bp':'bˌiː pˈiː','patient':'pˈeːʃənʈ','positive':'pˈɔzɪʈˌɪʋ','officer':'ˈɔfɪsəɾ','nursing':'nˈəɾsɪŋ','answer':'ˈaːnsəɾ','dangerous':'ɖˈeːnʤəɾəs','only':'ˈoːnli','dna':'ɖˌiː ˌɛn ˈeː','indore':'ɪnɖˈoːɾ','first':'fˈəːɾst','do':'ɖˈuː','of':'ʌv','bp':'bˌiː pˈiː','paracetamol':'pˌæɾəsˈiːʈəmˌɔl','antibodies':'ˈænʈiːbˌɔɖiːz','saline':'seːlˈIn','donor':'ɖˈoːnəɾ','blood':'blˈəɖ'})
import onnxruntime as ort
v.SS=ort.InferenceSession('../tts/kokoro-multi-lang-v1_0/model.onnx',providers=['CPUExecutionProvider'])
L=[('hook','This blood bag could kill your patient!',1.1,.15),
('s1','Ten minutes into the transfusion, patient starts shivering.',1.22,.4),
('s2','Fever! Back pain! And bp is crashing!',1.2,.03),
('q','Nursing officer, what will you do first?',1.18,.12),
('cd','Only three seconds. Choose!',1.2,1.75),
('ans','Correct answer is see.',1.14,2.5),
('ans2','Stop the transfusion!',1.02,.1),
('w1','Patient is O positive. But this bag is B positive!',1.18,.45),
('w2','Antibodies are bursting the donor red cells.',1.22,.05),
('w3','Every drop makes it more dangerous.',1.22,.02),
('n1','Next, start normal saline through new tubing.',1.25,.1),
('n2','Inform the doctor and the blood bank.',1.25,.02),
('rem','Reaction? Stop first. Always!',1.15,.15),
('out','Was your answer right? Comment now, and follow dna indore!',1.2,.15)]
t=0;o={};buf=np.zeros(24000*60)
for k,s,sp,gap in L:
    f=f'v/{k}.wav';v.say(s.replace(' O ',' oh ').replace(' B ',' bee '),f,33,sp);x,r=sf.read(f);q=np.where(abs(x)>.008)[0];x=x[max(0,q[0]-300):q[-1]+500]
    x=x/np.sqrt(np.mean(x[abs(x)>.02]**2))*.16
    t+=gap;o[k]=[round(t,3),round(t+len(x)/r,3)];i=int(t*24000);buf[i:i+len(x)]+=x;t+=len(x)/r
o['end']=round(t+1.1,2);json.dump(o,open('tm.json','w'));print(o)
sf.write('voice.wav',buf[:int(o['end']*24000)],24000)
