"""Fine-tune a small causal LM with LoRA on synthetic support instructions."""
import argparse,json,random
from pathlib import Path

def prompt(question):
    return "Support request: "+question+"\nResponse: "

def load_examples(path):
    rows=[json.loads(l) for l in Path(path).read_text(encoding="utf-8").splitlines() if l.strip()]
    if len(rows)<5 or any(not r.get("question") or not r.get("answer") for r in rows):
        raise ValueError("Need at least five question/answer examples")
    random.Random(42).shuffle(rows)
    cut=max(1,len(rows)//5)
    return rows[cut:],rows[:cut]

def train(model_id,data,out):
    import torch
    from transformers import AutoModelForCausalLM,AutoTokenizer,Trainer,TrainingArguments
    from peft import LoraConfig,get_peft_model
    train_rows,valid=load_examples(data)
    tok=AutoTokenizer.from_pretrained(model_id)
    if tok.pad_token is None: tok.pad_token=tok.eos_token
    base=AutoModelForCausalLM.from_pretrained(model_id)
    model=get_peft_model(base,LoraConfig(r=8,lora_alpha=16,lora_dropout=.05,
                          target_modules="all-linear",task_type="CAUSAL_LM"))
    def encode(rows):
        data=[]
        for r in rows:
            prefix=tok(prompt(r["question"]),add_special_tokens=True)["input_ids"]
            completion=tok(r["answer"]+tok.eos_token,add_special_tokens=False)["input_ids"]
            ids=(prefix+completion)[:512]
            labels=([-100]*len(prefix)+completion)[:512]
            data.append({"input_ids":ids,"attention_mask":[1]*len(ids),"labels":labels})
        return data
    def collate(batch):
        n=max(len(r["input_ids"]) for r in batch)
        return {k:torch.tensor([r[k]+[pad]*(n-len(r[k])) for r in batch])
                for k,pad in [("input_ids",tok.pad_token_id),("attention_mask",0),("labels",-100)]}
    args=TrainingArguments(output_dir=out,per_device_train_batch_size=2,num_train_epochs=1,
                           learning_rate=2e-4,report_to="none",save_strategy="no",seed=42)
    trainer=Trainer(model=model,args=args,train_dataset=encode(train_rows),
                    eval_dataset=encode(valid),data_collator=collate)
    trainer.train()
    metrics=trainer.evaluate()
    model.save_pretrained(out);tok.save_pretrained(out)
    Path(out,"metrics.json").write_text(json.dumps(metrics,indent=2))
    return metrics

if __name__=="__main__":
    p=argparse.ArgumentParser()
    p.add_argument("--model",default="HuggingFaceTB/SmolLM2-135M-Instruct")
    p.add_argument("--data",default=str(Path(__file__).with_name("examples.jsonl")))
    p.add_argument("--out",default="artifacts/adapter")
    p.add_argument("--check",action="store_true")
    a=p.parse_args()
    if a.check:
        tr,va=load_examples(a.data); print("train",len(tr),"validation",len(va))
    else: print(train(a.model,a.data,a.out))
