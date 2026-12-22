# Manufacturing Defect Detection

**Target role** — Computer Vision Engineer

This interpretable threshold and connected-component baseline detects dark regions in controlled grayscale images. It is not a trained YOLO model. Evaluate with annotated images, precision/recall and timing before deployment.

## Quick start

Use Python 3.10 or newer. From the repository root run

```bash
python vision.py
python -m unittest discover -v
```

The included examples are synthetic and the offline checks run without external services. Review the source and tests before adapting the project to real data.

## Scope

The implementation is a portfolio prototype. Results on the included examples do not establish production performance. Add a representative evaluation set, measure failures and document the trade-offs for your use case.

## Project files

- `vision.py`
- `sample.pgm`
- `test_vision.py`
- `evaluate.py`

## Optional integrations

Run `python evaluate.py` for the annotated sample. Supply ASCII P2 PGM images to `python vision.py image.pgm`. Extend evaluation with labelled bounding boxes.

### Optional trained detector

Install `pip install -r requirements-yolo.txt` and run `python yolo.py path/to/defect-weights.pt image.jpg`. Supply weights trained for the target defects and check their license. No trained weights are included.

## Recorded demo

See `demo-output.txt` for the output from the local offline demonstration. Optional model integrations were not exercised.
