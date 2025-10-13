# CTF Crypto & Forensics 

Collection of cryptography and forensics challenges.

## Challenges

### Cryptography
1. **Caesar's Secret** (100 pts) - Caesar Cipher Decryption
2. **Layer Cake** (200 pts) - Multiple Encoding Layers (Base64 → Hex → ROT13)
3. **Weak Keys** (350 pts) - RSA with Small Primes

### Forensics
4. **Hidden Message** (150 pts) - Image Steganography / Metadata Analysis
5. **Broken File** (250 pts) - File Header Repair

## Setup

Each challenge is in its own branch:
```bash
git checkout caesars-secret
git checkout layer-cake
git checkout weak-keys-rsa
git checkout hidden-message-stego
git checkout broken-file-header
```

## Running Challenges

Python challenges:
```bash
python3 solver.py
```

Forensics challenges require tools like `exiftool` and hex editors.
