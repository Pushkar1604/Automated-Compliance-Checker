SOC Simulator
-------------
Generates synthetic events for SIEM testing. Can write JSONL or post to an HTTP endpoint (ElasticSearch).

Install & Run:
--------------


python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt

# write events to file
python simulator.py --count 500 --out events.jsonl

# or send to ES (ensure index exists or use ingest pipeline)
python simulator.py --count 100 --es http://localhost:9200/events/_doc
