# Industrial Maintenance Classifier

**Target role** — Applied ML Engineer

Synthetic failure labels are generated from sensor features. The split holds out entire machines. This demonstrates classification, not remaining useful life or a validated industrial safety system.

## Quick start

Use Python 3.10 or newer. From the repository root run

```bash
python maintenance.py
python -m unittest discover -v
```

The included examples are synthetic and the offline checks run without external services. Review the source and tests before adapting the project to real data.

## Scope

The implementation is a portfolio prototype. Results on the included examples do not establish production performance. Add a representative evaluation set, measure failures and document the trade-offs for your use case.

## Project files

- `maintenance.py`
- `test_maintenance.py`
- `evaluate_csv.py`

## Optional integrations

Use `python evaluate_csv.py sensor.csv` with columns machine,vibration,temperature,failure. Failure must be 0 or 1. The last fifth of sorted machine IDs is held out. Choose a more representative split for real experiments.

## Recorded demo

See `demo-output.txt` for the output from the local offline demonstration. Optional model integrations were not exercised.
