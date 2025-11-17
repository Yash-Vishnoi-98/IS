import string

def build_mapping(key):
    alphabet = string.ascii_lowercase + string.ascii_uppercase + string.digits
    mapping = {alphabet[i]: key[i] for i in range(len(alphabet))}
    return mapping

def encrypt(plainText, key):
    mapping = build_mapping(key)
    cipherText = ""
    for ch in plainText:
        cipherText += mapping.get(ch, ch)
    return cipherText

def decrypt(ciphertext, key):
    mapping = build_mapping(key)
    reverse_map = {v: k for k, v in mapping.items()}
    plaintext = ""
    for ch in ciphertext:
        plaintext += reverse_map.get(ch, ch)
    return plaintext

cipher_key = "qwertyuiopasdfghjklzxcvbnmQWERTYUIOPASDFGHJKLZXCVBNM3216549870"

message = "Hello, World! Test123. Cipher-Check."

enc = encrypt(message, cipher_key)
print("Encrypted:", enc)

dec = decrypt(enc, cipher_key)
print("Decrypted:", dec)