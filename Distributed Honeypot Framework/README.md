Distributed Honeypot Framework (basic)
-------------------------------------
Small agent that logs connections to a central collector. Use in lab or controlled environment only.

Purpose:
-------------------------------------
 Lightweight honeypot agent that listens for simple TCP connections and reports interactions to a central collector service. This is a deception research scaffold.

Installation:
-------------------------------------

cd honeypot_framework
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt

# start collector
uvicorn collector:app --reload --port 8000

# start agent (in another terminal)
python agent.py --collector http://127.0.0.1:8000/report --port 2222
