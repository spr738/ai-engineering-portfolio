from fastapi import FastAPI
from pydantic import BaseModel
from model import load,predict,drift
app=FastAPI(title="Model Serving")
class Request(BaseModel):
    values:list[float]
@app.get("/health")
def health(): return {"status":"ok"}
@app.post("/predict")
def infer(req:Request):
    m=load()
    return {"version":m["version"],"predictions":[predict(m,x) for x in req.values],
            "mean_shift":drift(m,req.values) if req.values else None}
