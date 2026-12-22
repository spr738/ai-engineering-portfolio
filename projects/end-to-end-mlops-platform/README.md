# Model Training and Serving Platform

**Target role** — MLOps Engineer

Run python train.py, install requirements.txt and start uvicorn api:app. Optional MLflow tracking uses requirements-tracking.txt and python train.py --track. Docker builds a synthetic model. Mean shift is a simple indicator, not a full drift test.

## Quick start

Use Python 3.10 or newer. From the repository root run

```bash
python train.py
python -m unittest discover -v
```

The included examples are synthetic and the offline checks run without external services. Review the source and tests before adapting the project to real data.

## Scope

The implementation is a portfolio prototype. Results on the included examples do not establish production performance. Add a representative evaluation set, measure failures and document the trade-offs for your use case.

## Project files

- `model.py`
- `train.py`
- `api.py`
- `requirements.txt`
- `requirements-tracking.txt`
- `Dockerfile`
- `test_model.py`

## Optional integrations

Run `python train.py`, install `pip install -r requirements.txt`, then start `uvicorn api:app`. POST `{"values":[1,2,3]}` to `/predict`. Use `docker build -t model-serving .` and `docker run -p 8000:8000 model-serving` for the container. For MLflow install requirements-tracking.txt and run `python train.py --track`.

## Recorded demo

See `demo-output.txt` for the output from the local offline demonstration. Optional model integrations were not exercised.
