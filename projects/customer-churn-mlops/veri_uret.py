import argparse
from pathlib import Path
import numpy as np
import pandas as pd

p = argparse.ArgumentParser()
p.add_argument("--n", type=int, default=2000)
p.add_argument("--tohum", type=int, default=42)
p.add_argument("--kayma", action="store_true")
p.add_argument("--cikti", default="data/musteri.csv")
a = p.parse_args()

rng = np.random.default_rng(a.tohum)

df = pd.DataFrame({
    "yas": rng.integers(18, 70, a.n),
    "abonelik_ay": rng.integers(1, 72, a.n),
    "aylik_ucret": (rng.normal(350, 90, a.n) + (70 if a.kayma else 0)).clip(100, 900).round(),
    "destek_talebi": rng.poisson(2.0 if a.kayma else 1.2, a.n),
    "gecikmis_fatura": rng.integers(0, 2, a.n)
})

skor = (
    (-3.0 if a.kayma else -1.4)
    + 0.006 * (df["aylik_ucret"] - 350)
    + (0.05 if a.kayma else 0.55) * df["destek_talebi"]
    + 0.9 * df["gecikmis_fatura"]
    + (0.035 if a.kayma else -0.035) * df["abonelik_ay"]
)

df["ayrildi"] = (rng.random(a.n) < 1 / (1 + np.exp(-skor))).astype(int)

Path(a.cikti).parent.mkdir(parents=True, exist_ok=True)
df.to_csv(a.cikti, index=False, lineterminator="\n")

print("Musteri sayisi:", len(df))
print("Ayrilma orani:", round(df["ayrildi"].mean(), 3))
