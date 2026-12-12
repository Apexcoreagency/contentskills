"""Fit a generated music track to the cut by repeating whole bars (no time-stretching).
Usage: python extend_music.py in.mp3 out.wav BAR_SECONDS "X1:BARS1,X2:BARS2"
  e.g. python extend_music.py el_music.mp3 music_fit.wav 3.2 "70:2,120:4"
Each X:N repeats the N bars that end at X seconds (in the original track), so everything after X shifts
later by N*BAR. Splices go in steady sections, never across a drop. Find the bar length with
bar_length() below (onset autocorrelation); ElevenLabs Music tracks are usually on a clean tempo.
Plan the shifts so the track's drop lands just before the line you want to hit, and the outro on the last idea."""
import sys, subprocess, wave, numpy as np
SR=44100
def load(p):
    pcm=subprocess.run(['ffmpeg','-v','error','-i',p,'-ac','2','-ar',str(SR),'-f','s16le','-'],capture_output=True).stdout
    return np.frombuffer(pcm,np.int16).astype(np.float32).reshape(-1,2)/32768
def bar_length(a,t0=40,t1=89,hop=128):
    m=a.mean(1)[int(t0*SR):int(t1*SR)]
    fr=np.array([np.sum(m[i:i+512]**2) for i in range(0,len(m)-512,hop)]); on=np.maximum(0,np.diff(np.log(fr+1e-7))); on-=on.mean()
    ac=np.correlate(on,on,'full')[len(on)-1:]; lags=np.arange(len(ac))*hop/SR
    k=(lags>1.5)&(lags<4.5); return lags[k][np.argmax(ac[k])]
def splice(x,X,L,xf=int(0.03*SR)):
    X=int(X*SR); rep=x[X-L:X]; head=x[:X]; tail=x[X:]
    f=np.sqrt(np.linspace(0,1,xf))[:,None]; g=np.sqrt(1-np.linspace(0,1,xf))[:,None]
    o=np.concatenate([head[:-xf],head[-xf:]*g+rep[:xf]*f,rep[xf:]])
    return np.concatenate([o[:-xf],o[-xf:]*g+tail[:xf]*f,tail[xf:]])
if __name__=="__main__":
    a=load(sys.argv[1]); bar=float(sys.argv[3]) if len(sys.argv)>3 else bar_length(a); print("bar",bar)
    cuts=sorted([(float(p.split(':')[0]),int(p.split(':')[1])) for p in sys.argv[4].split(',')],reverse=True)
    for X,n in cuts: a=splice(a,X,int(round(n*bar*SR)))   # latest splice first so earlier times stay valid
    with wave.open(sys.argv[2],"wb") as w:
        w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes((np.clip(a,-1,1)*32767).astype(np.int16).tobytes())
    print("length",len(a)/SR)
