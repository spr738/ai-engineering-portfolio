"""Evaluate labelled sensor CSV grouped by machine ID."""
import argparse,csv,json
from maintenance import train,evaluate
if __name__=="__main__":
    p=argparse.ArgumentParser()
    p.add_argument("csv")
    a=p.parse_args()
    with open(a.csv,newline="",encoding="utf-8-sig") as f:
        rows=[{"machine":r["machine"],"vibration":float(r["vibration"]),
               "temperature":float(r["temperature"]),"failure":int(r["failure"])} for r in csv.DictReader(f)]
    machines=sorted({r["machine"] for r in rows})
    if len(machines)<5: raise ValueError("At least five machines required")
    holdout=set(machines[-max(1,len(machines)//5):])
    train_rows=[r for r in rows if r["machine"] not in holdout]
    test_rows=[r for r in rows if r["machine"] in holdout]
    print(json.dumps(evaluate(test_rows,train(train_rows)),indent=2))
