import numpy as np, wave
from scipy.signal import butter, lfilter
SR=48000; DUR=169.1; N=int(SR*DUR); rng=np.random.default_rng(11); sfx=np.zeros((N,2))
def add(at,sig,pan=0.0,g=1.0):
    a=int(at*SR); n=min(len(sig),N-a)
    if n<=0: return
    sfx[a:a+n,0]+=sig[:n]*g*(1-max(0,pan)); sfx[a:a+n,1]+=sig[:n]*g*(1+min(0,pan))
def bp(x,lo,hi): b,a=butter(2,[lo/(SR/2),hi/(SR/2)],'band'); return lfilter(b,a,x)
def whoosh(d=0.55,lo=250,hi=2800):
    n=int(d*SR); x=rng.standard_normal(n); out=np.zeros(n); s=int(0.01*SR)
    for i in range(0,n,s):
        fc=lo+(hi-lo)*(i/n)**1.5; out[i:i+s]=bp(x[i:i+s],max(60,fc*0.5),min(SR/2-200,fc*1.5))
    env=(np.arange(n)/n)**2*np.exp(-((np.arange(n)/n-0.8)**2)*20); return out*env/np.max(np.abs(env))*0.22
def boom():
    n=int(1.4*SR); t=np.arange(n)/SR
    return np.sin(2*np.pi*42*t*(1+0.6*np.exp(-12*t)))*np.exp(-3.2*t)*0.75 + bp(rng.standard_normal(n),80,900)*np.exp(-18*t)*0.25
def tick(f=3200):
    n=int(0.03*SR); t=np.arange(n)/SR; return bp(rng.standard_normal(n),f*0.7,f*1.3)*np.exp(-220*t)*0.5
def drip():
    n=int(0.25*SR); t=np.arange(n)/SR; f=900+1400*np.exp(-30*t); return np.sin(2*np.pi*np.cumsum(f)/SR)*np.exp(-22*t)*0.22
def notif(f1=1320,f2=1760):
    n=int(0.26*SR); t=np.arange(n)/SR; s=np.where(t<0.09,np.sin(2*np.pi*f1*t),np.sin(2*np.pi*f2*t))
    return s*np.exp(-14*t)*0.10*np.minimum(1,t/0.004)
def alert():
    n=int(0.5*SR); t=np.arange(n)/SR; return (np.sin(2*np.pi*740*t)+0.5*np.sin(2*np.pi*1110*t))*np.exp(-7*t)*0.07*np.minimum(1,t/0.005)
def paper():
    n=int(0.09*SR); t=np.arange(n)/SR; return bp(rng.standard_normal(n),1500,6000)*np.exp(-45*t)*0.16
def riser(d=1.2):
    n=int(d*SR); t=np.arange(n)/SR; return bp(rng.standard_normal(n),400,5000)*(t/d)**3*0.18
# B-roll entries: whoosh peaking at the cut
for k,at in enumerate([13.93,28.33,42.33,48.45,55.73,59.10,63.45,76.20,87.83,94.40,105.57,110.93,115.43,138.95,150.15,154.10]):
    add(at-0.44,whoosh(),pan=(-0.3 if k%2 else 0.3))
for at in [6.63,35.40,108.23,152.87]: add(at-0.02,boom())
add(163.2,riser(1.5)*0.6); add(165.88,boom(),g=0.7)
for i in range(4): add(55.80+i*0.5,tick(),pan=0.2,g=0.8)
for at in [88.6,90.9,93.2]: add(at,drip(),g=0.9)
for at in [0.25,1.6,3.6]: add(76.20+at,notif())
add(76.20+4.6,alert())
for j in range(12): add(23.38+j*0.05,paper(),pan=(-0.4+0.07*j))
x=np.clip(sfx,-1,1)
w=wave.open('sfx_v4.wav','wb'); w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes((x*32767).astype(np.int16).tobytes()); w.close(); print("ok")
