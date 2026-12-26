"""Clean single number words (lines 3-12 of ep 3). A word generated alone gets a stray tail, so each speaker says the
whole count and the words are cut out at the pauses. Every candidate is transcribed; the cleanest one is kept."""
import sherpa_onnx as so,re
src=open('voice03.py').read().split('for i,(w,s)')[0];exec(src)
W_='one two three four five six seven eight nine ten'.split();w='m/sherpa-onnx-whisper-base.en/base.en-';r=so.OfflineRecognizer.from_whisper(encoder=w+'encoder.int8.onnx',decoder=w+'decoder.int8.onnx',tokens=w+'tokens.txt')
def hear(y):
    q=r.create_stream();q.accept_waveform(16000,np.interp(np.arange(0,len(y),R/16000),np.arange(len(y)),y).astype(np.float32));r.decode_stream(q);return q.result.text.strip()
def norm(s):
    s=re.sub(r'[^a-z0-9 ]',' ',s.lower());return [W_[int(q)-1] if q.isdigit() and 0<int(q)<11 else {'for':'four','to':'two','too':'two','ate':'eight','won':'one'}.get(q,q) for q in s.split()]
best={}
for who in 'ZJP':
    sid,p,sp=VO[who]
    for j,(sep,spd) in enumerate(((', ',sp),('. ',sp),('! ',sp),(', ',sp*1.12),('. ',sp*1.12),('... ',sp))):
        a=t.generate(sep.join(q.capitalize() if sep!=', ' else q for q in W_)+'.',sid=sid,speed=spd);x=np.array(a.samples,np.float32);x=np.interp(np.linspace(0,len(x)-1,int(len(x)*R/a.sample_rate/p)),np.arange(len(x)),x)
        e=np.convolve(abs(x),np.ones(900)/900,'same')>.008;ed=np.flatnonzero(np.diff(np.r_[0,e.astype(int),0]));sg=[list(q) for q in ed.reshape(-1,2)];m=[]
        for q in sg:
            if m and q[0]-m[-1][1]<R*.11:m[-1][1]=q[1]
            else:m.append(q)
        m=[q for q in m if q[1]-q[0]>R*.12]
        if len(m)!=10:print(who,j,'segments',len(m));continue
        for i in range(10):
            if 'ZPJZPJZPJZ'[i]!=who:continue
            v=x[max(0,m[i][0]-600):m[i][1]+900].copy();f=500;v[:f]*=np.linspace(0,1,f);v[-f:]*=np.linspace(1,0,f);v*=.85/abs(v).max();z=np.zeros(R//3)
            h=[hear(np.r_[z,v,z,z,z]),hear(np.r_[z,v,z,v,z,v,z,z])];n=norm(h[0]);k=norm(h[1]);s=(n==[W_[i]])*2+(len(k)>=2 and set(k)=={W_[i]})*2+(W_[i] in n)+(W_[i] in k)*.5
            if i not in best or s>best[i][0]:best[i]=(s,v,h,j)
for i in range(10):
    s,v,h,j=best[i];sf.write(f'au/{3+i}.wav',v,R);print(W_[i],s,round(len(v)/R,2),j,h)
# second pass for words that are still unclear: other speeds, punctuation and longer counts, cut out the same way
def cut(x,i,n):
    e=np.convolve(abs(x),np.ones(900)/900,'same')>.008;ed=np.flatnonzero(np.diff(np.r_[0,e.astype(int),0]));m=[]
    for q in ed.reshape(-1,2):
        if m and q[0]-m[-1][1]<R*.10:m[-1][1]=q[1]
        else:m.append(list(q))
    m=[q for q in m if q[1]-q[0]>R*.12];return m[i] if len(m)==n else None
for i in range(10):
    if best[i][0]>=5:continue
    who='ZPJZPJZPJZ'[i];sid,p,sp=VO[who];w=W_[i];C_=w.capitalize();res=[]
    for txt,ix,n in((C_+'.',0,1),(C_+'!',0,1),(w,0,1),(C_+'?',0,1),(f'{C_}. {C_}. {C_}.',1,3),(f'{C_}! {C_}! {C_}!',1,3),(f'{C_}. {C_}. {C_}.',0,3),(f'Yes. {C_}. Yes.',1,3),(f'Good. {C_}. Good.',1,3),(f'Number. {C_}. Star.',1,3)):
        for k in(1,1.15,1.3,1.5):
            a=t.generate(txt,sid=sid,speed=sp*k);x=np.array(a.samples,np.float32);x=np.interp(np.linspace(0,len(x)-1,int(len(x)*R/a.sample_rate/p)),np.arange(len(x)),x);q=cut(x,ix,n)
            if q is None:continue
            v=x[max(0,q[0]-600):q[1]+900].copy();f=500;v[:f]*=np.linspace(0,1,f);v[-f:]*=np.linspace(1,0,f);v*=.85/abs(v).max();z=np.zeros(R//3);h=[hear(np.r_[z,v,z,z,z]),hear(np.r_[z,v,z,v,z,v,z,z])];A_=norm(h[0]);B_=norm(h[1]);s=(A_==[w])*2+(len(B_)>=2 and set(B_)=={w})*2+(w in A_)+(w in B_)*.5
            res.append((s,-abs(len(v)/R-.6),txt,k,h,v))
    res.sort(key=lambda q:q[:2],reverse=True);s,_,txt,k,h,v=res[0]
    if s>best[i][0]:best[i]=(s,v,h,txt);sf.write(f'au/{3+i}.wav',v,R)
    print(w,best[i][0],round(len(best[i][1])/R,2),txt,k,h,'| next',[(q[0],q[4]) for q in res[1:3]])
