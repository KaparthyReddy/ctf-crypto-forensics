#!/usr/bin/env python3

import base64
import codecs

def decode_base64(text):
    """Decode Base64"""
    return base64.b64decode(text).decode('utf-8')

def decode_hex(text):
    """Decode Hexadecimal"""
    return bytes.fromhex(text).decode('utf-8')

def decode_rot13(text):
    """Decode ROT13"""
    return codecs.decode(text, 'rot_13')

def main():
    encrypted = "NTA0NzUzN2I3OTM0NmMzMzY1MzU1ZjMwNzM1ZjMzNjE3MDMwNzEzMTYxNzQ3ZA=="
    
    print("Layer Cake Decoder")
    print("=" * 60)
    print(f"Original (Base64): {encrypted}\n")
    
    # Layer 1: Base64 decode
    layer1 = decode_base64(encrypted)
    print(f"Layer 1 (Base64 decoded): {layer1}")
    
    # Layer 2: Hex decode
    layer2 = decode_hex(layer1)
    print(f"Layer 2 (Hex decoded): {layer2}")
    
    # Layer 3: ROT13 decode
    flag = decode_rot13(layer2)
    print(f"Layer 3 (ROT13 decoded): {flag}")
    
    print("\n" + "=" * 60)
    print(f"🎉 FLAG FOUND: {flag}")

if __name__ == "__main__":
    main()
