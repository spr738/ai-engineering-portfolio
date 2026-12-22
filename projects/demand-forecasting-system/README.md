# Demand Forecasting System

**Target role** — Data Scientist

Rolling one-step evaluation retrains using past data only. Compare against seasonal naive and evaluate on real demand with stockout and promotion effects. Input is a regularly spaced nonnegative series.

## Quick start

Use Python 3.10 or newer. From the repository root run

```bash
python forecast.py
python -m unittest discover -v
```

The included examples are synthetic and the offline checks run without external services. Review the source and tests before adapting the project to real data.

## Scope

The implementation is a portfolio prototype. Results on the included examples do not establish production performance. Add a representative evaluation set, measure failures and document the trade-offs for your use case.

## Project files

- `forecast.py`
- `demand.json`
- `test_forecast.py`

## Optional integrations

Edit demand.json with regularly spaced observations and a seasonal period. The backtest uses only prior observations at each step.

## Recorded demo

See `demo-output.txt` for the output from the local offline demonstration. Optional model integrations were not exercised.
