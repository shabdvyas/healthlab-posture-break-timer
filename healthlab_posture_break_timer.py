"""Posture break planner - schedule simulation (educational)."""
EXERCISES=["Chin tucks x10","Shoulder rolls x10","Chest opener stretch 30s","Standing spinal twist",
           "Hip flexor stretch 30s/side","Wrist circles x10","20-20-20 eye rest","Calf raises x15"]
def schedule(start=9,end=17):
    events=[]; minute=start*60; i=0
    while minute<end*60:
        events.append((minute,"Sit & focus (20 min)")); minute+=20
        if minute>=end*60: break
        events.append((minute,f"Stand + {EXERCISES[i%len(EXERCISES)]} (8 min)")); minute+=8; i+=1
        if minute>=end*60: break
        events.append((minute,"Walk / water (2 min)")); minute+=2
    return events
def ergo_score(checks): 
    score=sum(checks.values())/len(checks)*100
    return score, [k for k,v in checks.items() if not v]
def main():
    ev=schedule()
    print(f"Workday plan: {len(ev)} blocks, {sum(1 for _,e in ev if 'Stand' in e)} stand breaks")
    for m,e in ev[:9]: print(f"  {m//60:02d}:{m%60:02d}  {e}")
    print("  ...")
    checks={"Screen at eye level":True,"Feet flat":True,"Elbows ~90 deg":False,
            "Lumbar support":True,"Monitor arm length away":False,"External keyboard":True}
    score,fix=ergo_score(checks)
    print(f"\nErgonomic score: {score:.0f}/100. Fix next: {', '.join(fix)}")
if __name__=="__main__": main()
