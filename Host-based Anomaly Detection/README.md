Host-based Anomaly Detection
----------------------------
Train an IsolationForest on endpoint telemetry. Use real telemetry CSV for meaningful results.


Purpose: Train a basic anomaly detector on host telemetry (process count, CPU, network bytes) using Isolation Forest. Includes simulation of telemetry data and training.

Installation:
-----------------------------------
cd exploit_chainer
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt

# prepare creds.txt with test passwords (lab)
python chainer.py --target 192.168.56.101 --ssh_user test --creds creds.txt
