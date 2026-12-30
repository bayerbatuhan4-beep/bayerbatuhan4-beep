import argparse
import json
from engine import generate
from settings import MODEL

def main():
    p = argparse.ArgumentParser()
    p.add_argument("soru")
    p.add_argument("--model", default=MODEL)
    p.add_argument("--sicaklik", type=float, default=0.0)
    a = p.parse_args()
    if not 0 <= a.sicaklik <= 1:
        p.error("--sicaklik must be between 0 and 1")
    answer, metrics = generate(a.soru, a.sicaklik, a.model)
    print("CEVAP:", answer)
    print(json.dumps(metrics, ensure_ascii=False, indent=2))

if __name__ == "__main__":
    main()
