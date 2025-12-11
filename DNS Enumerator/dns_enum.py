#!/usr/bin/env python3
"""
DNS Enumerator
- Use a wordlist to probe subdomains for A records
- Detect wildcard DNS (a heuristic check)
Usage:
  python dns_enum.py example.com --wordlist smallwordlist.txt --workers 50
"""
import argparse, dns.resolver, socket
from concurrent.futures import ThreadPoolExecutor, as_completed

def has_a_record(name):
    try:
        answers = dns.resolver.resolve(name, 'A', lifetime=5)
        return [str(r) for r in answers]
    except Exception:
        return []

def detect_wildcard(domain):
    import random, string
    trial = ''.join(random.choices(string.ascii_lowercase+string.digits, k=12)) + "." + domain
    return bool(has_a_record(trial))

def probe(domain, sub):
    fqdn = f"{sub}.{domain}"
    addrs = has_a_record(fqdn)
    return (fqdn, addrs)

def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("domain")
    parser.add_argument("--wordlist", required=True)
    parser.add_argument("--workers", type=int, default=50)
    args = parser.parse_args()

    with open(args.wordlist, "r", encoding="utf-8") as fh:
        words = [l.strip() for l in fh if l.strip()]

    print("Checking wildcard DNS...")
    wildcard = detect_wildcard(args.domain)
    print("Wildcard DNS detected:" , wildcard)

    found = []
    with ThreadPoolExecutor(max_workers=args.workers) as ex:
        futures = {ex.submit(probe, args.domain, w): w for w in words}
        for fut in as_completed(futures):
            fqdn, addrs = fut.result()
            if addrs:
                print("[FOUND]", fqdn, addrs)
                found.append((fqdn, addrs))
    print("Done. Found", len(found), "subdomains.")

if __name__ == "__main__":
    main()

