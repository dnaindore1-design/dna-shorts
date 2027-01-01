import sys,json,subprocess,re
sys.path.insert(0,__import__('os').path.join(__import__('os').path.dirname(__import__('os').path.abspath(__file__)),'..','engine'))
import voice as v,soundfile as sf,numpy as np
v.OWN.update({'dna':'ɖˌiː ˌɛn ˈeː','indore':'ɪnɖˈoːɾ','first':'fˈəːɾst','do':'ɖˈuː','of':'ʌv','bp':'bˌiː pˈiː','paracetamol':'pˌæɾəsˈiːʈəmˌɔl','antibodies':'ˈænʈɪbˌɔɖiz','saline':'sˈeːlˌIn','donor':'ɖˈoːnəɾ','blood':'blˈəɖ'})
L=[('hook','This blood bag could kill him!',1.08,.2),
('s1','Ten minutes into the transfusion, he starts shivering.',1.2,.4),
('s2','Fever. Back pain. Blood pressure is crashing!',1.2,.05),
('q','What will you do first?',1.1,.2),
('cd','Three seconds. Choose!',1.2,3.2),
('ans','see! Stop the transfusion!',1.12,2.75),
('w1','His antibodies are bursting the donor red cells.',1.2,.35),
('w2','Every extra drop makes it worse.',1.15,.05),
('n1','Next, normal saline through new tubing.',1.25,.25),
('n2','Inform the doctor and the blood bank.',1.25,.05),
('rem','Reaction? Stop first. Always!',1.12,.3),
('out','Follow dna indore for your daily challenge!',1.2,.3)]
t=0;o={};buf=np.zeros(24000*60)
for k,s,sp,gap in L:
    f=f'v/{k}.wav';v.say(s,f,31,sp);x,r=sf.read(f);q=np.where(abs(x)>.008)[0];x=x[max(0,q[0]-300):q[-1]+500]
    x=x/np.sqrt(np.mean(x[abs(x)>.02]**2))*.16
    t+=gap;o[k]=[round(t,3),round(t+len(x)/r,3)];i=int(t*24000);buf[i:i+len(x)]+=x;t+=len(x)/r
o['end']=round(t+1.5,2);json.dump(o,open('tm.json','w'));print(o)
sf.write('voice.wav',buf[:int(o['end']*24000)],24000)
