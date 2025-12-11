#!/usr/bin/env python3
"""
Network Intrusion Detection (flow-level, demo)
- Expects CSV with features: duration,tot_bytes,pkts,src_bytes,src_pkts,label
- Trains a small Keras model and saves it
Usage:
  python train_flow_model.py --data flows.csv --model flow_model.h5
If --data omitted, synthetic data is generated for demo.
"""
import argparse, pandas as pd, numpy as np
from tensorflow import keras
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler

def synth(n=5000, seed=42):
    rng = np.random.RandomState(seed)
    X = []
    y = []
    for _ in range(n):
        if rng.rand() < 0.95:
            # normal
            dur = rng.exponential(1.0)
            tot = rng.normal(2000, 800)
            pkts = int(np.clip(rng.normal(20,10),1,100))
            srcb = rng.normal(1000,500)
            srcp = int(np.clip(rng.normal(10,6),1,80))
            lbl = 0
        else:
            # malicious
            dur = rng.exponential(10.0)
            tot = rng.normal(50000,20000)
            pkts = int(np.clip(rng.normal(200,100),1,2000))
            srcb = rng.normal(40000,15000)
            srcp = int(np.clip(rng.normal(150,80),1,2000))
            lbl = 1
        X.append([dur, tot, pkts, srcb, srcp])
        y.append(lbl)
    return pd.DataFrame(X, columns=["duration","tot_bytes","pkts","src_bytes","src_pkts"]), pd.Series(y)

def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--data", help="CSV flows")
    parser.add_argument("--model", default="flow_model.h5")
    args = parser.parse_args()

    if args.data:
        df = pd.read_csv(args.data)
        X = df[["duration","tot_bytes","pkts","src_bytes","src_pkts"]]
        y = df["label"]
    else:
        X, y = synth()
    X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)
    scaler = StandardScaler()
    X_train = scaler.fit_transform(X_train)
    X_test = scaler.transform(X_test)

    model = keras.Sequential([
        keras.layers.Input(shape=(X_train.shape[1],)),
        keras.layers.Dense(64, activation="relu"),
        keras.layers.Dense(32, activation="relu"),
        keras.layers.Dense(1, activation="sigmoid")
    ])
    model.compile(optimizer="adam", loss="binary_crossentropy", metrics=["accuracy"])
    model.fit(X_train, y_train, epochs=10, batch_size=128, validation_split=0.1)
    loss, acc = model.evaluate(X_test, y_test)
    print("Test acc:", acc)
    model.save(args.model)
    print("Saved model to", args.model)

if __name__ == "__main__":
    main()
