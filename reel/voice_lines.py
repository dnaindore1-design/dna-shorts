import sys,json,subprocess,re
sys.path.insert(0,__import__('os').path.join(__import__('os').path.dirname(__import__('os').path.abspath(__file__)),'..','engine'))
import voice as v,soundfile as sf,numpy as np
v.OWN.update({'bp':'bˌiː pˈiː','patient':'pˈeːʃənʈ','positive':'pˈɔzɪʈˌɪʋ','officer':'ˈɔfɪsəɾ','nursing':'nˈəɾsɪŋ','answer':'ˈaːnsəɾ','dangerous':'ɖˈeːnʤəɾəs','only':'ˈoːnli','dna':'ɖˌiː ˌɛn ˈeː','indore':'ɪnɖˈoːɾ','first':'fˈəːɾst','do':'ɖˈuː','of':'ʌv','bp':'bˌiː pˈiː','paracetamol':'pˌæɾəsˈiːʈəmˌɔl','antibodies':'ˈænʈiːbˌɔɖiːz','saline':'seːlˈIn','donor':'ɖˈoːnəɾ','blood':'blˈəɖ'})
import onnxruntime as ort
v.SS=ort.InferenceSession('../tts/kokoro-multi-lang-v1_0/model.onnx',providers=['CPUExecutionProvider'])
L=[('hook','This blood bag could kill your patient!',1.06,.2),
('s1','Ten minutes into the transfusion, patient starts shivering.',1.16,.45),
('s2','Fever! Back pain! And bp is crashing!',1.12,.05),
('q','Nursing officer, what will you do first?',1.12,.2),
('cd','Only three seconds. Choose!',1.14,2.55),
('ans','Correct answer is see.',1.08,2.75),
('ans2','Stop the transfusion!',1.02,.12),
('w1','Patient is O positive. But this bag is B positive!',1.12,.4),
('w2','Antibodies are bursting the donor red cells.',1.14,.12),
('w3','Every drop makes it more dangerous.',1.14,.05),
('n1','Next, start normal saline through new tubing.',1.18,.25),
('n2','Inform the doctor and the blood bank.',1.18,.05),
('rem','Reaction? Stop first. Always!',1.1,.3),
('out','Follow dna indore, for a new challenge every day!',1.14,.3)]
t=0;o={};buf=np.zeros(24000*60)
for k,s,sp,gap in L:
    f=f'v/{k}.wav';v.say(s.replace(' O ',' oh ').replace(' B ',' bee '),f,33,sp);x,r=sf.read(f);q=np.where(abs(x)>.008)[0];x=x[max(0,q[0]-300):q[-1]+500]
    x=x/np.sqrt(np.mean(x[abs(x)>.02]**2))*.16
    t+=gap;o[k]=[round(t,3),round(t+len(x)/r,3)];i=int(t*24000);buf[i:i+len(x)]+=x;t+=len(x)/r
o['end']=round(t+1.5,2);json.dump(o,open('tm.json','w'));print(o)
sf.write('voice.wav',buf[:int(o['end']*24000)],24000)
