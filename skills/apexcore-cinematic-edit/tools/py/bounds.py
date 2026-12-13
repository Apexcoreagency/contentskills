import json, os, subprocess, numpy as np
WORK=os.environ.get("WORK",".")
P=json.load(open("pieces.json")); SR=16000; cache={}
def aud(c):
    if c not in cache:
        pcm=subprocess.run(['ffmpeg','-v','error','-i',f'{WORK}/src/clip_{c}.mp4','-ac','1','-ar',str(SR),'-f','s16le','-'],capture_output=True).stdout
        cache[c]=np.frombuffer(pcm,np.int16).astype(np.float32)/32768
    return cache[c]
def db(a,t0,t1):
    x=a[max(0,int(t0*SR)):int(t1*SR)]; return 20*np.log10(np.sqrt(np.mean(x**2))+1e-9) if len(x) else -99
for i,p in enumerate(P):
    a=aud(p["clip"]); sp=db(a,p["in"],p["out"])
    o=db(a,p["out"]-0.03,p["out"]+0.03); n=db(a,p["in"]-0.03,p["in"]+0.03)
    flag=("OUT-LOUD " if o>sp-12 else "")+("IN-LOUD" if n>sp-12 else "")
    if flag: print(i,p["tag"],p["clip"][:4],p["in"],p["out"],f"speech {sp:.0f} in {n:.0f} out {o:.0f}",flag, " ".join(w["w"] for w in p["words"])[-40:])
