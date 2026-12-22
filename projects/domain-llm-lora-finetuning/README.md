# Domain LLM LoRA Fine-Tuning

**Target role** — LLM Engineer

Training requires requirements-train.txt, model download and sufficient RAM or GPU memory. Run python train.py to train an adapter. The tiny synthetic corpus is a pipeline smoke test; validation loss alone cannot demonstrate useful fine-tuning. Compare base and tuned models on a separate task set.

## Quick start

Use Python 3.10 or newer. From the repository root run

```bash
python train.py --check
python -m unittest discover -v
```

The included examples are synthetic and the offline checks run without external services. Review the source and tests before adapting the project to real data.

## Scope

The implementation is a portfolio prototype. Results on the included examples do not establish production performance. Add a representative evaluation set, measure failures and document the trade-offs for your use case.

## Project files

- `train.py`
- `examples.jsonl`
- `requirements-train.txt`
- `test_train.py`
- `compare.py`

## Optional integrations

Install `pip install -r requirements-train.txt`, then run `python train.py` and `python compare.py`. Training downloads the model and requires adequate memory. Check the model license before use. `python train.py --check` only validates the data split.

## Recorded demo

See `demo-output.txt` for the output from the local offline demonstration. Optional model integrations were not exercised.
