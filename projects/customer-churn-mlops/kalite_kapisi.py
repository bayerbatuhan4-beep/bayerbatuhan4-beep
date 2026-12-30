import json
import sys
import yaml

esik = yaml.safe_load(open("params.yaml"))["kalite"]["f1_esik"]
f1 = json.load(open("metrics.json"))["f1"]

if f1 >= esik:
    print("Kalite kapisi ACIK:", f1, ">=", esik)
    sys.exit(0)

print("Kalite kapisi KAPALI:", f1, "<", esik)
sys.exit(1)
