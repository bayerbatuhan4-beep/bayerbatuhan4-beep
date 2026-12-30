"""Record generated metrics locally; never send data to a remote service by default."""
import json
from pathlib import Path
import mlflow

mlflow.set_tracking_uri("sqlite:///mlflow.db")
mlflow.set_experiment("synthetic-customer-churn")
metrics = json.loads(Path("metrics.json").read_text(encoding="utf-8"))
selection = json.loads(Path("model/selection.json").read_text(encoding="utf-8"))
with mlflow.start_run():
    mlflow.log_param("selected_model", selection["selected"])
    mlflow.log_param("dataset_type", "synthetic")
    mlflow.log_metrics(metrics)
    mlflow.log_artifact("model/selection.json")
print("Recorded local MLflow run.")
