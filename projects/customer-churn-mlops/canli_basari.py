import json
import joblib
import pandas as pd
from sklearn.metrics import accuracy_score, f1_score, roc_auc_score

model = joblib.load("model/model.joblib")
eski = json.load(open("metrics.json"))

df = pd.read_csv("gelen/yeni_ay.csv")
X = df.drop(columns="ayrildi")
y = df["ayrildi"]
tahmin = model.predict(X)

yeni = {
    "dogruluk": round(float(accuracy_score(y, tahmin)), 3),
    "f1": round(float(f1_score(y, tahmin)), 3),
    "roc_auc": round(float(roc_auc_score(y, model.predict_proba(X)[:, 1])), 3)
}

print("Olcut       Eski     Yeni     Fark")

for ad in yeni:
    print(f"{ad:11} {eski[ad]:8.3f} {yeni[ad]:8.3f} {yeni[ad]-eski[ad]:8.3f}")
