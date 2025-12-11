TOTP Emulator
-------------
Generates TOTP secrets and QR codes for authenticator apps.

Install & Run:
  python3 -m venv venv
  source venv/bin/activate
  pip install -r requirements.txt
  python totp_demo.py --user alice --issuer MyApp --out alice_qr.png
