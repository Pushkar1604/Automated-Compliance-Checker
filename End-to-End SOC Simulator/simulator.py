#!/usr/bin/env python3
"""
SOC Simulator: generate synthetic events and optionally send to ElasticSearch HTTP endpoint.
Usage:
  python simulator.py --count 100 --out events.jsonl
  python simulator.py --count 100 --es http://localhost:9200/events/_doc
"""
import argparse, json, time, random
from faker import Faker
import requests

fake = Faker()

def gen_event():
    t = time.time()
    typ = random.choice(["auth", "sys", "net"])
    if typ == "auth":
        evt = {"ts": t, "type":"auth", "user": fake.user_name(), "action": random.choice(["login_success","login_fail"]), "src_ip": fake.ipv4_public()}
    elif typ == "sys":
        evt = {"ts": t, "type":"sys", "host": fake.hostname(), "msg": fake.sentence()}
    else:
        evt = {"ts": t, "type":"net", "src": fake.ipv4_public(), "dst": fake.ipv4_public(), "bytes": random.randint(40,15000)}
    return evt

def send_to_es(url, event):
    try:
        r = requests.post(url, json=event, timeout=5)
        return r.status_code
    except Exception as e:
        return None

def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--count", type=int, default=100)
    parser.add_argument("--out", help="write to JSONL file")
    parser.add_argument("--es", help="Elasticsearch ingest URL (simple index URL)")
    args = parser.parse_args()
    outfh = open(args.out,"w") if args.out else None
    for i in range(args.count):
        e = gen_event()
        if outfh:
            outfh.write(json.dumps(e)+"\n")
        if args.es:
            code = send_to_es(args.es, e)
            print("sent ->", code)
        time.sleep(0.01)
    if outfh:
        outfh.close()
        print("Wrote events to", args.out)

if __name__ == "__main__":
    main()
