#!/usr/bin/env python3
"""
Encrypt/decrypt files using password-derived key (PBKDF2 + Fernet).
Usage:
  python encryptor.py encrypt path/to/file
  python encryptor.py decrypt path/to/file.enc
Notes:
 - Output file for encryption: <original>.enc
 - Output file for decryption: <original>.dec
 - Keep backups until you verify decryption works.
"""
import os
import argparse
import getpass
from base64 import urlsafe_b64encode
from cryptography.hazmat.primitives.kdf.pbkdf2 import PBKDF2HMAC
from cryptography.hazmat.primitives import hashes
from cryptography.fernet import Fernet

def derive(password: bytes, salt: bytes) -> bytes:
    kdf = PBKDF2HMAC(algorithm=hashes.SHA256(), length=32, salt=salt, iterations=200_000)
    return urlsafe_b64encode(kdf.derive(password))

def encrypt(path, password):
    salt = os.urandom(16)
    with open(path, "rb") as fh:
        data = fh.read()
    key = derive(password.encode(), salt)
    token = Fernet(key).encrypt(data)
    out = path + ".enc"
    with open(out, "wb") as fh:
        fh.write(salt + token)
    print("Encrypted ->", out)

def decrypt(path, password):
    with open(path, "rb") as fh:
        content = fh.read()
    salt = content[:16]
    token = content[16:]
    key = derive(password.encode(), salt)
    try:
        data = Fernet(key).decrypt(token)
    except Exception as e:
        print("Decryption failed:", e)
        return
    out = path.replace(".enc","") + ".dec"
    with open(out, "wb") as fh:
        fh.write(data)
    print("Decrypted ->", out)

def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("mode", choices=["encrypt","decrypt"])
    parser.add_argument("path", help="file path")
    args = parser.parse_args()
    pw = getpass.getpass("Password: ")
    if args.mode == "encrypt":
        encrypt(args.path, pw)
    else:
        decrypt(args.path, pw)

if __name__ == "__main__":
    main()
