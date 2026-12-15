import sherpa_onnx as so,soundfile as sf,json
rec=so.OfflineRecognizer.from_sense_voice(model='work/asr.onnx',tokens='work/tokens.txt',language='zh',use_itn=True,num_threads=4)
wav,sr=sf.read('audio/voice.wav',dtype='float32')
for i,(a,b,*_) in enumerate(json.load(open('prep/lines.json'))):
 s=rec.create_stream()
 s.accept_waveform(sr,wav[int(a*sr):int(b*sr)])
 rec.decode_stream(s)
 print(i,s.result.text)
