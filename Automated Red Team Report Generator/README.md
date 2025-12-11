Red Team Report Generator
-------------------------
Parses Nmap XML and generates a simple Markdown report. Extend templates for Burp, Metasploit outputs.

Purpose: 
-------------------------


Parse outputs (Nmap XML, Burp CSV) and produce a structured HTML/Markdown remediation report using Jinja2 template

Installation:
---------------------------


python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt

python report_generator.py --nmap nmap_scan.xml --out my_report.md
