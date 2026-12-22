# Multilingual Speech Assistant

**Target role** — Speech AI Engineer

Optional audio mode requires requirements-audio.txt and downloads model weights on first use. Run python speech.py --audio recording.wav --language hi. Obtain consent for recordings. WER is a word-level metric and may be unsuitable for some languages.

## Quick start

Use Python 3.10 or newer. From the repository root run

```bash
python speech.py
python -m unittest discover -v
```

The included examples are synthetic and the offline checks run without external services. Review the source and tests before adapting the project to real data.

## Scope

The implementation is a portfolio prototype. Results on the included examples do not establish production performance. Add a representative evaluation set, measure failures and document the trade-offs for your use case.

## Project files

- `speech.py`
- `requirements-audio.txt`
- `test_speech.py`

## Optional integrations

Install `pip install -r requirements-audio.txt`, then run `python speech.py --audio recording.wav --language hi`. The model downloads on first use. Use recordings with permission.

## Recorded demo

See `demo-output.txt` for the output from the local offline demonstration. Optional model integrations were not exercised.
