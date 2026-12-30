import pandas as pd
import yaml
from sklearn.model_selection import train_test_split

ayar = yaml.safe_load(open("params.yaml"))["hazirla"]
df = pd.read_csv("data/musteri.csv")

sutunlar = ["yas", "abonelik_ay", "aylik_ucret", "destek_talebi", "gecikmis_fatura", "ayrildi"]

assert list(df.columns) == sutunlar
assert not df.isna().any().any()
assert df["yas"].between(18, 100).all()
assert set(df["ayrildi"].unique()) <= {0, 1}

egitim, test = train_test_split(df, test_size=ayar["test_orani"],
    random_state=ayar["tohum"], stratify=df["ayrildi"])

egitim.to_csv("data/egitim.csv", index=False)
test.to_csv("data/test.csv", index=False)

print("Egitim:", len(egitim), "Test:", len(test))
