import numpy as np, soundfile as sf, json
sr=48000
cues=json.load(open('work/cues.json'))
bed,s=sf.read('score/score.wav')
assert s==sr
music=np.concatenate([bed,bed[:40*sr]])
t=np.arange(len(music))/sr
gain=np.ones_like(t)*.24
for a,b in [(11.5,12.7),(35.7,36.8),(43,45)]:
 gain-=.21*np.clip(np.minimum(t-a,b-t)*8,0,1)
music*= (gain*np.clip((90-t)/3,0,1))[:,None]
def bell(start,f,d,v):
 n=round(sr*start);u=np.arange(round(d*sr))/sr
 tone=np.sin(2*np.pi*f*u)*np.exp(-6*u/d)*np.minimum(u*200,1)*v
 music[n:n+len(u)]+=tone[:,None]
for i,f in [(12.72,523),(36.84,784),(36.98,1046),(80.46,660),(87.3,880)]:
 bell(i,f,.46,.063)
for j,i in enumerate([7,9,10,23,24,25]):
 bell(cues[i][0],(330,392,494)[j%3],.16,.057)
sf.write('work/opbed.wav',music,sr)
