import json, re
P=json.load(open("pieces.json"))
W=[]
for pi,p in enumerate(P):
    for w in p["words"]:
        w=dict(w); w["pi"]=pi
        if w["w"].startswith(".") and W: W[-1]["w"]+=w["w"]; W[-1]["te"]=w["te"]; continue
        W.append(w)
STOP=set("a an the to of and or i you your it is are be do does for in on at that this which who what with my me we they their them there here so as but if just like will would can have has had i'm you've that's don't doesn't not when how where whatever every very going use want wants actually probably only might needs need after about take see, now, okay, that what".split())
PRI=["business?","business,","business.","business","automate","automation.","automation","understand","question","question,","question.","tool","easiest","building.","runs.","customers","complaint,","leaking","opportunities","money","staff.","smarter.","smart","messy","mess.","faster","paper.","diary,","notepad,","flow","hurts,","hurting","problems.","tools","habit","change.","change,","n8n","n8n,","Zapier,","whatever.","boring","running","save","end","yet.","yet","first,","comfortable","brand,","Peter","systems,","everybody","nobody","honest,"]
GOLD={"business?","mess.","leaking","habit","boring","hurts,","problems.","yet.","smarter.","easiest"}
BLUE={"n8n","n8n,"}
def clean(w): return w.strip()
groups=[];cur=[]
for i,w in enumerate(W):
    if cur and (len(cur)>=4 or w["pi"]!=cur[-1]["pi"] or w["ts"]-cur[-1]["te"]>0.3 or re.search(r"[,.?!]$",cur[-1]["w"])):
        groups.append(cur);cur=[]
    cur.append(w)
groups.append(cur)
out=[]
for g in groups:
    ws=[x["w"] for x in g]
    def score(k):
        w=ws[k]; lw=w.lower()
        s=len(re.sub(r"\W","",w))
        if lw.strip(",.?") in STOP or lw in STOP: s-=20
        if w in PRI or lw in PRI: s+=30
        return s
    k=max(range(len(ws)),key=score)
    key=ws[k]
    col="gold" if key in GOLD else "blue" if key in BLUE else "white"
    out.append({"words":[{"w":x["w"],"ts":x["ts"],"te":x["te"]} for x in g],"k":k,"col":col})
# collage name group
for i,g in enumerate(out):
    if any(w["w"].startswith("Ajakaye") for w in g["words"]):
        g2=out[i+1]; pw=[w for w in g2["words"] if w["w"]=="Peter"]
        g["words"]=g["words"]+pw; g2["words"]=[w for w in g2["words"] if w["w"]!="Peter"]
        g["k"]=len(g["words"])-2; g["collage"]="AJAKAYE PETER"; g["col"]="white"
        g2["k"]=max(range(len(g2["words"])),key=lambda j:len(g2["words"][j]["w"])); break
out=[g for g in out if g["words"]]
# group end = next group's start (cap linger at +0.6s after last word)
for i,g in enumerate(out):
    nxt=out[i+1]["words"][0]["ts"] if i+1<len(out) else g["words"][-1]["te"]+0.6
    g["t0"]=max(0,g["words"][0]["ts"]-0.04); g["t1"]=min(nxt-0.02, g["words"][-1]["te"]+0.6)
json.dump(out,open("groups.json","w"))
print(len(out))
for g in out[:400]:
    print(f'{g["t0"]:6.2f}', " ".join(("["+w["w"]+"]" if j==g["k"] else w["w"]) for j,w in enumerate(g["words"])), g["col"] if g["col"]!="white" else "")
