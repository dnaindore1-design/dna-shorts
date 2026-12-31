import os,sherpa_onnx as s,soundfile as sf,sys
d=os.environ.get('DNA_CACHE',os.path.expanduser('~/dna-cache'))+'/sherpa-onnx-whisper-base.en/base.en-'
r=s.OfflineRecognizer.from_whisper(encoder=d+'encoder.int8.onnx',decoder=d+'decoder.int8.onnx',tokens=d+'tokens.txt',num_threads=2)
for f in sys.argv[1:]:
    x,sr=sf.read(f,dtype='float32');x=x if x.ndim==1 else x[:,0];t=r.create_stream();t.accept_waveform(sr,x);r.decode_stream(t);print(f,'|',t.result.text)
