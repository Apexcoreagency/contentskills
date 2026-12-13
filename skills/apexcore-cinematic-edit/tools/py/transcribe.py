"""Word-level transcripts for every clip in $WORK/src/clip_*.mp4 -> $WORK/tx/clip_*.json.
Needs: pip install faster-whisper (model small.en, CPU int8 is fine). Audio is decoded with ffmpeg
(PyAV in some faster-whisper builds breaks on phone recordings)."""
import os, json, glob, subprocess, numpy as np
from faster_whisper import WhisperModel
WORK=os.environ.get("WORK","."); os.makedirs(f"{WORK}/tx",exist_ok=True)
PROMPT=os.environ.get("TX_PROMPT","n8n, automation, WhatsApp, ApexCore, Make.com, Zapier.")
m=WhisperModel("small.en",device="cpu",compute_type="int8",cpu_threads=4)
for f in sorted(glob.glob(f"{WORK}/src/clip_*.mp4")):
    out=f"{WORK}/tx/"+os.path.basename(f)[:-4]+".json"
    if os.path.exists(out): continue
    pcm=subprocess.run(['ffmpeg','-v','error','-i',f,'-ac','1','-ar','16000','-f','s16le','-'],capture_output=True).stdout
    a=np.frombuffer(pcm,np.int16).astype(np.float32)/32768.0
    segs,_=m.transcribe(a,word_timestamps=True,language="en",vad_filter=False,initial_prompt=PROMPT)
    json.dump([{"start":s.start,"end":s.end,"text":s.text,"words":[{"w":w.word,"s":w.start,"e":w.end,"p":w.probability} for w in s.words]} for s in segs],open(out,"w"),indent=1)
    print("done",f,flush=True)
