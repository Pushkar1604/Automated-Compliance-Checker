Forensic Timeline Builder
-------------------------
Combine timestamps from multiple artifact files into a single timeline CSV.

Install & Run: 
-------------------------

cd timeline_builder
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt

python timeline_builder.py --dir sample_artifacts/ --out my_timeline.csv

