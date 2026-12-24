import sherpa_onnx as so,soundfile as sf,numpy as np,os
K='m/kokoro-en-v0_19/';O='au/';os.makedirs(O,exist_ok=True)
t=so.OfflineTts(so.OfflineTtsConfig(model=so.OfflineTtsModelConfig(kokoro=so.OfflineTtsKokoroModelConfig(model=K+'model.onnx',voices=K+'voices.bin',tokens=K+'tokens.txt',data_dir=K+'espeak-ng-data'),num_threads=1)))
L=[('J',"Good morning, Magical Meadow!"),('Z',"Good morning, Joognoo! Ooh, what a sunny day!"),('J',"Look, Zoozoo! We have new friends!"),('Z',"Oh! Hello, friends! I'm Zoozoo, and I love to hop!"),('Z',"Hop! Hop! Hop!"),('J',"And I'm Joognoo. I love to glow!"),('Z',"This is our home, the Magical Meadow!"),('J',"When you say hello, the flowers wake up!"),('Z',"Let's say it together. Hello, flowers!"),('Z',"Wow! You did it!"),('J',"Wait! What was that?"),('Z',"Someone is hiding in the bushes!"),('J',"Who could it be? Let's find out next time!"),('Z',"Bye bye, friends!")]
R=44100
for i,(w,s) in enumerate(L):
    sid,p,sp=(4,1.2,.79) if w=='Z' else (7,1.36,.73)
    a=t.generate(s,sid=sid,speed=sp);x=np.array(a.samples,np.float32);x=np.interp(np.linspace(0,len(x)-1,int(len(x)*R/a.sample_rate/p)),np.arange(len(x)),x)
    k=np.where(abs(x)>.012)[0];x=x[max(0,k[0]-900):k[-1]+2500];sf.write(f'{O}{i}.wav',x/abs(x).max()*.85,R);print(i,w,round(len(x)/R,2),s)
