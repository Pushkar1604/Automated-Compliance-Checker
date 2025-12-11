#!/usr/bin/env python3
"""
Red Team Report Generator (simple)
- Parses Nmap XML and outputs a Markdown report with findings
Usage:
  python report_generator.py --nmap nmap.xml --out report.md
"""
import argparse, xmltodict, jinja2, os

TEMPLATE = """
# Red Team Findings

Generated on: {{time}}

{% for host in hosts %}
## Host: {{host.ip}}
State: {{host.state}}
{% if host.ports %}
### Open Ports
| Port | Service | State |
|---|---:|---:|
{% for p in host.ports %}
| {{p.port}} | {{p.service}} | {{p.state}} |
{% endfor %}
{% endif %}
{% endfor %}
"""

import datetime

def parse_nmap(xml_path):
    doc = xmltodict.parse(open(xml_path,"r").read())
    hosts = []
    for h in doc.get('nmaprun', {}).get('host', []) or []:
        addr = None
        state = None
        for a in h.get('address', [] if isinstance(h.get('address',[]), list) else [h.get('address')]):
            if a.get('@addrtype') == 'ipv4':
                addr = a.get('@addr')
        state = h.get('status', {}).get('@state')
        ports = []
        ports_data = h.get('ports', {}).get('port') or []
        if isinstance(ports_data, dict):
            ports_data = [ports_data]
        for p in ports_data:
            ports.append({"port": p.get('@portid'), "state": p.get('state', {}).get('@state'), "service": p.get('service', {}).get('@name') if p.get('service') else ''})
        hosts.append({"ip": addr, "state": state, "ports": ports})
    return hosts

def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--nmap", required=True)
    parser.add_argument("--out", default="report.md")
    args = parser.parse_args()
    hosts = parse_nmap(args.nmap)
    templ = jinja2.Template(TEMPLATE)
    content = templ.render(hosts=hosts, time=datetime.datetime.utcnow().isoformat()+"Z")
    with open(args.out,"w") as fh:
        fh.write(content)
    print("Report written to", args.out)

if __name__ == "__main__":
    main()
