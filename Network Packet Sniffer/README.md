Basic Packet Sniffer (Scapy)
----------------------------
Capture and print packet summaries.

Install:
  python3 -m venv venv
  source venv/bin/activate
  pip install -r requirements.txt

Run:
  sudo python sniffer.py --count 100 --filter "tcp port 80"

Notes:
 - Must run with appropriate privileges.
 - Only sniff on networks you own or have permission to observe.
