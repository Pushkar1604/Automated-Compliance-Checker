AWS Cloud Threat Scanner (basic)
--------------------------------
Scans for public S3 buckets and IAM policies with '*' actions. Requires AWS credentials configured.
Use responsibly and only on accounts you own.

Install & Run :
---------------------------------


python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt

# ensure AWS creds:
aws configure

python aws_scanner.py --region us-east-1
