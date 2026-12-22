"""Compare base and adapter response loss on held-out examples."""
import argparse,json,math
from train import load_examples,prompt
if __name__=="__main__":
    p=argparse.ArgumentParser()
    p.add_argument("--model",default="HuggingFaceTB/SmolLM2-135M-Instruct")
    p.add_argument("--adapter",default="artifacts/adapter")
    p.add_argument("--data",default="examples.jsonl")
    a=p.parse_args()
    import torch
    from transformers import AutoTokenizer,AutoModelForCausalLM
    from peft import PeftModel
    tok=AutoTokenizer.from_pretrained(a.adapter)
    _,valid=load_examples(a.data)
    def loss(model):
        model.eval();values=[]
        with torch.no_grad():
            for r in valid:
                prefix=tok(prompt(r["question"]),add_special_tokens=True)["input_ids"]
                answer=tok(r["answer"]+tok.eos_token,add_special_tokens=False)["input_ids"]
                ids=(prefix+answer)[:512]
                labels=([-100]*len(prefix)+answer)[:512]
                if all(x==-100 for x in labels): continue
                values.append(model(input_ids=torch.tensor([ids]),labels=torch.tensor([labels])).loss.item())
        return sum(values)/len(values)
    base=AutoModelForCausalLM.from_pretrained(a.model)
    before=loss(base)
    tuned=PeftModel.from_pretrained(base,a.adapter)
    after=loss(tuned)
    print(json.dumps({"base_mean_loss":before,"adapter_mean_loss":after},indent=2))
