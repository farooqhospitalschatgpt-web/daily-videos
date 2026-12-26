import sys
"""six, eight and nine: cut the stray vowel that the voice adds after the last consonant"""
exec(open('numvoice.py').read().split("best={}")[0])
P=lambda v:' '.join(f'{int(100*np.sqrt((s**2).mean()))}/{int(100*(np.diff(np.sign(s))!=0).mean())}' for s in np.array_split(v,max(1,len(v)//int(R*.03))))
for w,who,txts,i in(('six','J',('Six.','Six!','six',"Six stars."),8),('eight','P',('Eight.','Eight!','eight','Eight stars.'),10),('nine','J',('Nine.','Nine!','Nine stars.','Number nine.','Nine, ten.'),11)):
    if len(sys.argv)>1 and w not in sys.argv[1:]:continue
    sid,p,sp=VO[who];res=[]
    for txt in txts:
        for k in(1,1.2):
            a=t.generate(txt,sid=sid,speed=sp*k);x=np.array(a.samples,np.float32);x=np.interp(np.linspace(0,len(x)-1,int(len(x)*R/a.sample_rate/p)),np.arange(len(x)),x);q=np.where(abs(x)>.012)[0];x=x[max(0,q[0]-600):q[-1]+900];x*=.85/abs(x).max()
            print(w,txt,k,round(len(x)/R,2),P(x))
            for L_ in np.arange(.26,min(.9,len(x)/R),.05):
                v=x[:int(L_*R)].copy();f=1500;v[-f:]*=np.linspace(1,0,f);z=np.zeros(R//3);h=[hear(np.r_[z,v,z,z,z]),hear(np.r_[z,v,z,v,z,v,z,z])];A_,B_=norm(h[0]),norm(h[1]);res.append(((A_==[w])*2+(len(B_)>=2 and set(B_)=={w})*2+(w in A_)+(w in B_)*.5,L_,txt,k,h,v))
    res.sort(key=lambda q:-q[0]);[print('  ',q[:5]) for q in res[:9]];sf.write(f'au/{i}.wav',res[0][5],R)
