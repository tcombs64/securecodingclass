# RBAC + Encryption Assignment

## Overview
This project demonstrates:
1. **Role-Based Access Control (RBAC):** Users log in and access different dashboards depending on their role.
2. **Symmetric Encryption (Fernet/AES):** Uses the same secret key for encryption and decryption.
3. **Asymmetric Encryption (RSA):** Uses a public key to encrypt and a private key to decrypt.

## Features
- Hardcoded users: 
  - `alice` → admin
  - `bob` → user
- Symmetric demo prints:
  - Key
  - Input (plaintext)
  - Encrypted message
  - Decrypted message
- Asymmetric demo prints:
  - Public key
  - Input (plaintext)
  - Encrypted ciphertext
  - Decrypted message

## Requirements
- Python 3.8+
- Install the cryptography library:
  ```bash
  pip install cryptography
