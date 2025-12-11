Network Intrusion Detection (Deep Learning demo)
-----------------------------------------------

Purpose: 
---------------------------------------
Extract simple flow features from pcap (or synthetic flow CSV), train a small neural network (Keras) to classify normal vs malicious flows. This is a demonstration scaffold.


Train a small Keras model on flows or synthetic data. Use real flow datasets (NetFlow, CIC-IDS) for production work.


Installation:
---------------------------------------

python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt

python train_flow_model.py
