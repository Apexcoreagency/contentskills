# split pieces at internal silences (>0.40 s below speech-30 dB), keep 0.12 s margins
import json, os, subprocess, numpy as np
WORK=os.environ.get("WORK","..")
P=json.load(open("pieces.json")); SR=16000; cache={}
def aud(c):
    if c not in cache:
        pcm=subprocess.run(['ffmpeg','-v','error','-i',f'{WORK}/src/clip_{c}.mp4','-ac','1','-ar',str(SR),'-f','s16le','-'],capture_output=True).stdout
        cache[c]=np.frombuffer(pcm,np.int16).astype(np.float32)/32768
    return cache[c]
H=0.02; out=[]; MIN=0.40; M=0.12
for p in P:
    if p["tag"]=="next": out.append(p); continue
    a=aud(p["clip"]); i0,i1=int(p["in"]*SR),int(p["out"]*SR)
    fr=a[i0:i1][:((i1-i0)//int(H*SR))*int(H*SR)].reshape(-1,int(H*SR))
    rms=20*np.log10(np.sqrt((fr**2).mean(1))+1e-9)
    thr=np.percentile(rms,90)-30
    quiet=rms<thr; cuts=[]; j=0
    while j<len(quiet):
        if quiet[j]:
            k=j
            while k<len(quiet) and quiet[k]: k+=1
            if (k-j)*H>=MIN and j>0 and k<len(quiet): cuts.append((p["in"]+j*H+M, p["in"]+k*H-M))
            j=k
        else: j+=1
    segs=[]; st=p["in"]
    for c0,c1 in cuts: segs.append((st,c0)); st=c1
    segs.append((st,p["out"]))
    if len(segs)>1: print(p["tag"], " ".join(f"{x:.2f}-{y:.2f}" for x,y in segs))
    ov=lambda w,x,y: min(w["e"],y)-max(w["s"],x)
    for si,(x,y) in enumerate(segs):
        dist=lambda w,k: 0 if segs[k][0]<=(w["s"]+w["e"])/2<=segs[k][1] else min(abs((w["s"]+w["e"])/2-segs[k][0]),abs((w["s"]+w["e"])/2-segs[k][1]))
        ws=[w for w in p["words"] if min(range(len(segs)),key=lambda k: dist(w,k))==si]
        ws=[dict(w,s=max(w["s"],x),e=min(w["e"],y)) for w in ws]
        out.append({**p,"in":round(x,3),"out":round(y,3),"words":ws})
out=[p for p in out if p["out"]-p["in"]>0.12]
# pieces without words get merged words-less (breath) — keep, they carry sound
t=0
for p in out:
    p["t0"]=round(t,3)
    for w in p["words"]:
        w["ts"]=round(t+w["s"]-p["in"],3); w["te"]=round(t+w["e"]-p["in"],3)
    t+=p["out"]-p["in"]
print(len(P),"->",len(out),"total %.2f"%t)
json.dump(out,open("pieces.json","w"),indent=1)
