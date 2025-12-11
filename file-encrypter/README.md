Secure File Encryptor
---------------------
Encrypts files using PBKDF2 (200k iterations) + Fernet.

Install & Run:
  python3 -m venv venv
  source venv/bin/activate
  pip install -r requirements.txt
  python encryptor.py encrypt file.txt
  python encryptor.py decrypt file.txt.enc

Notes:
 - Keep a backup of original files until you've tested decryption.
 - This is for learning; consider established tools for production encryption.
