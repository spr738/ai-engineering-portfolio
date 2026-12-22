# AI Engineering Portfolio

Ten independent, runnable portfolio prototypes for AI engineering and generative AI roles. Each project has its own README, source, tests and recorded offline demo output.

| Project | Target role |
|---|---|
| [Enterprise Knowledge Assistant](projects/enterprise-knowledge-rag/README.md) | Generative AI Engineer |
| [Business Workflow AI Agent](projects/business-workflow-ai-agent/README.md) | AI Agent Engineer |
| [Intelligent Invoice Processing](projects/intelligent-invoice-processing/README.md) | Applied AI Engineer |
| [Industrial Maintenance Classifier](projects/industrial-predictive-maintenance-ml/README.md) | Applied ML Engineer |
| [Manufacturing Defect Detection](projects/manufacturing-defect-detection/README.md) | Computer Vision Engineer |
| [Multilingual Speech Assistant](projects/multilingual-speech-assistant/README.md) | Speech AI Engineer |
| [Personalized Recommendation Engine](projects/personalized-recommendation-engine/README.md) | Applied ML Engineer |
| [Domain LLM LoRA Fine-Tuning](projects/domain-llm-lora-finetuning/README.md) | LLM Engineer |
| [Demand Forecasting System](projects/demand-forecasting-system/README.md) | Data Scientist |
| [Model Training and Serving Platform](projects/end-to-end-mlops-platform/README.md) | MLOps Engineer |

## Run a project

Open its directory under `projects/`, follow its README and run `python -m unittest discover -v`.

All ten offline test suites passed locally. The examples use synthetic data. Optional LLM APIs, semantic embeddings, OCR, speech models, YOLO, LoRA training, MLflow and Docker require additional dependencies and were not validated in the offline tests. Review the individual limitations before using real data.

The maintenance lab is also available in the [existing industrial project](https://github.com/spr738/industrial-predictive-maintenance/tree/main/ai-intern-ml-lab).

## Publish separate repositories

The optional `publish-repositories.ps1` script creates one public repository per project using the GitHub CLI. It requires PowerShell and `gh` installed. Sign in as `spr738` with `gh auth login`, then run `./publish-repositories.ps1` from the repository root. Existing repositories are skipped. If creation is rate-limited or an upload fails, stop and inspect the affected repository before retrying.
