#!/usr/bin/env python3
"""
IDS Rules Tester (lightweight)
- Loads a pcap and checks for simple signatures:
  * matching TCP dest port and payload substring
- Rules file format (simple JSON list), example:
  [
    {"name":"EXFIL_HTTP", "proto":"tcp", "dport":80, "contains":"/upload"},
    {"name":"SSH_BRUTE", "proto":"tcp", "dport":22, "contains":"ssh-"}
  ]
Usage:
  python rule_tester.py sample.pcap --rules rules.json
"""
import argparse, json
from scapy.all import rdpcap, TCP, UDP, Raw

def match_packet(pkt, rule):
    if rule.get("proto") == "tcp" and not pkt.haslayer(TCP): return False
    if rule.get("proto") == "udp" and not pkt.haslayer(UDP): return False
    if pkt.haslayer(TCP) and "dport" in rule:
        if pkt[TCP].dport != rule["dport"]: return False
    if pkt.haslayer(Raw) and rule.get("contains"):
        if rule["contains"].encode() in pkt[Raw].load:
            return True
    return False

def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("pcap")
    parser.add_argument("--rules", required=True)
    args = parser.parse_args()
    rules = json.load(open(args.rules, "r", encoding="utf-8"))
    packets = rdpcap(args.pcap)
    hits = []
    for i,pkt in enumerate(packets):
        for rule in rules:
            try:
                if match_packet(pkt, rule):
                    hits.append({"pkt_index": i, "rule": rule["name"]})
            except Exception:
                continue
    print("Hits:", hits)

if __name__ == "__main__":
    main()
