# Intelligent Invoice Processing

**Target role** — Applied AI Engineer

The text parser expects the sample layout. Image input additionally requires Tesseract installed on the system and requirements-ocr.txt. Taxes and discounts are excluded; route mismatches for review.

## Quick start

Use Python 3.10 or newer. From the repository root run

```bash
python invoice.py
python -m unittest discover -v
```

The included examples are synthetic and the offline checks run without external services. Review the source and tests before adapting the project to real data.

## Scope

The implementation is a portfolio prototype. Results on the included examples do not establish production performance. Add a representative evaluation set, measure failures and document the trade-offs for your use case.

## Project files

- `invoice.py`
- `invoice.txt`
- `requirements-ocr.txt`
- `test_invoice.py`

## Optional integrations

For image input install Tesseract separately, then `pip install -r requirements-ocr.txt` and run `python invoice.py invoice.png`.

## Recorded demo

See `demo-output.txt` for the output from the local offline demonstration. Optional model integrations were not exercised.
