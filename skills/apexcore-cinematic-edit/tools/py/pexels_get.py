"""Download free Pexels photos by ID and make a labelled contact sheet to choose from.
Usage: python pexels_get.py OUTDIR ID [ID ...] [--h 2200]
Find IDs with a web search limited to pexels.com (e.g. "pexels photo restaurant queue at counter cashier"):
the ID is the number at the end of each https://www.pexels.com/photo/<slug>-<ID>/ link.
Needs images.pexels.com on the session's network allowlist (Peter's Default cloud environment has it since 2026-12-13).
No account or API key is needed for these direct image URLs. Pexels licence: free for commercial use, no credit needed;
don't use photos where a brand logo is readable, and don't show identifiable people in a bad light."""
import sys, subprocess, os
args=sys.argv[1:]; h=2200
if "--h" in args: i=args.index("--h"); h=int(args[i+1]); del args[i:i+2]
out=args[0]; ids=args[1:]; os.makedirs(out,exist_ok=True); th=[]
for pid in ids:
    f=f"{out}/{pid}.jpg"
    r=subprocess.run(["curl","-sS","-f","-L","-o",f,f"https://images.pexels.com/photos/{pid}/pexels-photo-{pid}.jpeg?auto=compress&cs=tinysrgb&h={h}"])
    if r.returncode: print("failed",pid); continue
    t=f"{out}/_thumb_{pid}.jpg"
    subprocess.run(["ffmpeg","-v","error","-y","-i",f,"-vf",f"scale=320:320:force_original_aspect_ratio=decrease,pad=320:320:(ow-iw)/2:(oh-ih)/2,drawtext=text='{pid}':x=4:y=4:fontsize=18:fontcolor=yellow:box=1:boxcolor=black",t],check=True); th.append(t)
if th:
    n=len(th); cols=min(6,n); rows=(n+cols-1)//cols
    lay="|".join(f"{(k%cols)*320}_{(k//cols)*320}" for k in range(n))
    cmd=["ffmpeg","-v","error","-y"]+sum([["-i",t] for t in th],[])+["-filter_complex","".join(f"[{k}:v]" for k in range(n))+f"xstack=inputs={n}:layout={lay}:fill=black" if n>1 else "null",f"{out}/_sheet.jpg"]
    subprocess.run(cmd,check=True); [os.remove(t) for t in th]; print("sheet",f"{out}/_sheet.jpg")
