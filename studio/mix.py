import numpy as np,soundfile as sf,json,tinysoundfont as T,math
R=44100;tl=json.load(open('tl.json'));DUR=tl['dur'];ST=tl['st'];n=int(DUR*R)
v=np.zeros(n)
for i,s in enumerate(ST):
    a=sf.read(f'au/{i}.wav')[0]*tl.get('gain',{}).get(str(i),1);p=int(s*R);v[p:p+len(a)]+=a[:n-p]*.8
class M:
    def __init__(s):
        s.ev=[]
    def note(s,t,ch,k,vel,d):k+=getattr(s,'tr',0);s.ev+=[(t,1,ch,k,vel),(t+d,0,ch,k,0)]
def render(ev,progs):
    sy=T.Synth(samplerate=R);sid=sy.sfload('/usr/share/sounds/sf2/TimGM6mb.sf2')
    for ch,p in progs.items():sy.program_select(ch,sid,0,p)
    ev=sorted(ev,key=lambda e:(e[0],e[1]));out=[];t=0
    for e in ev+[(DUR,2,0,0,0)]:
        k=int(e[0]*R)-t
        if k>0:out.append(np.frombuffer(bytes(sy.generate(k)),np.float32).reshape(-1,2).copy());t+=k
        if e[1]==1:sy.noteon(e[2],e[3],e[4])
        elif e[1]==0:sy.noteoff(e[2],e[3])
    return np.concatenate(out)[:n]
TR=tl.get('tr',0);LEAD=tl.get('lead',73);m=M();B=60/tl.get('bpm',104);bar=4*B;m.tr=TR
ch=[(60,64,67),(65,69,72),(67,71,74),(60,64,67),(57,60,64),(65,69,72),(67,71,74),(60,64,67)]
mel=[[(0,76,1),(1,79,.5),(1.5,81,.5),(2,79,1.5)],[(0,77,1),(1,81,1),(2,84,2)],[(0,83,.5),(.5,81,.5),(1,79,1),(2,74,1.5)],[(0,76,1),(1,72,1),(2,76,2)],[(0,72,.5),(.5,76,.5),(1,81,1),(2,79,2)],[(0,77,1),(1,76,.5),(1.5,74,.5),(2,72,1.5)],[(0,74,1),(1,79,1),(2,83,2)],[(0,84,2.5)]]
t0=0;my0,my1=tl['mystery'];k=0
while t0<DUR-2.2:
    c=ch[k%8];mys=my0-.3<=t0<my1
    if mys:
        for q in(57,60,63):m.note(t0,4,q,46,bar)
        for j in range(4):m.note(t0+j*B,1,[45,48,51,48][j],70,.3)
    else:
        for q in c:m.note(t0,0,q-12 if q>66 else q,44,bar*.98)
        m.note(t0,5,c[0]-24 if c[0]>62 else c[0]-12,70,B*1.8);m.note(t0+2*B,5,(c[2]-24 if c[2]>62 else c[2]-12),62,B*1.8)
        for j in range(8):m.note(t0+j*B/2,1,(c+(c[1],))[j%4]+(12 if j%2 else 0),46 if j%2 else 58,.25)
        for a,q,d in mel[k%8]:
            m.note(t0+a*B,2,q,62,d*B);m.note(t0+a*B,3,q+12,40,d*B)
    t0+=bar;k+=1
for i,q in enumerate((60,64,67,72,76,79,84)):m.note(t0+i*.05,2,q,64,1.8);m.note(t0,0,q-12,50,1.8)
mus=render(m.ev,{0:48,1:45,2:LEAD,3:10,4:44,5:32})
fx=M()
for e in tl['fx']:
    t,k=e
    if k=='sparkle':
        for i,q in enumerate((84,88,91,96,100,103)):fx.note(t+i*.06,0,q,72,.8)
    if k=='hop':fx.note(t,1,72,90,.1);fx.note(t+.09,1,79,90,.12)
    if k=='pop':fx.note(t,2,79+int(t*7)%8,80,.2)
    if k=='rustle':
        s=int(t*R);u=np.arange(int(.55*R))/R;z=np.random.default_rng(int(t*9)).normal(size=len(u));z=np.diff(z,prepend=0);z*=.10*np.abs(np.sin(u*38))*np.exp(-u*3.5);v[s:s+len(u)]+=0;tl.setdefault('_',[]).append((s,z))
    if k=='quack':   # small round duckling quack, made from a buzz and three nasal resonances
        d=.19;u=np.arange(int(d*R))/R;f0=430-150*(u/d)**1.3+40*np.sin(np.pi*u/d);ph=2*np.pi*np.cumsum(f0)/R;z=np.zeros(len(u))
        for h in range(1,16):
            fr=h*f0;z+=np.sin(h*ph)*(.9*np.exp(-((fr-1050)/330)**2)+.55*np.exp(-((fr-2300)/480)**2)+.25*np.exp(-((fr-420)/200)**2))
        z*=np.clip(u/.014,0,1)*np.clip((d-u)/.07,0,1)**1.2*(1+.25*np.sin(2*np.pi*62*u));z*=.30/np.abs(z).max();tl.setdefault('_q',[]).append((int(t*R),z))
f=render(fx.ev,{0:9,1:12,2:13})
for s,z in tl.get('_',[]):f[s:s+len(z)]+=z[:,None]
env=np.convolve(np.abs(v),np.ones(6615)/6615,'same');duck=1-.55*np.clip(env*11,0,1)
def rev(x,g=.22):
    o=x.copy()
    for d,a in((.031,.5),(.047,.42),(.071,.34),(.109,.25),(.163,.17)):
        k=int(d*R);o[k:]+=g*a*x[:-k,::-1]
    return o
qk=np.zeros(n)
for s,z in tl.get('_q',[]):k_=min(len(z),n-s);qk[s:s+k_]+=z[:k_]
mus/=np.abs(mus).max();f/=max(1e-6,np.abs(f).max())
o=rev(mus)*.34*duck[:,None]+rev(f)*.26+rev(np.repeat((v+qk)[:,None],2,1),.10);tt=np.arange(n)/R
if tl.get('amb'):   # soft nature sounds, see amb.py
    from amb import ambience;o+=ambience(tl['amb'],n,R,v)
o*=np.clip((DUR-tt)/1.0,0,1)[:,None];o*=.92/np.abs(o).max();sf.write('mix.wav',o,R)
