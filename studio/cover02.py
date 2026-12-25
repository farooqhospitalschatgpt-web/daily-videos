exec(open('ep02.py').read().split("if __name__")[0])
load();TX=dict(z=textlayer([]));CP=[]
def tl(*a):return textlayer(list(a))
ts=ST[17]+.75 if len(sys.argv)<2 else float(sys.argv[1]);TX={k:tl() for k in('title','name','mama','stop','stay','call','stay2','call2','end')}
im=frame(int(ts*F));over(im,tl(('Lost',255,190,*YE,OL),('Baby Bunny',430,165,*PK,OL)),A(540,480,1,1,0,540,480));cv2.imwrite('../covers/zuzu-jugnu-episode-2.jpg',im,[1,92])
