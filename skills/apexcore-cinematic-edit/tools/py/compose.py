import subprocess, sys
import os
R=os.environ.get("WORK","."); V=f"{R}/plates/out"  # rendered plate frame folders live in plates/out/<name>/
# (name, start, end, source) ; source 'seq' = jpg frame dir, else file
B=[("lapA",13.93,17.30),("crowd",28.33,33.60),("shop",42.33,45.67),("runner",48.45,50.28),("clock",55.73,57.67),
   ("wrench",59.10,62.00),("lapC",63.45,66.70),("phone",76.20,84.05),("tap",87.83,94.40),("chairs",94.40,98.77),
   ("cables",105.57,108.23),("notebook",110.93,115.43),("paper",115.43,123.07),("lapB",138.95,142.03),
   ("key",150.15,152.87),("footprints",154.10,158.80)]
MAIN=165.9; TOT=169.1
inp=["-i",f"{R}/edit/aroll.mov"]
fc=["[0:v]eq=saturation=0.84:contrast=1.04:brightness=-0.012,colorbalance=rs=-0.015:bs=0.025:rm=0.01,vignette=angle=PI/5[base0]"]
last="base0"
for i,(n,a,b) in enumerate(B,1):
    if n=="paper": inp+=["-i",f"{R}/plates/paper.mp4"]
    else: inp+=["-framerate","30","-start_number","0","-i",f"{V}/{n}/f%05d.jpg"]
    fc.append(f"[{i}:v]tpad=stop_mode=clone:stop_duration=1,trim=duration={b-a:.3f},setpts=PTS-STARTPTS+{a}/TB,format=yuv420p[b{i}]")
    fc.append(f"[{last}][b{i}]overlay=enable='between(t,{a},{b-0.001})':eof_action=pass[s{i}]"); last=f"s{i}"
k=len(B)+1
inp+=["-framerate","30","-start_number","0","-i",f"{V}/overlay/f%05d.png"]
fc.append(f"[{last}][{k}:v]overlay=eof_action=pass:format=auto,noise=alls=5:allf=t,format=yuv420p,trim=end_frame={round(MAIN*30)}[v]")
m,s=k+2,k+3
AFC=[];AFC.append(f"[0:a]volume=0.7,highpass=f=80,acompressor=threshold=0.08:ratio=3:attack=5:release=120:makeup=1.6,aresample=48000,apad,atrim=duration={TOT},asplit=2[vo][sc]")
AFC.append(f"[1:a]aresample=48000,volume='if(lt(t,24),0.45,if(lt(t,30),0.45-(t-24)/6*0.32,if(lt(t,152),0.13,if(lt(t,156),0.13+(t-152)/4*0.27,0.40))))':eval=frame,afade=t=in:d=0.4,afade=t=out:st={TOT-1.2}:d=1.2,atrim=duration={TOT}[mu]")
AFC.append("[mu][sc]sidechaincompress=threshold=0.02:ratio=6:attack=15:release=400:makeup=1[mud]")
AFC.append(f"[2:a]aresample=48000,volume=0.9[fx]")
AFC.append("[vo][mud][fx]amix=inputs=3:normalize=0:duration=first,loudnorm=I=-14:TP=-1.5:LRA=11,aresample=48000[a]")
out=next((a for a in sys.argv[1:] if a.endswith(".mp4")), f"{R}/out/dont-automate-yet_v4.mp4")  # any arg ending .mp4, so "novideo out.mp4" works too
T=f"{R}/edit"
if "noaudio" not in sys.argv:
    subprocess.run(["ffmpeg","-v","error","-y","-i",f"{R}/edit/aroll.mov","-i",f"{R}/audio/music_v4.wav","-i",f"{R}/audio/sfx_v4.wav","-filter_complex",";".join(AFC),"-map","[a]","-c:a","pcm_s16le",f"{T}/mix.wav"],check=True)
if "novideo" not in sys.argv:
    subprocess.run(["ffmpeg","-v","error","-y",*inp,"-filter_complex",";".join(fc),"-map","[v]","-c:v","libx264","-crf","18","-preset","medium","-pix_fmt","yuv420p","-r","30",f"{T}/main.mp4"],check=True)
    subprocess.run(["ffmpeg","-v","error","-y","-i",f"{R}/plates/endcard.mp4","-vf","fps=30,tpad=stop_mode=clone:stop_duration=0.3,trim=end_frame=96,setsar=1,format=yuv420p","-c:v","libx264","-crf","18","-preset","medium","-pix_fmt","yuv420p","-r","30","-video_track_timescale","15360",f"{T}/end.mp4"],check=True)
    open(f"{T}/list.txt","w").write(f"file '{T}/main.mp4'\nfile '{T}/end.mp4'\n")
    subprocess.run(["ffmpeg","-v","error","-y","-f","concat","-safe","0","-i",f"{T}/list.txt","-c","copy",f"{T}/video.mp4"],check=True)
subprocess.run(["ffmpeg","-v","error","-y","-i",f"{T}/video.mp4","-i",f"{T}/mix.wav","-map","0:v","-map","1:a","-c:v","copy","-c:a","aac","-b:a","192k","-movflags","+faststart",out],check=True)
print("ok",out)
