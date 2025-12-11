#!/usr/bin/env python3
"""
Password Strength Checker CLI
Features:
 - Uses zxcvbn (if installed) for high-quality scoring and feedback
 - Falls back to local entropy heuristic if zxcvbn unavailable
 - Suggests improvements

Usage:
  python password_checker.py
  python password_checker.py -p "MyP@ssw0rd!"
  python password_checker.py -f wordlist.txt   # check multiple passwords (one per line)
"""
import argparse
import getpass
import math
import re
import sys

try:
    from zxcvbn import zxcvbn
    HAS_ZXC = True
except Exception:
    HAS_ZXC = False

def entropy_estimate(pw: str) -> float:
    pools = 0
    if re.search(r'[a-z]', pw): pools += 26
    if re.search(r'[A-Z]', pw): pools += 26
    if re.search(r'\d', pw): pools += 10
    if re.search(r'\W', pw): pools += 32
    if pools == 0:
        return 0.0
    return len(pw) * math.log2(pools)

def local_feedback(pw: str):
    ent = entropy_estimate(pw)
    if ent < 28:
        score = 0
    elif ent < 36:
        score = 1
    elif ent < 60:
        score = 2
    elif ent < 80:
        score = 3
    else:
        score = 4
    suggestions = []
    if len(pw) < 12:
        suggestions.append("Make it >= 12 characters.")
    if not re.search(r'[A-Z]', pw):
        suggestions.append("Add uppercase letters.")
    if not re.search(r'[a-z]', pw):
        suggestions.append("Add lowercase letters.")
    if not re.search(r'\d', pw):
        suggestions.append("Add digits.")
    if not re.search(r'\W', pw):
        suggestions.append("Add special characters.")
    if re.search(r'(.)\1\1', pw):
        suggestions.append("Avoid repeated characters.")
    return {"score": score, "entropy": round(ent,2), "suggestions": suggestions}

def check_password(pw: str):
    if HAS_ZXC:
        res = zxcvbn(pw)
        return {
            "score": res.get("score"),
            "entropy": res.get("entropy"),
            "crack_times_display": res.get("crack_times_display"),
            "feedback": res.get("feedback")
        }
    else:
        local = local_feedback(pw)
        return {
            "score": local["score"],
            "entropy": local["entropy"],
            "crack_times_display": {"offline_slow_hashing_1e4_per_second": "approx"},
            "feedback": {"suggestions": local["suggestions"]}
        }

def print_result(pw, res):
    print("="*40)
    print("Password:", ("(hidden)" if len(pw)>0 else ""))
    print(f"Score (0-4): {res['score']}")
    print(f"Entropy (bits): {res['entropy']}")
    ct = res.get("crack_times_display") or {}
    if ct:
        print("Estimated crack times (sample):")
        for k,v in ct.items():
            print(" ", k, ":", v)
    fb = res.get("feedback") or {}
    if fb.get("suggestions"):
        print("\nSuggestions:")
        for i,s in enumerate(fb["suggestions"],1):
            print(f"  {i}. {s}")

def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("-p", "--password", help="Password to check")
    parser.add_argument("-f", "--file", help="File with passwords (one per line)")
    args = parser.parse_args()
    if args.file:
        with open(args.file, "r", encoding="utf-8") as fh:
            for line in fh:
                pw = line.rstrip("\n")
                if not pw: continue
                res = check_password(pw)
                print_result(pw, res)
                print()
        return
    if args.password:
        pw = args.password
    else:
        pw = getpass.getpass("Enter password (will be hidden): ")
    res = check_password(pw)
    print_result(pw, res)

if __name__ == "__main__":
    main()
