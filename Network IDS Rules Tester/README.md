IDS Rules Tester (lightweight)
------------------------------
Apply simple signature checks to a pcap file for rule validation.

Installation:
cd ids_rule_tester
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt

python rule_tester.py sample.pcap --rules example_rules.json


Create JSON rules as documented in the script and run against a sample pcap.