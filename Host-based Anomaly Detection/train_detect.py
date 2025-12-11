#!/usr/bin/env python3
"""
Host-based Anomaly Detection (simple)
- Simulates telemetry (or loads CSV) with fields: timestamp,cpu,mem,proc_count,net_tx,net_rx
- Trains IsolationForest and saves model
Usage:
  python train_detect.py --data telemetry.csv --model host_if.joblib
If --data omitted, synthetic dataset is generated for demonstration.
"""
import argparse, pandas as pd, numpy as np
from sklearn.ensemble import IsolationForest
import joblib
from datetime import datetime, timedelta

def generate_synthetic(n=1000, seed=42):
    rng = np.random.RandomState(seed)
    base = []
    t0 = datetime.utcnow()
    for i in range(n):
        ts = t0 + timedelta(seconds=i*10)
        cpu = np.clip(rng.normal(5, 3), 0, 100)
        mem = np.clip(rng.normal(2000, 400), 0, 32768)
        proc = int(np.clip(rng.normal(120, 30), 1, 400))
        net_tx = abs(rng.normal(5000, 4000))
        net_rx = abs(rng.normal(3000, 3000))
        base.append({"timestamp": ts, "cpu": cpu, "mem": mem, "proc_count": proc, "net_tx": net_tx, "net_rx": net_rx})
    # inject anomalies
    for _ in range(10):
        i = rng.randint(100, n-1)
        base[i]["cpu"] = rng.uniform(70, 100)
        base[i]["proc_count"] = rng.randint(800, 2000)
    return pd.DataFrame(base)

def prepare_features(df):
    X = df[["cpu","mem","proc_count","net_tx","net_rx"]].fillna(0)
    return X

def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--data", help="CSV telemetry file")
    parser.add_argument("--model", default="host_if.joblib")
    args = parser.parse_args()

    if args.data:
        df = pd.read_csv(args.data, parse_dates=["timestamp"])
    else:
        print("[*] Generating synthetic data")
        df = generate_synthetic()
    X = prepare_features(df)
    clf = IsolationForest(n_estimators=200, contamination=0.01, random_state=42)
    clf.fit(X)
    joblib.dump((clf, X.columns.tolist()), args.model)
    print("Model saved to", args.model)

if __name__ == "__main__":
    main()
