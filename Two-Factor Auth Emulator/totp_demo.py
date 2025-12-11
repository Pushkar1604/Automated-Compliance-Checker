#!/usr/bin/env python3
"""
TOTP demo:
 - Generate a TOTP secret
 - Print current TOTP code
 - Create QR image that can be scanned by Authenticator apps
Usage:
  python totp_demo.py --user alice --issuer MyApp --out alice_qr.png
  python totp_demo.py --secret JBSWY3DPEHPK3PXP
"""
import argparse
import pyotp
import qrcode

def create_secret():
    return pyotp.random_base32()

def make_qr(secret, user="user", issuer="TOTP-Demo", out="qrcode.png"):
    uri = pyotp.totp.TOTP(secret).provisioning_uri(name=user, issuer_name=issuer)
    img = qrcode.make(uri)
    img.save(out)
    return uri

def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--secret", help="Existing base32 secret (optional)")
    parser.add_argument("--user", default="user")
    parser.add_argument("--issuer", default="TOTP-Demo")
    parser.add_argument("--out", default="qrcode.png")
    args = parser.parse_args()

    secret = args.secret or create_secret()
    totp = pyotp.TOTP(secret)
    code = totp.now()
    uri = make_qr(secret, user=args.user, issuer=args.issuer, out=args.out)
    print("Secret:", secret)
    print("Current TOTP code:", code)
    print("QR saved to:", args.out)
    print("Provisioning URI (for mobile apps):", uri)

if __name__ == "__main__":
    main()
