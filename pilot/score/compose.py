# /// script
# requires-python = ">=3.9,<3.13"
# dependencies = ["numpy==2.0.2", "scipy==1.13.1"]
# ///
"""Paper Circuit, an original 50-second score. Rebuild with uv run compose.py."""
import math
from pathlib import Path
import wave

import numpy as np
from scipy.signal import butter, sosfilt, fftconvolve

sr = 48000
length = 50
rng = np.random.default_rng(12262026)
out = np.zeros((sr*length, 2))
room = np.zeros_like(out)
tau = 2*np.pi
sin = np.sin

def clock(d):
    return np.arange(round(sr*d))/sr

def hz(n):
    return 440*2**((n-69)/12)

def filt(x, freq, kind="lowpass", order=2):
    return sosfilt(butter(order, freq, btype=kind, fs=sr, output="sos"), x, axis=0)

def air(t, lo, hi):
    a = filt(rng.normal(size=len(t)), (lo,hi), "bandpass")
    return a / np.sqrt(np.mean(a*a))

def edge(t, attack=.005, release=.025):
    return (1-np.exp(-t/attack))*np.minimum(1,(t[-1]-t)/release)**1.5

def play(x, at, v, pan=0., send=.12):
    start = round(at*sr)
    stop = min(start+len(x),len(out))
    if stop <= 0 or start >= len(out): return
    data = x[max(0,-start):stop-start,None] * (v * np.array([math.sqrt(1-pan),math.sqrt(1+pan)]))
    target = slice(max(start,0),stop)
    out[target] += data
    room[target] += send * data

def key(at, n, v=.1, pan=0., long=1.5, soft=.5):
    # Tuned, damped tines. Higher partials decay more rapidly than the fundamental.
    t = clock(long)
    x = tau*hz(n)*t
    decay = np.exp(-t*(2.9 - soft*1.2)*(hz(n)/330)**.18)
    fm = sin(2.003*x)*np.exp(-t*15)*(.36-.3*soft)
    damp = np.exp(-t*4)
    tone = sin(x+fm) + .22*sin(x*1.0015) + .20*sin(x*2.003+fm)*damp**.35
    tone += .15*sin(x*3.002)*damp**.85 + .055*sin(x*4.112)*damp**2
    tap = air(t,380,1860)*np.exp(-t*65)*.052
    env = edge(t,.0018+.007*soft,min(.29,long*.36))
    play((tone*decay+tap)*env,at,v,pan,.43)
    if n>=60:
        play(tone*decay*env,at+.375,.115*v,-pan*.7,.6)

def bow(at,n,duration,v,pan):
    # Slow ensemble detuning with a soft spectral envelope and independent bow attacks.
    t=clock(duration+.83)
    env=np.interp(t,[0,.28,.68,duration,duration+.83],[0,.6,1,.78,0])**1.3
    for side in (-1,1):
        x=tau*hz(n)*(1+side*.0012)*t
        x+=.11*sin(t*tau*4.2+rng.uniform(0,tau))+.26*sin(t*tau*.67)
        sig=sin(x)+.21*sin(2*x)+.115*sin(3*x)+.033*sin(4*x)
        play(sig*env,at,.51*v,np.clip(pan+side*.42,-.96,.96),.52)

def bass(at,n,dur,v):
    t=clock(dur)
    x=tau*hz(n)*(t+.0006*(1-np.exp(-30*t)))
    tone=sin(x)+.32*sin(2*x+.18)+.12*sin(3*x+.1)+.065*sin(4*x)*np.exp(-9*t)
    env=edge(t,.024,.11)*np.exp(-t*1.1)
    play(tone*env,at,v,0,0)

def thud(at,v):
    t=clock(.47)
    x=tau*(53*t+1.14*(1-np.exp(-47*t))+.21*(1-np.exp(-300*t)))
    sig=sin(x)*np.exp(-t*11)+.08*air(t,500,2300)*np.exp(-t*73)
    play(sig*edge(t,.0018),at,v,0,.012)

def click(at,v,pan=.15,pitch=1):
    t=clock(.096)
    sig=air(t,870,4900)*np.exp(-100*t)
    sig+=sin(t*tau*750*pitch)*np.exp(-t*104)+sin(t*tau*1276*pitch)*np.exp(-160*t)
    sig+=.44*sin(t*tau*326*pitch)*np.exp(-t*55)
    play(sig*edge(t,.0004),at,v,pan,.20)

def brush(at,v,pan,dur=.087):
    t=clock(dur)
    sig=(air(t,4810,8420)+.6*air(t,2490,4120))*edge(t,.006)*np.exp(-5*t/dur)
    play(sig,at,v,pan,.115)

def flip(at,side):
    # Fluttering paper and two mechanical ticks.
    t=clock(.42)
    for k in (-1,1):
        sig=.52*air(t,300,1050)+.15*air(t,1500,3600)+.09*air(t,5200,8400)
        env=np.exp(-((t-.197-.031*k)/.083)**2)*(.76+.24*sin(t*114))
        play(sig*env,at-.21,.060,k*.69*side,.35)
    click(at+.012,.057,.3*side)
    click(at+.045,.027,.4*side,.8)

def sweep(at,dur=.64,mass=1):
    t=clock(dur)
    for k in (-1,1):
        env=np.sin(t/dur*np.pi*.98)**2 * t/dur
        noise=.13*air(t,1300,3300)+.42*air(t,320,920)+.35*air(t,135,260)
        play(noise*env,at-dur*.76+k*.04,.14*mass,k*.65,.31)
    t=clock(.8)
    play((sin(tau*73.42*t)+.55*sin(tau*146.83*t))*edge(t,.009)*np.exp(-6*t),at,.085*mass,0,.22)

# time, bass, upper voicing (low to high), accompaniment strength
# First statement in D minor, then enter a suspended passage at the system diagram.
# From the reveal at 35, rotate the same four-note motif into the relative major.
changes = [
(0,38,[53,57,60,64],.88), (2,34,[53,57,60,62],.88), (4,36,[52,55,60,62],.82),
(5,38,[53,57,60,64],1.0), (7,34,[53,57,60,62],1.0), (9,31,[53,57,58,62],.96),
(11,29,[52,57,60,65],1.09), (13,36,[52,55,62,67],.92),
(15,38,[50,57,60,64],.72), (18,34,[53,57,60,62],.8), (20,31,[53,57,58,62],.82),
(22,38,[53,57,60,64],.87), (24,34,[53,57,60,65],.98), (26,36,[52,55,60,62],.82),
(27,33,[53,57,60,65],.85), (29,34,[53,57,60,62],.89), (31,38,[53,57,60,64],.93),
(33,36,[52,55,60,62],.99), (35,29,[52,57,60,67],1.12), (37,36,[52,55,60,62],1),
(39,38,[53,57,60,64],.88), (41,34,[53,57,60,62],.83), (43,31,[53,57,58,62],.79),
(45,36,[52,55,60,62],.72), (46,36,[52,55,57,62],.8), (48,29,[53,57,60,67],.97)]
for idx,(at,root,notes,v) in enumerate(changes):
    d=changes[idx+1][0]-at if idx+1<len(changes) else 2
    sparse=15<=at<24
    for j,n in enumerate(notes):
        if j!=2 or not sparse:
            bow(at-.08,n,d,.028*v,(j-1.5)*.18)
        key(at+.013*j,n,.046*v*(1-.066*j),-.33+.19*j,d+.39,.89)
    bass(at+.023,root,min(1.26,d-.10),v*.153)
    if d>1 and at<48:
        bass(at+1.26,root+(12 if idx%3==2 else 0),.48,.085*v)
    # Interlocking hand-played syncopations, trading left and right.
    if 4<=at<15 or 24<=at<45:
        pattern=[(.375,1),(.76,2),(1.11,0),(1.51,3),(1.77,2)]
        if idx%2: pattern=[(.31,2),(.635,1),(.90,3),(1.39,2),(1.76,1)]
        for j,(dt,k) in enumerate(pattern):
            if dt > d-.16: continue
            key(at+dt+rng.uniform(-.009,.009),notes[k],.046*v*(1-.08*j),(-1)**j*.41,.55,.31)
    if sparse:
        for j in range(round(d*2)):
            key(at+.26+j*.5,notes[[0,2,1,3,2,1][j]],.042*v,(j%2-.5)*.95,.56,.61)

# Leitmotif and its inversion, deliberately gapped for the voiceover.
melody=[
(.01,69,.105),( .74,67,.060),(1.13,64,.064),(2.26,65,.081),(3.02,62,.074),(4.28,60,.052),
(5.0,65,.099),(5.77,69,.062),(6.28,72,.071),(7.37,69,.057),(8.00,65,.071),
(9.26,62,.077),(10.14,65,.062),(10.52,67,.056),(11,69,.106),(11.73,72,.068),
(12.27,67,.080),(13.12,64,.069),(14.02,62,.062),
(15,57,.061),(16.75,64,.045),(18,65,.070),(19.51,62,.052),
(20.77,58,.056),(22,60,.065),(22.77,64,.058),(24,69,.078),(24.75,65,.065),(25.27,62,.057),
(26.25,67,.049),(27,65,.081),(28.25,60,.053),(29.04,62,.072),(30.38,65,.048),
(31.25,69,.074),(32.01,64,.055),(32.76,65,.057),(33.5,67,.076),
(35,72,.113),(35.76,69,.085),(36.26,67,.071),(37,64,.084),(38.25,60,.053),
(39,65,.067),(40.26,64,.051),(41.25,62,.064),(42,65,.060),(43.27,62,.051),
(44.38,58,.041),(45.26,60,.050),(46.15,64,.059),(46.74,67,.052),
(48,65,.083),(48.18,69,.071),(48.43,72,.083)]
for i,(at,n,v) in enumerate(melody):
    key(at,n,v,-.055+sin(i*2.5)*.17,1.9,.75)

for beat in range(96):
    at=beat*.5
    if at<1 or 14.5<=at<15 or 34.5<=at<35 or 44.5<=at<45.5 or 47.5<=at: continue
    density=.56 if at<5 or 15<=at<22 or 39<=at else 1
    down=at.is_integer()
    if down and (at>=5 or at%2==0):
        thud(at,.193*density)
        if at in [6,10,13,23,25,28,31,36,42]: thud(at+.762,.108*density)
    if not down and at>=4:
        click(at+.013,.037*density,-.14, .68)
        brush(at+.008,.041*density,.14,.16)
    if at>=3:
        brush(at+.254+rng.uniform(-.008,.008),rng.uniform(.026,.043)*density,.33 if down else -.39)
        if beat%4==1 and density==1: brush(at+.395,.022,-.30,.07)
for p in [5,8]: flip(p,1 if p==5 else -1)
for p,level in [(0,.6),(11,.85),(15,.74),(24,.49),(27,.51),(35,1),(39,.42),(48,.82)]:
    sweep(p,.82,level)
for pos in (18,18.74,19.52,20.28,21.21,22,22.86,24,28.12,29.13,30.14,33,39):
    click(pos,.05,.32*sin(pos*4),.74+rng.uniform(0,.3))
click(45.004,.111,.04,.95)
click(45.077,.071,.04,1.14)
thud(48,.173)

# Stereo diffuse room and early returns
for ch in range(2):
    t=clock(1.8)
    ir=air(t,230,4700)*np.exp(-5.1*t)*np.minimum(1,t/.083)
    ir[:int(sr*.026)]=0
    ir*=.63/np.linalg.norm(ir)
    for dt,gain in [(.041,.28),(.076,.18),(.119,.12)]:
        ir[round((dt+ch*.005)*sr)]+=gain
    out[:,ch]+=fftconvolve(.78*room[:,ch]+.22*room[:,1-ch],ir)[:len(out)]

# Remove subsonics and soften quick peaks before calibrating level.
out=filt(out,34,"highpass")
out=.66*np.tanh(1.5*out)
out[:sr//200] *= np.linspace(0,1,sr//200)[:,None]
out[-sr:] *= np.cos(np.linspace(0,np.pi/2,sr))[:,None]**2
out*=10**(-3/20)/np.max(np.abs(out))

def db(a):
    return 20*np.log10(max(a,1e-10))
pcm=np.int16(np.rint(out*32767))
with wave.open(str(Path(__file__).with_name("score.wav")),"wb") as f:
    f.setparams((2,2,sr,0,"NONE","none"))
    f.writeframes(pcm.astype("<i2").tobytes())
for a,b in [(0,5),(5,11),(11,15),(15,27),(27,35),(35,39),(39,48),(48,50),(0,50)]:
    x=out[a*sr:b*sr]
    print(f"{a:2d}-{b:2d} s    peak {db(abs(x).max()):6.2f} dBFS    RMS {db(np.sqrt(np.mean(x**2))):6.2f} dBFS    corr {np.corrcoef(x.T)[0,1]:.3f}")
