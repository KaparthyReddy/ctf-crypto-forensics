#!/usr/bin/env python3

def caesar_decrypt(text, shift):
    """Decrypt Caesar cipher with given shift"""
    result = ""
    for char in text:
        if char.isalpha():
            # Handle uppercase
            if char.isupper():
                result += chr((ord(char) - ord('A') - shift) % 26 + ord('A'))
            # Handle lowercase
            else:
                result += chr((ord(char) - ord('a') - shift) % 26 + ord('a'))
        else:
            # Keep non-alphabetic characters unchanged
            result += char
    return result

def main():
    encrypted = "WKH IODJLV FWI{FDHVDU_FLSKHU_LV_HDV}"
    
    print("Caesar Cipher Brute Force Solver")
    print("=" * 50)
    print(f"Encrypted text: {encrypted}\n")
    
    # Try all possible shifts (0-25)
    for shift in range(26):
        decrypted = caesar_decrypt(encrypted, shift)
        print(f"Shift {shift:2d}: {decrypted}")
        
        # Highlight if it looks like the flag
        if "CTF{" in decrypted:
            print(f"         ^^^ FOUND FLAG! ^^^")

if __name__ == "__main__":
    main()
