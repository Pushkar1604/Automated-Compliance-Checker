Automated Compliance Checker
----------------------------
Basic checks for SSH config, password policy, and firewall status. Can run locally or via SSH.

Use for quick audits; expand checks per your compliance standard (CIS, STIG, etc).


Installation and Run:
cd compliance_checker
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt

# local
python compliance_check.py --local

# remote (ensure key access)
python compliance_check.py --remote --host 1.2.3.4 --user ubuntu --key ~/.ssh/id_rsa
