#Vigenere Cipher

import string

def encrypt(plaintext, key):
    key = key.lower()
    key_len = len(key)
    ciphertext = ""
    alphabet = string.ascii_lowercase + string.ascii_uppercase + string.digits
    n = len(alphabet)

    for i, ch in enumerate(plaintext):
        if ch in alphabet:
            shift = ord(key[i % key_len]) - ord('a')
            idx = alphabet.index(ch)
            new_idx = (idx + shift) % n
            ciphertext += alphabet[new_idx]
        else:
            ciphertext += ch  # keep special chars
    return ciphertext

def decrypt(ciphertext, key):
    key = key.lower()
    key_len = len(key)
    plaintext = ""
    alphabet = string.ascii_lowercase + string.ascii_uppercase + string.digits
    n = len(alphabet)

    for i, ch in enumerate(ciphertext):
        if ch in alphabet:
            shift = ord(key[i % key_len]) - ord('a')
            idx = alphabet.index(ch)
            new_idx = (idx - shift) % n
            plaintext += alphabet[new_idx]
        else:
            plaintext += ch
    return plaintext

message = "Hello User 123!"
key = "keyword"

enc = encrypt(message, key)
print("Encrypted:", enc)

dec = decrypt(enc, key)
print("Decrypted:", dec)