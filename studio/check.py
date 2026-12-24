"""python3 check.py video.mp4 : smoothness, length, and speech transcript"""
import cv2,numpy as np,subprocess,sherpa_onnx as so,sys
f=sys.argv[1];c=cv2.VideoCapture(f);p=None;d=[]
while 1:
    ok,q=c.read()
    if not ok:break
    g=cv2.cvtColor(cv2.resize(q,(270,480),interpolation=cv2.INTER_AREA),cv2.COLOR_BGR2GRAY).astype(float)
    if p is not None:d.append(abs(g-p).mean())
    p=g
d=np.array(d);m=np.array([np.median(d[max(0,i-5):i+6]) for i in range(len(d))])
print('frames',len(d)+1,'jumps (should be empty):',[(round((i+1)/30,2),round(float(d[i]),1)) for i in np.where(d>m*2.2+1.2)[0]])
w='m/sherpa-onnx-whisper-base.en/base.en-';r=so.OfflineRecognizer.from_whisper(encoder=w+'encoder.int8.onnx',decoder=w+'decoder.int8.onnx',tokens=w+'tokens.txt')
a=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',f,'-ac','1','-ar','16000','-f','f32le','-'],capture_output=True).stdout,np.float32)
for s in range(0,len(a),16000*14):
    q=r.create_stream();q.accept_waveform(16000,a[s:s+16000*14]);r.decode_stream(q);print(s//16000,q.result.text)
