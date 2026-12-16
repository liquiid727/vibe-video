import sherpa_onnx as so, numpy as np, soundfile as sf, json, os, subprocess as sp
p='work/kokoro-multi-lang-v1_1/'
k=so.OfflineTtsKokoroModelConfig(model=p+'model.onnx',voices=p+'voices.bin',tokens=p+'tokens.txt',lexicon=p+'lexicon-zh.txt,'+p+'lexicon-us-en.txt',data_dir=p+'espeak-ng-data',dict_dir=p+'dict')
m=so.OfflineTtsModelConfig(kokoro=k,num_threads=4,provider='cpu')
tts=so.OfflineTts(so.OfflineTtsConfig(model=m))
print('voices',tts.num_speakers)
rate=24000
track=[]; cues=[]; t=.48
for i,line in enumerate(open('opening/lines')):
 cap,spoken=line.strip().split('|')[0],line.strip().split('|')[-1]
 x=np.array(tts.generate(spoken,sid=3,speed=1.00).samples)
 nz=np.where(abs(x)>.008)[0]; x=x[max(0,nz[0]-800):nz[-1]+1400]
 x*=min(.105/np.sqrt(np.mean(x*x)),.88/np.max(abs(x)))
 cues.append([t,t+len(x)/rate,cap]);track.append(x)
 t+=len(x)/rate+{2:.55,5:.58,6:.9,11:.5,13:.65,17:1,20:.8,21:.65,23:.3,24:.3,25:.6,27:.54}.get(i,.18)
 print(i,round(t,2),cap,flush=True)
ratio=88.7/t
lines=[[round(a*ratio,3),round(b*ratio,3),c] for a,b,c in cues]
json.dump(lines,open('work/cues.json','w'),ensure_ascii=False)
mix=np.zeros(rate*90)
def stamp(t):
 n=round(t*1000);return f'00:{n//60000:02}:{n//1000%60:02},{n%1000:03}'
with open('../previews/opening.srt','w') as s:
 for i,((a,b,c),x) in enumerate(zip(lines,track)):
  n=round((b-a)*rate)
  y=sp.run(['ffmpeg','-loglevel','error','-f','f32le','-ar','24000','-i','-','-af',f'atempo={1/ratio}','-f','f32le','-'],input=x.astype('f').tobytes(),capture_output=True,check=True)
  z=np.frombuffer(y.stdout,'f')[:n];mix[round(a*rate):round(a*rate)+len(z)]=z
  s.write(f'{i+1}\n{stamp(12.72 if i==6 else a)} --> {stamp(b)}\n{c}\n\n')
sf.write('work/opvoice.wav',mix,rate)
