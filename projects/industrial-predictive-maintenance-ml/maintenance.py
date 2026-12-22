"""Train a small logistic failure classifier on synthetic machine runs."""
import argparse, json, math, random
from pathlib import Path

def dataset(seed=12, machines=80):
    r=random.Random(seed)
    rows=[]
    for machine in range(machines):
        bias=r.gauss(0,.4)
        for t in range(12):
            vibration=max(0,r.gauss(2.5+0.06*t+bias,.65))
            temp=r.gauss(48+0.5*t,3)
            prob=sigmoid(-7+1.25*vibration+.065*(temp-40))
            rows.append({"machine":machine,"vibration":vibration,"temperature":temp,"failure":int(r.random()<prob)})
    return rows

def sigmoid(z):
    return 1/(1+math.exp(-max(-40,min(40,z))))

def features(row):
    return [1,(row["vibration"]-3)/1.0,(row["temperature"]-50)/5.0]

def train(rows):
    w=[0.,0.,0.]
    for _ in range(500):
        g=[0.,0.,0.]
        for row in rows:
            x=features(row)
            e=sigmoid(sum(a*b for a,b in zip(w,x)))-row["failure"]
            for j in range(3): g[j]+=e*x[j]
        w=[a-.1*(b/len(rows)+(.01*a if j else 0)) for j,(a,b) in enumerate(zip(w,g))]
    return w

def evaluate(rows,w,threshold=.5):
    tp=fp=tn=fn=0
    for r in rows:
        p=sigmoid(sum(a*b for a,b in zip(w,features(r))))>=threshold
        if p and r["failure"]: tp+=1
        elif p: fp+=1
        elif r["failure"]: fn+=1
        else: tn+=1
    return {"tp":tp,"fp":fp,"tn":tn,"fn":fn,"precision":tp/max(1,tp+fp),"recall":tp/max(1,tp+fn)}

def demo():
    rows=dataset()
    train_rows=[r for r in rows if r["machine"]<60]
    test_rows=[r for r in rows if r["machine"]>=60]
    w=train(train_rows)
    return {"weights":w,"holdout":evaluate(test_rows,w),"machines_held_out":20}
if __name__=="__main__": print(json.dumps(demo(),indent=2))
