import json
import joblib
import pandas as pd
from sklearn.metrics import accuracy_score, f1_score, roc_auc_score

model = joblib.load("model/model.joblib")
df = pd.read_csv("data/test.csv")
X = df.drop(columns="ayrildi")
y = df["ayrildi"]
tahmin = model.predict(X)

sonuc = {
    "dogruluk": round(float(accuracy_score(y, tahmin)), 3),
    "f1": round(float(f1_score(y, tahmin)), 3),
    "roc_auc": round(float(roc_auc_score(y, model.predict_proba(X)[:, 1])), 3)
}

with open("metrics.json", "w") as f:
    json.dump(sonuc, f, indent=2)

print(sonuc)
