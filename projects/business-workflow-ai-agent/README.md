# Business Workflow AI Agent

**Target role** — AI Agent Engineer

A deterministic state-machine baseline demonstrates tool orchestration and human approval. It has no autonomous LLM calls. Extend with a model-backed planner constrained to the same tools and evaluate task completion.

## Quick start

Use Python 3.10 or newer. From the repository root run

```bash
python agent.py && python agent.py --approve
python -m unittest discover -v
```

The included examples are synthetic and the offline checks run without external services. Review the source and tests before adapting the project to real data.

## Scope

The implementation is a portfolio prototype. Results on the included examples do not establish production performance. Add a representative evaluation set, measure failures and document the trade-offs for your use case.

## Project files

- `agent.py`
- `expenses.json`
- `test_agent.py`
- `planner.py`

## Optional integrations

Run `python planner.py` with LLM_API_KEY set for the optional provider-backed planning demonstration. The executor retains the approval gate. The planner sends the task text to the configured provider. Use `python planner.py --approve` to approve preparing the local report.

## Recorded demo

See `demo-output.txt` for the output from the local offline demonstration. Optional model integrations were not exercised.
