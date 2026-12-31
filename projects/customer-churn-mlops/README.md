# Customer Churn MLOps — Synthetic Data Pipeline

A sanitized public adaptation of the original course lab. This project demonstrates deterministic data generation, schema validation, train/test isolation, training-only model selection, artifact persistence, a quality gate, local experiment tracking and simulated drift. No real customer data, private cloud locations, credentials or original private coursework repository are included.

## Run the core pipeline

```bash
python -m venv .venv
# Activate the environment for your OS
pip install -r requirements.txt
python veri_uret.py
python hazirla.py
python egit_pipeline.py
python degerlendir.py
python kalite_kapisi.py
```

Model selection compares logistic regression and random forest by training-only five-fold positive-class F1. The selected model is evaluated on the independent test split; the quality gate uses the original educational F1 threshold of 0.45. A closed quality gate is a meaningful reported result, not a reason to manipulate the test set.

## DVC and local experiment tracking

```bash
pip install -r requirements-optional.txt
dvc init --no-scm
dvc repro
python track.py
```

The DVC file specifies generate → prepare → train → evaluate stages; the local MLflow store uses SQLite. No remote storage is required. Run commands from this project directory.

## Simulated drift

```bash
python veri_uret.py --n 1000 --tohum 99 --kayma --cikti gelen/yeni_ay.csv
python canli_basari.py
```

This generates a separate shifted synthetic population and compares its scores with the original holdout. It is a simulated monitoring exercise, not production monitoring.

## Result provenance

The original private lab recorded accuracy 0.670, F1 0.567 and ROC AUC 0.716. These are **historical results**, not a new evaluation of this refactor. The public version generates fresh metrics on execution. No metrics are invented or prefilled. The core pipeline, quality-gate reporting and simulated distribution shift passed [GitHub Actions](https://github.com/bayerbatuhan4-beep/bayerbatuhan4-beep/actions/runs/52857413354). Optional DVC reproduction and MLflow tracking are not independently runtime-verified. The data is generated synthetically by this project's code; no external customer dataset is distributed.
