#!/usr/bin/env python3
"""
Log Aggregator & Analyzer (basic)
- Reads log files (plain text) in a directory
- Attempts to parse common timestamp patterns and an IP if present
- Produces CSV summary of events per minute/hour and top sources
- Outputs naive anomaly alerts when event rate exceeds mean + 3*std

Usage:
  python aggregator.py --dir logs/ --out report.csv
"""
import argparse, os, re, csv
from datetime import datetime
import pandas as pd
from dateutil import parser as dtparser

# regex to find IPv4
IP_RE = re.compile(r'\b(?:\d{1,3}\.){3}\d{1,3}\b')

def parse_line(line):
    # attempt to extract timestamp by dateutil
    ts = None
    ip = None
    # find IP
    ipm = IP_RE.search(line)
    if ipm: ip = ipm.group(0)
    # try to find timestamp heuristically (first token that parses)
    for token in line.split():
        try:
            ts = dtparser.parse(token, fuzzy=False)
            break
        except Exception:
            continue
    if not ts:
        # fallback: use now
        ts = datetime.utcnow()
    return {"timestamp": ts, "ip": ip, "raw": line.strip()}

def load_logs(directory):
    rows = []
    for fname in os.listdir(directory):
        path = os.path.join(directory, fname)
        if not os.path.isfile(path): continue
        with open(path, "r", errors="ignore") as fh:
            for line in fh:
                if not line.strip(): continue
                rows.append(parse_line(line))
    return pd.DataFrame(rows)

def analyze(df, outcsv):
    df['minute'] = df['timestamp'].dt.floor('T')
    counts = df.groupby('minute').size().rename('events').reset_index()
    # anomaly detection: events > mean + 3*std
    mean = counts['events'].mean(); std = counts['events'].std()
    threshold = mean + 3*(std if pd.notna(std) else 0)
    anomalies = counts[counts['events'] > threshold]
    top_ips = df['ip'].value_counts().head(20)
    # write summary CSV
    counts.to_csv(outcsv, index=False)
    print(f"Written events-per-minute to {outcsv}")
    print("Top IPs:")
    print(top_ips)
    if not anomalies.empty:
        print("Anomalies detected (events per minute > mean+3*std):")
        print(anomalies)
    else:
        print("No anomalies detected with heuristic threshold.")

def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--dir", required=True, help="Directory with log files")
    parser.add_argument("--out", default="events_per_minute.csv")
    args = parser.parse_args()
    df = load_logs(args.dir)
    if df.empty:
        print("No log lines found.")
        return
    # ensure timestamp is datetime dtype
    df['timestamp'] = pd.to_datetime(df['timestamp'])
    analyze(df, args.out)

if __name__ == "__main__":
    main()
