"""Item-item cosine recommendations with a held-out interaction per user."""
import json, math
from collections import defaultdict, Counter

def split(rows):
    by=defaultdict(list)
    for user,item,time in rows: by[user].append((time,item))
    train=[];test={}
    for user,events in by.items():
        events.sort()
        train.extend((user,item) for _,item in events[:-1])
        test[user]=events[-1][1]
    return train,test

class Recommender:
    def __init__(self,rows):
        self.users=defaultdict(set); self.items=defaultdict(set)
        for u,i in rows: self.users[u].add(i);self.items[i].add(u)
    def recommend(self,user,k=3):
        seen=self.users.get(user,set()); scores=Counter()
        for a in seen:
            for b,people in self.items.items():
                if b in seen: continue
                scores[b]+=len(self.items[a]&people)/math.sqrt(len(self.items[a])*len(people))
        return [i for i,s in sorted(scores.items(),key=lambda x:(-x[1],x[0]))[:k] if s>0]

def evaluate(rows,k=3):
    train,test=split(rows); model=Recommender(train)
    hits=0;ndcg=0
    for u,item in test.items():
        rec=model.recommend(u,k)
        if item in rec:
            hits+=1;ndcg+=1/math.log2(rec.index(item)+2)
    return {"users":len(test),"recall_at_k":hits/max(1,len(test)),"ndcg_at_k":ndcg/max(1,len(test))}

if __name__=="__main__":
    from pathlib import Path
    rows=json.loads(Path(__file__).with_name("interactions.json").read_text())
    print(json.dumps(evaluate(rows),indent=2))
