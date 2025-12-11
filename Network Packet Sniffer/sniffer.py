#!/usr/bin/env python3
"""
Basic packet sniffer using scapy.
Usage:
  sudo python sniffer.py --count 100 --filter "tcp port 80"
  sudo python sniffer.py --iface eth0
Notes:
  - Requires root/admin privileges to sniff on most systems.
  - Use only on networks you control.
"""
import argparse
from scapy.all import sniff, hexdump

def handle_packet(pkt):
    summary = pkt.summary()
    print(summary)
    # For HTTP/HTTP payload inspection, you can inspect Raw layer:
    # if pkt.haslayer(Raw):
    #     print(pkt[Raw].load)
    # show hexdump for first packet if needed:
    # hexdump(pkt)  # uncomment if you want binary dump

def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--iface", help="Interface to sniff on (e.g., eth0)")
    parser.add_argument("--count", type=int, default=0, help="Number of packets (0 -> infinite)")
    parser.add_argument("--filter", help="BPF filter string (e.g., 'tcp port 80')", default=None)
    args = parser.parse_args()

    print("Starting capture...")
    sniff(iface=args.iface, prn=handle_packet, count=args.count or 0, filter=args.filter)

if __name__ == "__main__":
    main()
