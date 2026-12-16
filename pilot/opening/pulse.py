"""Compose the second cut to the narration, on the video frame grid."""
import numpy as np
import soundfile as sf
import json
sr=48000
bed=np.zeros((90*sr,2))
rng=np.random.default_rng(2026)
def tone(at,midi,d,vol,pan=0,style='keys'):
    start=round(at*24)*2000
    t=np.arange(min(int(d*sr),len(bed)-start))/sr
    f=440*2**((midi-69)/12)
    ph=2*np.pi*f*t
    if style=='brush':
        w=np.diff(rng.normal(size=len(t)+1))*.26
    elif style=='kick':
        w=np.sin(2*np.pi*(55*t+2*(1-np.exp(-40*t))))
    else:
        w=np.sin(ph)+.26*np.sin(ph*2.002)+.10*np.sin(ph*3.006)
    x=w*np.minimum(t*220,1)*np.exp(-5*t/d)*vol
    bed[start:start+len(t)]+=x[:,None]*np.array([1-pan,1+pan])
chords=[(38,54,57,61,64),(35,54,57,62,66),(31,50,54,59,62),(33,52,55,59,62)]
# Vary the length of a beat to meet the next scene's downbeat.
for start,end,bars,part in [(0.25,4.75,2,0),(6.25,11.5,2,0),(14.5,20.5,3,1),(20.5,28.5,4,1),(28.5,35.5,3,1),(37,43,2,2),(45,54.5,4,3),(54.5,58.5,2,1),(63,69,3,1),(69,82.5,6,3),(82.5,88.5,3,1)]:
    beat=(end-start)/(4*bars)
    for i in range(bars):
        a=start+4*i*beat
        bass,*notes=chords[(i+part)%4]
        tone(a,bass,1.6,.071)
        for j,key in enumerate(notes):
            tone(a+.04*j,key,2.4,.026,(j-1.5)*.28)
        if part==2:continue
        for j in (0,2):
            tone(a+j*beat,0,.32,.051,style='kick')
            tone(a+(j+1)*beat,0,.12,.042,style='brush')
        if part:
            for j in [0,1,2,3]:
                tone(a+(j+.5)*beat,0,.075,.021,.3,'brush')
            for j,k in [(1.5,2),(2,1),(3.5,3)]:
                tone(a+j*beat,notes[k]+12,.56,.023,-.22)
for a,b in [(4.64,6.18),(11.5,14.44),(35.48,36.95),(42.9,44.99),(58.44,62.99)]:
    lo=int((a-.14)*sr);hi=int(b*sr)
    bed[lo:hi]*=np.clip((a-np.arange(lo,hi)/sr)/.14,0,1)[:,None]
for i in [38,54,57,61,64]:tone(88.5,i,1.46,.046)
sf.write('work/pulse.wav',bed,sr)
bed*=0
for a,n in [(12.79,74),(36.625,76),(36.79,81),(58.79,66),(59.625,69),(60.75,74),(80.5,78),(87.625,81)]:
    tone(a,n,.38,.076)
    tone(a,0,.06,.06,style='brush')
tone(35.96,0,.17,.12,style='kick')
tone(35.96,0,.09,.085,style='brush')
for a in [14.5,31.92,45,54.5,69,82.5]:
    tone(a,0,.25,.075,style='kick')
sf.write('work/foley.wav',bed,sr)
