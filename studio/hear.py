"""python3 hear.py : hears every voice file in au/ on its own (twice in a row), before any mixing"""
import numpy as np,soundfile as sf,sherpa_onnx as so,glob
w='m/sherpa-onnx-whisper-base.en/base.en-';r=so.OfflineRecognizer.from_whisper(encoder=w+'encoder.int8.onnx',decoder=w+'decoder.int8.onnx',tokens=w+'tokens.txt')
for i in range(len(glob.glob('au/*.wav'))):
    v,R=sf.read(f'au/{i}.wav');y=np.concatenate([np.zeros(R//2),v,np.zeros(R//2),v,np.zeros(R)]);q=r.create_stream();q.accept_waveform(16000,np.interp(np.arange(0,len(y),R/16000),np.arange(len(y)),y).astype(np.float32));r.decode_stream(q);print(i,q.result.text.strip())
