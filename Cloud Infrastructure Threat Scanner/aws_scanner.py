#!/usr/bin/env python3
"""
AWS Cloud Scanner (basic)
- Checks: public S3 buckets, IAM policies with '*'
Requires AWS credentials configured (env, ~/.aws/credentials)
Usage:
  python aws_scanner.py --region us-east-1
"""
import boto3, json

def check_s3_public():
    s3 = boto3.client('s3')
    buckets = s3.list_buckets().get('Buckets', [])
    public = []
    for b in buckets:
        name = b['Name']
        try:
            acl = s3.get_bucket_acl(Bucket=name)
            for g in acl.get('Grants', []):
                if g.get('Grantee', {}).get('URI', '').endswith('/AllUsers'):
                    public.append(name)
        except Exception:
            continue
    return public

def check_iam_policies():
    iam = boto3.client('iam')
    policies = iam.list_policies(Scope='Local')['Policies']
    risky = []
    for p in policies:
        try:
            ver = iam.get_policy(PolicyArn=p['Arn'])['Policy']['DefaultVersionId']
            doc = iam.get_policy_version(PolicyArn=p['Arn'], VersionId=ver)['PolicyVersion']['Document']
            if isinstance(doc, dict):
                statements = doc.get('Statement', [])
                if not isinstance(statements, list):
                    statements = [statements]
                for s in statements:
                    if s.get('Effect') == 'Allow' and (s.get('Action') == "*" or (isinstance(s.get('Action'), list) and "*" in s.get('Action'))):
                        risky.append(p['PolicyName'])
                        break
        except Exception:
            continue
    return list(set(risky))

def main():
    import argparse
    parser = argparse.ArgumentParser()
    parser.add_argument("--region", default="us-east-1")
    args = parser.parse_args()
    print("[*] Checking S3 public buckets...")
    pub = check_s3_public()
    print("Public buckets:", pub)
    print("[*] Checking IAM policies with * actions...")
    risky = check_iam_policies()
    print("Risky policies:", risky)

if __name__ == "__main__":
    main()
