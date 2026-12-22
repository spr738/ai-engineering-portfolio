"""Bounded workflow execution with an explicit approval gate."""
import argparse,json
from pathlib import Path

def execute(rows,steps,approved=False):
    allowed={"validate","summarize","flag_over_limit","prepare_report"}
    if len(steps)>5 or any(s not in allowed for s in steps):
        raise ValueError("Unsupported tool")
    if not steps or steps[0]!="validate" or len(set(steps))!=len(steps):
        raise ValueError("Validation must run first; tools cannot repeat")
    state={"steps":[],"status":"running"}
    report={}
    for tool in steps:
        if tool=="validate":
            if any(r["amount"]<0 or not r.get("id") for r in rows):
                raise ValueError("Invalid expense record")
            result={"records":len(rows)}
        elif tool=="summarize":
            report.update(count=len(rows),total=round(sum(r["amount"] for r in rows),2))
            result=dict(report)
        elif tool=="flag_over_limit":
            report["over_limit"]=[r["id"] for r in rows if r["amount"]>1000]
            result=report["over_limit"]
        else:
            if not report: raise ValueError("Prepare requires a summary or flags")
            if not approved:
                state["status"]="awaiting_approval"
                return state
            result=dict(report)
        state["steps"].append({"tool":tool,"result":result})
    state.update(status="complete",report=report)
    return state

def run(rows,approved=False):
    return execute(rows,["validate","summarize","flag_over_limit","prepare_report"],approved)

if __name__=="__main__":
    p=argparse.ArgumentParser()
    p.add_argument("--input",default=str(Path(__file__).with_name("expenses.json")))
    p.add_argument("--approve",action="store_true")
    a=p.parse_args()
    print(json.dumps(run(json.loads(Path(a.input).read_text()),a.approve),indent=2))
