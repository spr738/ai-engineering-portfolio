"""Greedy bounding-box matching for annotated defect images."""
import json
from pathlib import Path
from vision import detect,read_pgm

def iou(a,b):
    ax,ay,aw,ah=(a[k] for k in ("x","y","width","height"))
    bx,by,bw,bh=(b[k] for k in ("x","y","width","height"))
    inter=max(0,min(ax+aw,bx+bw)-max(ax,bx))*max(0,min(ay+ah,by+bh)-max(ay,by))
    return inter/(aw*ah+bw*bh-inter) if aw*ah+bw*bh>inter else 0

def score(pred,truth,threshold=.5):
    remaining=list(truth);tp=0
    for p in pred:
        if not remaining: break
        j=max(range(len(remaining)),key=lambda i:iou(p,remaining[i]))
        if iou(p,remaining[j])>=threshold:
            tp+=1;remaining.pop(j)
    fp=len(pred)-tp;fn=len(remaining)
    return {"tp":tp,"fp":fp,"fn":fn,"precision":tp/max(1,tp+fp),"recall":tp/max(1,tp+fn)}

if __name__=="__main__":
    image=read_pgm(Path(__file__).with_name("sample.pgm"))
    truth=[{"x":1,"y":1,"width":2,"height":2}]
    print(json.dumps(score(detect(image),truth),indent=2))
