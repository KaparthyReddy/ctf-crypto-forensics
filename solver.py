#!/usr/bin/env python3

def factorize(n):
    """Factorize n into two primes (brute force for small n)"""
    for i in range(2, int(n**0.5) + 1):
        if n % i == 0:
            return i, n // i
    return None, None

def extended_gcd(a, b):
    """Extended Euclidean Algorithm"""
    if a == 0:
        return b, 0, 1
    gcd, x1, y1 = extended_gcd(b % a, a)
    x = y1 - (b // a) * x1
    y = x1
    return gcd, x, y

def mod_inverse(e, phi):
    """Calculate modular inverse of e mod phi"""
    gcd, x, y = extended_gcd(e, phi)
    if gcd != 1:
        raise Exception('Modular inverse does not exist')
    return x % phi

def decrypt_rsa(c, d, n):
    """Decrypt ciphertext using RSA"""
    return pow(c, d, n)

def main():
    # Given values
    n = 32193216510801043
    e = 65537
    c = 60023320488774483

    
    print("Weak Keys RSA Solver")
    print("=" * 60)
    print(f"n = {n}")
    print(f"e = {e}")
    print(f"c = {c}\n")
    
    # Step 1: Factor n
    print("Step 1: Factoring n...")
    p, q = factorize(n)
    print(f"p = {p}")
    print(f"q = {q}")
    print(f"Verification: p * q = {p * q} (should equal n)\n")
    
    # Step 2: Calculate phi(n)
    phi = (p - 1) * (q - 1)
    print(f"Step 2: Calculate phi(n) = (p-1)(q-1)")
    print(f"phi(n) = {phi}\n")
    
    # Step 3: Calculate private key d
    print("Step 3: Calculate private key d (mod inverse of e)")
    d = mod_inverse(e, phi)
    print(f"d = {d}\n")
    
    # Step 4: Decrypt
    print("Step 4: Decrypt ciphertext")
    m = decrypt_rsa(c, d, n)
    print(f"Decrypted (as number): {m}")
    
    # The flag is the prime factors themselves!
    print(f"\n{'=' * 60}")
    print(f"🎉 FLAG: CTF{{{min(p,q)}_{max(p,q)}}}")

if __name__ == "__main__":
    main()

