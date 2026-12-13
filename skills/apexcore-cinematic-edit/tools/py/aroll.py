import json, os, subprocess
WORK=os.environ.get("WORK",".")
P=json.load(open("pieces.json"))
# per-clip framing: base zoom, vertical bias (0=top,1=bottom of available range)
FR={"E8F809F4":(1.22,1.0),"289FED78":(1.22,1.0),"B75EC898":(1.22,1.0),"92ADFF92":(1.22,1.0),
    "41AFB55A":(1.22,1.0),"0521CECD":(1.22,1.0),"F66A3F2D":(1.22,1.0),"7F3C1355":(1.22,1.0)}
PUNCH={"hook":0,"hookq":1,"tool":1,"mess":1,"mess2":1,"habit":1,"tools":0,"cta":0,"intro":0,"runs2":1}
inputs=[];fc=[];prev=None;alt=0
for i,p in enumerate(P):
    z,bias=FR[p["clip"]]
    if p["clip"]==prev: alt^=1
    else: alt=0
    prev=p["clip"]
    if PUNCH.get(p["tag"])==1 or (alt and p["tag"] not in PUNCH): z*=1.12
    if p["tag"]=="hook": z,bias=1.1,1.0
    if p["tag"]=="hookq": z,bias=1.45,0.9
    D=round((p["out"]-p["in"])*30)/30  # whole frames, so video, audio and captions stay in sync
    inputs+=["-ss",f"{p['in']:.4f}","-t",f"{D+0.2:.4f}","-i",f"{WORK}/src/clip_{p['clip']}.mp4"]
    zt=f"{z:.3f}"
    fc.append(f"[{i}:v]setpts=PTS-STARTPTS,crop=w='iw/{zt}':h='ih/{zt}':x='(iw-ow)/2':y='(ih-oh)*{bias}',scale=1080:1920,setsar=1,fps=30,tpad=stop_mode=clone:stop=3,trim=end_frame={round(D*30)},format=yuv420p[v{i}];"
              f"[{i}:a]asetpts=PTS-STARTPTS,aresample=48000,afade=t=in:d=0.012,afade=t=out:st={D-0.02:.3f}:d=0.02[a{i}]".replace('afade=t=in','apad,atrim=end='+f'{D:.4f}'+',afade=t=in'))
n=len(P)
fc.append("".join(f"[v{i}][a{i}]" for i in range(n))+f"concat=n={n}:v=1:a=1[v][a]")
cmd=["ffmpeg","-v","error","-y",*inputs,"-filter_complex",";".join(fc),"-map","[v]","-map","[a]","-c:v","libx264","-crf","15","-preset","medium","-c:a","pcm_s16le","aroll.mov"]
subprocess.run(cmd,check=True); print("ok")
