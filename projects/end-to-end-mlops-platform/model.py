"""Versioned linear model and simple input drift indicator."""
import json,statistics
from pathlib import Path

def fit(rows):
    if len(rows)<2: raise ValueError("Need two rows")
    x=[r[0] for r in rows];y=[r[1] for r in rows]
    mx,my=statistics.mean(x),statistics.mean(y)
    den=sum((v-mx)**2 for v in x)
    if not den: raise ValueError("Constant feature")
    slope=sum((a-mx)*(b-my) for a,b in rows)/den
    return {"version":"1","slope":slope,"intercept":my-slope*mx,
            "feature_mean":mx,"feature_sd":statistics.pstdev(x)}

def predict(model,x):
    return model["intercept"]+model["slope"]*x

def drift(model,values):
    if not values: raise ValueError("Empty batch")
    return abs(statistics.mean(values)-model["feature_mean"])/max(model["feature_sd"],1e-9)

def mae(model,rows):
    return statistics.mean(abs(predict(model,x)-y) for x,y in rows)

def load(path="artifacts/model.json"):
    return json.loads(Path(path).read_text(encoding="utf-8"))
