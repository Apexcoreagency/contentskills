import json, re
P=json.load(open("pieces.json"))
W=[]
for pi,p in enumerate(P):
    for w in p["words"]:
        w=dict(w); w["pi"]=pi; W.append(w)
STOP=set("a an the to of and or i you your it is are be do does for in on at that this which who what with my me we they their them there here so as but if just like will would can have has had i'm i've you've that's don't when how where very going might want maybe now, now see see, let tell it's here's".split())
RED={"bookmarking","bookmarked.","bookmarked","collecting","collection.","saving","hundreds","20","100"}
GOLD={"boring","better,","faster,","smarter,","difference?","Skill","Master","AUTOMATE","brain?","better","one"}
BLUE={"Claude","automate","Automate","automating","copy","paste?","paste.","tool","tool.","tools","sheets.","customers","replies.","week","task.","workflow","question.","truth","end","result","feed","something.","works.","seven","month","learned","task"}
def bare(w): return re.sub(r"[^\w']","",w).lower()
groups=[];cur=[]
for w in W:
    if cur and (len(cur)>=3 or w["pi"]!=cur[-1]["pi"] or w["ts"]-cur[-1]["te"]>0.3 or re.search(r"[,.?!]$",cur[-1]["w"])):
        groups.append(cur);cur=[]
    cur.append(w)
groups.append(cur)
# avoid single dangling stopword groups: merge into previous if same piece
g2=[]
for g in groups:
    if g2 and len(g)==1 and bare(g[0]["w"]) in STOP and g2[-1][-1]["pi"]==g[0]["pi"] and len(g2[-1])<4: g2[-1]+=g
    else: g2.append(g)
groups=g2
out=[]; ngold=0
for g in groups:
    ws=[x["w"] for x in g]
    def score(k):
        w=ws[k]; b=bare(w); s=len(b)
        if b in STOP: s-=20
        if w in RED or w in GOLD or w in BLUE: s+=15
        if w in GOLD: s+=10
        return s
    k=max(range(len(ws)),key=score)
    if score(k)<=1: k=-1
    key=ws[k] if k>=0 else ""
    col="red" if key in RED else "gold" if key in GOLD else "blue" if key in BLUE else "white"
    out.append({"words":[{"w":x["w"],"ts":x["ts"],"te":x["te"]} for x in g],"k":k,"col":col})
for i,g in enumerate(out):
    nxt=out[i+1]["words"][0]["ts"] if i+1<len(out) else g["words"][-1]["te"]+0.6
    g["t0"]=max(0,g["words"][0]["ts"]-0.04); g["t1"]=min(nxt-0.02, g["words"][-1]["te"]+0.5)
json.dump(out,open("groups.json","w"))
print(len(out), "gold",sum(g["col"]=="gold" for g in out),"red",sum(g["col"]=="red" for g in out),"blue",sum(g["col"]=="blue" for g in out))
for g in out: print(f'{g["t0"]:6.2f}', " ".join(("["+w["w"]+"]" if j==g["k"] else w["w"]) for j,w in enumerate(g["words"])), g["col"] if g["col"]!="white" else "")
