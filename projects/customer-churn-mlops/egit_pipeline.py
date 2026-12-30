"""Select a classifier only on training folds, then refit and save it."""
from pathlib import Path
import json
import joblib
import pandas as pd
import yaml
from sklearn.ensemble import RandomForestClassifier
from sklearn.linear_model import LogisticRegression
from sklearn.model_selection import StratifiedKFold, cross_validate
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import StandardScaler

with open("params.yaml", encoding="utf-8") as f:
    cfg = yaml.safe_load(f)["egit"]
df = pd.read_csv("data/egitim.csv")
X, y = df.drop(columns="ayrildi"), df["ayrildi"]
models = {
    "logistic_regression": make_pipeline(StandardScaler(), LogisticRegression(max_iter=1000, class_weight="balanced", random_state=42)),
    "random_forest": RandomForestClassifier(n_estimators=cfg["agac"], max_depth=cfg["derinlik"], class_weight="balanced", random_state=42),
}
cv = list(StratifiedKFold(n_splits=5, shuffle=True, random_state=42).split(X, y))
results = {}
for name, model in models.items():
    scores = cross_validate(model, X, y, cv=cv, scoring={"f1": "f1", "roc_auc": "roc_auc"}, error_score="raise")
    results[name] = {k: float(scores["test_" + k].mean()) for k in ("f1", "roc_auc")}
winner = max(results, key=lambda name: (results[name]["f1"], results[name]["roc_auc"]))
model = models[winner].fit(X, y)
Path("model").mkdir(exist_ok=True)
joblib.dump(model, "model/model.joblib")
Path("model/selection.json").write_text(json.dumps({"selected": winner, "cv_scores": results}, indent=2), encoding="utf-8")
print("Selected model:", winner, results)
