"""Optional LLM planning constrained to the local tool registry."""
import argparse,json,os,urllib.request
from pathlib import Path
from agent import execute

def plan(task):
    payload={"model":os.environ.get("LLM_MODEL","gpt-4o-mini"),"messages":[
        {"role":"system","content":"Return only JSON with a steps array. Allowed tools: validate, summarize, flag_over_limit, prepare_report. Validate first and prepare_report last. Choose summary and/or flagging according to the task."},
        {"role":"user","content":task}]}
    url=os.environ.get("LLM_BASE_URL","https://api.openai.com/v1").rstrip("/")+"/chat/completions"
    req=urllib.request.Request(url,data=json.dumps(payload).encode(),headers={
        "Authorization":"Bearer "+os.environ["LLM_API_KEY"],"Content-Type":"application/json"})
    with urllib.request.urlopen(req,timeout=60) as response:
        result=json.load(response)
    steps=json.loads(result["choices"][0]["message"]["content"])["steps"]
    if not isinstance(steps,list) or not steps or steps[-1]!="prepare_report":
        raise ValueError("Invalid plan")
    return steps

if __name__=="__main__":
    p=argparse.ArgumentParser()
    p.add_argument("--task",default="Summarize expenses and flag amounts over the limit")
    p.add_argument("--approve",action="store_true")
    a=p.parse_args()
    rows=json.loads(Path(__file__).with_name("expenses.json").read_text())
    steps=plan(a.task)
    print(json.dumps({"plan":steps,"state":execute(rows,steps,a.approve)},indent=2))
