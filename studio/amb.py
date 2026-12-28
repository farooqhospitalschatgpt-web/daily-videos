"""Soft background nature sounds for mix.py. An episode asks for them in tl.json: amb=[[start, end, kind], ...]
kinds: breeze, birds, rain, stream, night. All made here from noise and sine waves (no recordings, so no rights questions).
Farooq's rule: soft and pleasant, never annoying or loud. Levels are set against the voice (LEV, in dB) and drop further while someone speaks. Do not raise them."""
import numpy as np
LEV=dict(breeze=-25,rain=-21,stream=-23,night=-27,birds=-21)
def rms(x):return float(np.sqrt((x**2).mean())+1e-12)
def band(n,R,lo,hi,tilt,rng):
    """noise with soft edges between lo and hi Hz; tilt 1 = pink, 2 = darker"""
    f=np.fft.rfftfreq(n,1/R);g=1/np.maximum(f,40)**(tilt/2)/(1+(lo/np.maximum(f,1))**4)/(1+(f/hi)**4);x=np.fft.irfft(np.fft.rfft(rng.normal(size=n))*g,n);return x/rms(x)
def wide(fn,rng):return np.stack([fn(rng),fn(rng)],1)
def slow(n,R,rng,step,lo):
    """slow random swell between lo and 1"""
    k=int(n/R/step)+3;p=rng.uniform(lo,1,k);u=np.arange(n)/R/step;i=u.astype(int);w=u-i;w=w*w*(3-2*w);return p[i]*(1-w)+p[i+1]*w
def birds(n,R,rng,busy):
    """a few low, round chirps with long pauses, only where nobody speaks"""
    o=np.zeros((n,2));t=rng.uniform(.6,1.4)
    while t<n/R-1.6:
        s=int(t*R);m=int(.75*R)
        if busy[s:s+m].max(initial=0)>.16:t+=.25;continue
        f0=rng.uniform(1900,2700);pan=rng.uniform(.25,.75);far=rng.uniform(.45,1);q=t
        for _ in range(rng.integers(2,5)):
            d=rng.uniform(.09,.16);k=int(d*R);u=np.arange(k)/k;f=f0*(1+rng.uniform(.05,.16)*np.sin(np.pi*u)*rng.choice((-1,1)));c=np.sin(2*np.pi*np.cumsum(f)/R)*np.sin(np.pi*u)**2*far;a=int(q*R)
            if a+k<n:o[a:a+k,0]+=c*np.sqrt(1-pan);o[a:a+k,1]+=c*np.sqrt(pan)
            q+=d+rng.uniform(.05,.10)
        t=q+rng.uniform(2.6,5.0)
    for dl,g in((.09,.30),(.17,.20),(.29,.12)):k=int(dl*R);o[k:]+=g*o[:-k,::-1]
    return o
def ambience(spec,n,R,v,seed=7):
    """v = voice track. Returns a stereo layer that is ready to add."""
    out=np.zeros((n,2));e=np.convolve(np.abs(v),np.ones(8820)/8820,'same');e/=max(e.max(),1e-9);sp=np.abs(v)>.02;ref=rms(v[sp]) if sp.any() else .1;duck=1-.45*np.clip(e*5,0,1)
    for j,(a,b,kind) in enumerate(spec):
        rng=np.random.default_rng(seed+j*13);i0,i1=max(0,int(a*R)),min(n,int(b*R));m=i1-i0
        if m<R:continue
        if kind=='breeze':x=wide(lambda r:band(m,R,120,800,1.5,r),rng)*slow(m,R,rng,3.5,.45)[:,None]
        elif kind=='rain':x=wide(lambda r:band(m,R,500,3600,1.3,r),rng)*slow(m,R,rng,2.5,.8)[:,None]
        elif kind=='stream':x=wide(lambda r:band(m,R,250,1500,1.2,r),rng)*slow(m,R,rng,.45,.6)[:,None]
        elif kind=='night':
            t=np.arange(m)/R;p=np.clip(np.sin(2*np.pi*t/2.6),0,1)**1.5*(.5+.5*np.sin(2*np.pi*14*t))**2;x=np.stack([np.sin(2*np.pi*2900*t)*p,np.sin(2*np.pi*2870*t+.7)*p],1)+.25*wide(lambda r:band(m,R,90,400,1.6,r),rng)
        else:x=birds(m,R,rng,e[i0:i1])
        act=np.abs(x).max(1)>.05*np.abs(x).max();x=x/rms(x[act])*ref*10**(LEV[kind]/20)
        fa=min(int(1.6*R),m//2);w=np.ones(m);h=.5-.5*np.cos(np.pi*np.arange(fa)/fa);w[:fa]*=h;w[-fa:]*=h[::-1];out[i0:i1]+=x*w[:,None]
    return out*duck[:,None]
