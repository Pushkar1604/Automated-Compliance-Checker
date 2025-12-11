Phishing Email Classifier
-------------------------
Train a TF-IDF + logistic regression classifier on labeled email text.

Input CSV must have columns: text,label

Install & Run: 


python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt

# prepare emails.csv with columns 'text' and 'label' (1=phish,0=legit)
python train_and_eval.py --data emails.csv --model phish_model.joblib

