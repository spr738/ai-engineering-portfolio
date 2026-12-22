# Personalized Recommendation Engine

**Target role** — Applied ML Engineer

Uses binary interactions and a per-user last-event holdout. For a real catalog, use a globally time-based split and compare against popularity. Cold-start users receive no recommendations.

## Quick start

Use Python 3.10 or newer. From the repository root run

```bash
python recommend.py
python -m unittest discover -v
```

The included examples are synthetic and the offline checks run without external services. Review the source and tests before adapting the project to real data.

## Scope

The implementation is a portfolio prototype. Results on the included examples do not establish production performance. Add a representative evaluation set, measure failures and document the trade-offs for your use case.

## Project files

- `recommend.py`
- `interactions.json`
- `test_recommend.py`

## Optional integrations

Replace interactions.json with rows of user ID, item ID and sortable timestamp. Run `python recommend.py` to evaluate the holdout.

## Recorded demo

See `demo-output.txt` for the output from the local offline demonstration. Optional model integrations were not exercised.
