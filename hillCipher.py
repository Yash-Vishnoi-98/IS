#Hill Cipher

import numpy as np
import string

ALPHABET = string.ascii_lowercase + string.ascii_uppercase + string.digits
m = len(ALPHABET)

def generate_key_matrix(key):
    key = key.replace(" ", "")
    key_len = len(key)
    n = int(key_len**0.5)
    if n * n != key_len:
        raise ValueError("Key length must be a perfect square.")
    matrix = np.zeros((n, n), dtype=int)
    k = 0
    for i in range(n):
        for j in range(n):
            matrix[i][j] = ALPHABET.index(key[k])
            k += 1
    return matrix

def mod_inverse(a, m):
    for i in range(1, m):
        if (a * i) % m == 1:
            return i
    return -1

def encrypt(plaintext, key):
    matrix = generate_key_matrix(key)
    n = matrix.shape[0]

    filtered = [ch for ch in plaintext if ch in ALPHABET]
    while len(filtered) % n != 0:
        filtered.append('a')

    encrypted_filtered = ""
    for i in range(0, len(filtered), n):
        block = [ALPHABET.index(ch) for ch in filtered[i:i+n]]
        encrypted_block = np.dot(matrix, block) % m
        encrypted_filtered += "".join(ALPHABET[ch] for ch in encrypted_block)

    ciphertext = ""
    j = 0
    for ch in plaintext:
        if ch in ALPHABET:
            ciphertext += encrypted_filtered[j]
            j += 1
        else:
            ciphertext += ch
    return ciphertext

def decrypt(ciphertext, key):
    matrix = generate_key_matrix(key)
    n = matrix.shape[0]

    det = int(round(np.linalg.det(matrix))) % m
    if det == 0:
        raise ValueError("Determinant is 0, cannot decrypt.")

    mod_inv = mod_inverse(det, m)
    if mod_inv == -1:
        raise ValueError("Modular inverse does not exist, cannot decrypt.")

    adjugate = np.round(np.linalg.inv(matrix) * np.linalg.det(matrix)).astype(int) % m
    inverse_matrix = (adjugate * mod_inv) % m

    # Extract only valid characters for decryption
    filtered = [ch for ch in ciphertext if ch in ALPHABET]
    while len(filtered) % n != 0:
        filtered.append('a')

    # Decrypt in blocks
    decrypted_filtered = ""
    for i in range(0, len(filtered), n):
        block = [ALPHABET.index(ch) for ch in filtered[i:i+n]]
        decrypted_block = np.dot(inverse_matrix, block) % m
        decrypted_filtered += "".join(ALPHABET[ch] for ch in decrypted_block)

    # Reinsert special characters
    plaintext = ""
    j = 0
    for ch in ciphertext:
        if ch in ALPHABET:
            plaintext += decrypted_filtered[j]
            j += 1
        else:
            plaintext += ch
    return plaintext

message = "Hello User 123!"
key = "gybnqkurp"

enc = encrypt(message, key)
print("Encrypted:", enc)

dec = decrypt(enc, key)
print("Decrypted:", dec)