import json, os
WORK=os.environ.get("WORK",".")  # project folder with src/ (clips) and tx/ (transcripts)
EDL = [
 ("E8F809F4", 0.00, 6.95, "hook"),
 ("E8F809F4", 11.45, 13.10, "hookq"),
 ("E8F809F4", 14.90, 21.80, "q"),
 ("7F3C1355", 4.85, 6.45, "dont"),
 ("7F3C1355", 7.30, 8.95, "dont"),
 ("7F3C1355", 9.55, 14.90, "save"),
 ("F66A3F2D", 0.35, 6.10, "intro"),
 ("E8F809F4", 24.40, 34.95, "every"),
 ("E8F809F4", 36.30, 43.95, "client"),
 ("E8F809F4", 44.75, 52.00, "running"),
 ("289FED78", 0.00, 2.80, "build"),
 ("289FED78", 16.05, 18.05, "boring"),
 ("289FED78", 18.35, 27.70, "tool"),
 ("289FED78", 30.55, 31.30, "runs"),
 ("289FED78", 33.20, 39.60, "runs"),
 ("289FED78", 40.95, 43.30, "runs2"),
 ("B75EC898", 0.00, 3.95, "cust"),
 ("B75EC898", 4.55, 12.75, "complaint"),
 ("B75EC898", 15.78, 22.22, "leak"),
 ("92ADFF92", 0.00, 7.40, "staff"),
 ("92ADFF92", 7.90, 12.95, "staff2"),
 ("92ADFF92", 13.50, 14.10, "mess"),
 ("92ADFF92", 21.05, 25.55, "mess"),
 ("92ADFF92", 19.50, 20.60, "mess2"),
 ("41AFB55A", 3.70, 6.60, "paper"),
 ("41AFB55A", 9.25, 10.45, "paper"),
 ("41AFB55A", 14.85, 15.95, "paper"),
 ("41AFB55A", 17.75, 34.30, "map"),
 ("41AFB55A", 35.20, 45.60, "drawn"),
 ("41AFB55A", 51.45, 59.90, "pick"),
 ("0521CECD", 0.00, 7.60, "tools"),
 ("0521CECD", 8.45, 9.50, "habit"),
 ("0521CECD", 14.40, 23.45, "habit"),
 ("F66A3F2D", 6.25, 9.05, "cta"),
]
FIX = {"d2":"the tool","D2":"the tool","stuff.":"staff.","stuff":"staff","processes.":"process.","make":"Make",
       "Ajakai":"Ajakaye","Pita":"Peter","stops":"stuff","deceive":"keep"}
GAP=0.38; PRE=0.10; POST=0.16
pieces=[]
for clip,a,b,tag in EDL:
    words=[w for s in json.load(open(f"{WORK}/tx/clip_{clip}.json")) for w in s['words'] if w['s']>=a-0.05 and w['s']<b-0.05]
    groups=[[words[0]]]
    for w in words[1:]:
        (groups[-1].append(w) if w['s']-groups[-1][-1]['e']<=GAP else groups.append([w]))
    for g in groups:
        s=max(a, g[0]['s']-PRE) if g is groups[0] else g[0]['s']-PRE
        e=min(b, g[-1]['e']+POST) if g is groups[-1] else g[-1]['e']+POST
        pieces.append({"clip":clip,"in":round(s,3),"out":round(e,3),"tag":tag,
          "words":[{"w":FIX.get(w['w'].strip(),w['w'].strip()),"s":w['s'],"e":w['e']} for w in g]})
t=0
for p in pieces:
    p["t0"]=round(t,3); t+=p["out"]-p["in"]
    for w in p["words"]:
        w["ts"]=round(p["t0"]+w["s"]-p["in"],3); w["te"]=round(p["t0"]+w["e"]-p["in"],3)
json.dump(pieces,open("pieces.json","w"),indent=1)
print("pieces",len(pieces),"total %.2f"%t)
for p in pieces: print(f'{p["t0"]:6.2f} {p["tag"]:9} {p["clip"][:4]} {p["in"]:6.2f}-{p["out"]:6.2f} ', " ".join(w["w"] for w in p["words"]))
