"""python3 numcheck.py a b : hears lines a..b one by one in the finished mix.wav, each with a carrier phrase (short words alone confuse whisper)"""
import sys,json,numpy as np,soundfile as sf,sherpa_onnx as so
w='m/sherpa-onnx-whisper-base.en/base.en-';r=so.OfflineRecognizer.from_whisper(encoder=w+'encoder.int8.onnx',decoder=w+'decoder.int8.onnx',tokens=w+'tokens.txt')
x,R=sf.read('mix.wav');x=x.mean(1);ST=json.load(open('tl.json'))['st']
for i in range(int(sys.argv[1]),int(sys.argv[2])+1):
    v=sf.read(f'au/{i}.wav')[0];o=[]
    for y in(np.concatenate([np.zeros(R//2),x[int((ST[i]-.15)*R):int(ST[i]*R)+len(v)+R//5],np.zeros(R)]),np.concatenate([np.zeros(R//2),v,np.zeros(R//3),v,np.zeros(R//3),v,np.zeros(R)])):
        q=r.create_stream();q.accept_waveform(16000,np.interp(np.arange(0,len(y),R/16000),np.arange(len(y)),y).astype(np.float32));r.decode_stream(q);o.append(q.result.text.strip())
    print(i,o)
