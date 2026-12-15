import sherpa_onnx as so, numpy as np, soundfile as sf, json, os, subprocess as sp
p='work/kokoro-multi-lang-v1_1/'
k=so.OfflineTtsKokoroModelConfig(model=p+'model.onnx',voices=p+'voices.bin',tokens=p+'tokens.txt',lexicon=p+'lexicon-zh.txt,'+p+'lexicon-us-en.txt',data_dir=p+'espeak-ng-data',dict_dir=p+'dict')
m=so.OfflineTtsModelConfig(kokoro=k,num_threads=4,provider='cpu')
tts=so.OfflineTts(so.OfflineTtsConfig(model=m))
print('voices',tts.num_speakers)
lines=json.load(open('prep/lines.json'))
sid=int(os.getenv('SPEAKER','3'))
rate=24000
track=np.zeros(rate*50)
def st(t):
 n=round(t*1000)
 return '00:00:%02d,%03d'%(n//1000,n%1000)
srt=open('../previews/pilot.zh-CN.srt','w')
for i,line in enumerate(lines):
 a,b,caption=line[:3]; total=b-a
 def speak(speed):
  out=tts.generate(line[-1],sid=sid,speed=speed)
  x=np.array(out.samples)
  assert out.sample_rate==rate
  nz=np.where(abs(x)>.007)[0]
  return x[max(0,nz[0]-850):nz[-1]+1600]
 x=speak(1)
 orig=len(x)/rate; adj=orig/total
 if adj>1.045 or adj<.85:x=speak(max(.91,min(1.19,adj)))
 d=len(x)/rate
 if d>total:
  bts=sp.run(['ffmpeg','-loglevel','error','-f','f32le','-ar','24000','-i','-','-af','atempo=%.5f'%(d/total+0.008),'-f','f32le','-'],input=x.astype('f').tobytes(),capture_output=True,check=True)
  x=np.frombuffer(bts.stdout,dtype='f').copy()
 x *= min(.119/np.sqrt(np.mean(x*x)),.93/np.max(abs(x)))
 x[-360:]*=np.linspace(1,0,360)
 track[round(a*rate):round(a*rate)+len(x)]=x
 print(i,caption,'original %.2f final %.2f slot %.2f'%(orig,len(x)/rate,total),flush=True)
 srt.write(f'{i+1}\n{st(a)} --> {st(b)}\n{caption}\n\n')
sf.write('audio/voice.wav',track,rate)
