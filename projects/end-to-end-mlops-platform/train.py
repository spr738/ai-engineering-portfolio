import argparse,json
from pathlib import Path
from model import fit,mae
p=argparse.ArgumentParser()
p.add_argument("--track",action="store_true")
a=p.parse_args()
train=[(i,2*i+1+(i%3)*.1) for i in range(80)]
test=[(i,2*i+1+(i%3)*.1) for i in range(80,100)]
model=fit(train);score=mae(model,test)
out=Path("artifacts");out.mkdir(exist_ok=True)
(out/"model.json").write_text(json.dumps(model,indent=2))
(out/"metrics.json").write_text(json.dumps({"holdout_mae":score},indent=2))
if a.track:
    import mlflow
    with mlflow.start_run():
        mlflow.log_param("model","linear_regression")
        mlflow.log_metric("holdout_mae",score)
        mlflow.log_artifact(str(out/"model.json"))
print("holdout_mae",score)
