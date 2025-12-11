Log Aggregator & Analyzer
-------------------------
Simple tool to aggregate plain-text logs in a folder and produce events-per-minute CSV, top IPs, and naive anomaly detection.

Install & Run: 

python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt

python aggregator.py --dir sample_logs/ --out events_minute.csv


Notes:
 - This is a basic starter. Extend parsing for your specific log formats (nginx, syslog, app logs).
