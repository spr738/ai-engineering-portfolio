"""Seasonal baseline and lag-regression rolling backtest."""
import json, math
from pathlib import Path

def solve_linear(a,b):
    m=[list(map(float,r))+[float(v)] for r,v in zip(a,b)]
    n=len(b)
    for i in range(n):
        pivot=max(range(i,n),key=lambda j:abs(m[j][i]))
        m[i],m[pivot]=m[pivot],m[i]
        if abs(m[i][i])<1e-10: raise ValueError("Singular matrix")
        s=m[i][i];m[i]=[v/s for v in m[i]]
        for j in range(n):
            if j!=i:
                s=m[j][i];m[j]=[x-s*y for x,y in zip(m[j],m[i])]
    return [r[-1] for r in m]

def fit(values,period):
    if period<1 or len(values)<period+4: raise ValueError("Insufficient history")
    x=[[1,values[t-1],values[t-period]] for t in range(period,len(values))]
    y=values[period:]
    a=[[sum(r[i]*r[j] for r in x)+(1e-5 if i==j else 0) for j in range(3)] for i in range(3)]
    b=[sum(r[i]*v for r,v in zip(x,y)) for i in range(3)]
    return solve_linear(a,b)

def predict(values,period,w):
    return max(0,sum(a*b for a,b in zip(w,[1,values[-1],values[-period]])))

def backtest(values,period):
    errors=[];baseline=[]
    for t in range(period+4,len(values)):
        history=values[:t]
        errors.append(abs(values[t]-predict(history,period,fit(history,period))))
        baseline.append(abs(values[t]-history[-period]))
    if not errors: raise ValueError("Need a holdout")
    return {"points":len(errors),"mae":sum(errors)/len(errors),"seasonal_naive_mae":sum(baseline)/len(baseline),
            "next":predict(values,period,fit(values,period))}

if __name__=="__main__":
    data=json.loads(Path(__file__).with_name("demand.json").read_text())
    print(json.dumps(backtest(data["values"],data["period"]),indent=2))
