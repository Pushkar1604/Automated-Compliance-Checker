#!/usr/bin/env python3
"""
Forensic Timeline Builder (basic)
- Reads files from directory (supports: .log, .csv, .jsonlines)
- Extracts timestamps using heuristics and outputs consolidated CSV timeline
Usage:
  python timeline_builder.py --dir artifacts/ --out timeline.csv
"""
import argparse, os, re, json
from dateutil import parser as dtparser
import pandas as pd
from datetime import datetime

TIMESTAMP_RE = re.compile(r'\d{4}-\d{2}-\d{2}[T\s]\d{2}:\d{2}:\d{2}')

def parse_file(path):
    rows = []
    ext = os.path.splitext(path)[1].lower()
    with open(path, "r", errors="ignore") as fh:
        for line in fh:
            line = line.strip()
            if not line: continue
            # look for ISO timestamp
            m = TIMESTAMP_RE.search(line)
            ts = None
            if m:
                try:
                    ts = dtparser.parse(m.group(0))
                except Exception:
                    ts = None
            if not ts:
                try:
                    ts = dtparser.parse(line, fuzzy=True)
                except Exception:
                    ts = None
            rows.append({"timestamp": ts or datetime.utcnow(), "source": os.path.basename(path), "event": line})
    return rows

def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--dir", required=True)
    parser.add_argument("--out", default="timeline.csv")
    args = parser.parse_args()
    allrows = []
    for fname in os.listdir(args.dir):
        path = os.path.join(args.dir, fname)
        if os.path.isfile(path):
            allrows += parse_file(path)
    df = pd.DataFrame(allrows)
    df['timestamp'] = pd.to_datetime(df['timestamp'])
    df = df.sort_values('timestamp')
    df.to_csv(args.out, index=False)
    print("Timeline saved to", args.out)

if __name__ == "__main__":
    main()
