"""Transcribe local audio with optional faster-whisper and score transcripts."""
import argparse, json, re
from pathlib import Path

def words(text):
    return re.findall(r"[^\W_]+",text.lower(),flags=re.UNICODE)

def wer(reference,hypothesis):
    a,b=words(reference),words(hypothesis)
    if not a: raise ValueError("Reference must contain words")
    row=list(range(len(b)+1))
    for i,x in enumerate(a,1):
        nxt=[i]
        for j,y in enumerate(b,1):
            nxt.append(min(nxt[-1]+1,row[j]+1,row[j-1]+(x!=y)))
        row=nxt
    return row[-1]/len(a)

def transcribe(path,model_size="base",language=None):
    from faster_whisper import WhisperModel
    model=WhisperModel(model_size,device="cpu",compute_type="int8")
    segments,info=model.transcribe(str(path),language=language)
    return {"language":info.language,"segments":[{"start":s.start,"end":s.end,"text":s.text.strip()} for s in segments]}

def actions(text):
    return [s.strip() for s in re.split(r"(?<=[.!?])\s+|\n",text) if re.search(r"\b(todo|action|follow up|will)\b",s,re.I)]

if __name__=="__main__":
    p=argparse.ArgumentParser()
    p.add_argument("--audio",type=Path)
    p.add_argument("--language")
    p.add_argument("--reference")
    p.add_argument("--hypothesis")
    a=p.parse_args()
    if a.audio: result=transcribe(a.audio,language=a.language)
    elif a.reference is not None and a.hypothesis is not None: result={"wer":wer(a.reference,a.hypothesis)}
    else: result={"demo_wer":wer("please review the report","please review report"),
                  "actions":actions("Action: review the report. The team will meet Friday.")}
    print(json.dumps(result,indent=2,ensure_ascii=False))
