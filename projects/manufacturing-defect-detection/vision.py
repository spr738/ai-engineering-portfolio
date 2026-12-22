"""Detect dark connected regions in portable grayscale PGM images."""
import json
from collections import deque
from pathlib import Path

def detect(image,threshold=80,min_area=4):
    if not image or not image[0] or any(len(row)!=len(image[0]) for row in image):
        raise ValueError("Expected rectangular grayscale image")
    h,w=len(image),len(image[0])
    seen=set(); boxes=[]
    for y in range(h):
        for x in range(w):
            if (x,y) in seen or image[y][x]>=threshold: continue
            q=deque([(x,y)]);seen.add((x,y));points=[]
            while q:
                a,b=q.popleft();points.append((a,b))
                for c,d in ((a-1,b),(a+1,b),(a,b-1),(a,b+1)):
                    if 0<=c<w and 0<=d<h and (c,d) not in seen and image[d][c]<threshold:
                        seen.add((c,d));q.append((c,d))
            if len(points)>=min_area:
                xs,ys=zip(*points)
                boxes.append({"x":min(xs),"y":min(ys),"width":max(xs)-min(xs)+1,
                              "height":max(ys)-min(ys)+1,"area":len(points)})
    return boxes

def read_pgm(path):
    text=Path(path).read_text(encoding="ascii")
    words=" ".join(line.split("#",1)[0] for line in text.splitlines()).split()
    if words[0]!="P2" or int(words[3])!=255: raise ValueError("Use ASCII P2 PGM with max 255")
    w,h=map(int,words[1:3]);v=list(map(int,words[4:]))
    if len(v)!=w*h: raise ValueError("Invalid image size")
    return [v[i:i+w] for i in range(0,len(v),w)]
if __name__=="__main__":
    import sys
    print(json.dumps(detect(read_pgm(sys.argv[1] if len(sys.argv)>1 else Path(__file__).with_name("sample.pgm"))),indent=2))
