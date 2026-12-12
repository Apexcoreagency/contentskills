import json, numpy as np
exec(open("bounds.py").read().split("for i,p in enumerate(P):")[0])
allw={}
for c in set(p["clip"] for p in P):
    allw[c]=[w for s in json.load(open(f"{WORK}/tx/clip_{c}.json")) for w in s["words"]]
for i,p in enumerate(P):
    a=aud(p["clip"]); sp=db(a,p["in"],p["out"]); thr=sp-18
    lvl=lambda t: db(a,t-0.015,t+0.015)
    # next excluded word start limit
    lastw=p["words"][-1]["s"]
    nxt=[w["s"] for w in allw[p["clip"]] if w["s"]>lastw+0.01]
    lim=min(nxt)+0.05 if nxt else 99
    ts=[round(p["out"]+d,3) for d in np.arange(-0.04,0.36,0.01) if p["out"]+d<lim]
    q=[t for t in ts if lvl(t)<thr]
    no=q[0] if q else min(ts,key=lvl)
    firstw=p["words"][0]["s"]
    prv=[w["e"] for w in allw[p["clip"]] if w["e"]<firstw-0.01]
    lim2=max(prv)-0.05 if prv else -1
    ts=[round(p["in"]-d,3) for d in np.arange(-0.03,0.31,0.01) if p["in"]-d>max(lim2,0)]
    q=[t for t in ts if lvl(t)<thr]
    ni=q[0] if q else min(ts,key=lvl) if ts else p["in"]
    if abs(no-p["out"])>0.005 or abs(ni-p["in"])>0.005:
        print(i,p["tag"],f'in {p["in"]}->{ni} ({lvl(ni):.0f})  out {p["out"]}->{no} ({lvl(no):.0f}) sp {sp:.0f}')
    p["in"],p["out"]=float(ni),float(no)
t=0
for p in P:
    p["t0"]=round(t,3)
    for w in p["words"]:
        w["ts"]=round(t+w["s"]-p["in"],3); w["te"]=round(t+w["e"]-p["in"],3)
    t+=p["out"]-p["in"]
print("total",round(t,2))
json.dump(P,open("pieces.json","w"),indent=1)
