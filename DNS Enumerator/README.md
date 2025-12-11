DNS Enumerator
--------------
Brute-force subdomains with DNS A queries. Detects wildcard DNS heuristically.

Installation:
cd dns_enumerator
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt

python dns_enum.py example.com --wordlist subdomains.txt --workers 100


Note:
Use only for domains you own or have permission to test.
