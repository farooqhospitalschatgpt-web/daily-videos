"""python3 voice10.py : voices for Episode 10"""
import sherpa_onnx as so,soundfile as sf,numpy as np,os
K='m/kokoro-en-v0_19/';O='au/';os.makedirs(O,exist_ok=True)
t=so.OfflineTts(so.OfflineTtsConfig(model=so.OfflineTtsModelConfig(kokoro=so.OfflineTtsKokoroModelConfig(model=K+'model.onnx',voices=K+'voices.bin',tokens=K+'tokens.txt',data_dir=K+'espeak-ng-data'),num_threads=1)))
exec(open('lines10.py').read())
VO=dict(Z=(4,1.2,.79),J=(7,1.36,.73),P=(3,1.42,.72),M=(8,1.06,.86),D=(0,1.45,.70),O=(1,1.18,.80),S=(6,1.75,.62),B=(8,1.40,.72));R=44100
SAY=lambda s:s.replace('Zuzu','Zoozoo').replace('Jugnu','Joognoo').replace('Pashmi','Pashmee').replace('Laddu','Luddoo').replace('Noori','Nooree').replace('Pista','Pistah').replace('Boondi','Boondee')
for i,(w,s) in enumerate(L):
    sid,p,sp=VO[w[0]]
    a=t.generate(SAY(s),sid=sid,speed=sp);x=np.array(a.samples,np.float32);x=np.interp(np.linspace(0,len(x)-1,int(len(x)*R/a.sample_rate/p)),np.arange(len(x)),x)
    k=np.where(abs(x)>.012)[0];x=x[max(0,k[0]-900):k[-1]+2500];sf.write(f'{O}{i}.wav',x/abs(x).max()*.85,R);print(i,w,round(len(x)/R,2),s)
# the voice puts a short stray sound before "Two" and "Three": silence the first 90 ms
for i in(4,5):x=sf.read(f'{O}{i}.wav')[0];k=int(.09*R);x[:k]=0;x[k:k+400]*=np.linspace(0,1,400);sf.write(f'{O}{i}.wav',x,R)
