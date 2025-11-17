#PlayFair Cipher

import string

def generate_matrix(key):
    result = ""
    alpha = string.ascii_lowercase + string.ascii_uppercase + string.digits + "$!"
    for ch in key + alpha:
        if ch not in result and ch in alpha:
            result += ch
    return [list(result[i:i+8]) for i in range(0, 64, 8)]

def find_position(matrix, ch):
    if ch == "j": ch = "i"
    for r in range(8):
        for c in range(8):
            if matrix[r][c] == ch:
                return r, c

def prepare_text(text):
    alpha = string.ascii_lowercase + string.ascii_uppercase + string.digits + "$!"
    prepared = ""
    i = 0
    while i < len(text):
        a = text[i]
        if a not in alpha:
            i += 1
            continue
        b = text[i+1] if i+1 < len(text) and text[i+1] in alpha else ""
        if a == b:
            prepared += a + "x"
            i += 1
        else:
            prepared += a + (b if b else "x")
            i += 2
    return prepared

def encrypt(plaintext, key):
    matrix = generate_matrix(key)
    plaintext = prepare_text(plaintext)
    ciphertext = ""

    for i in range(0, len(plaintext), 2):
        a, b = plaintext[i], plaintext[i+1]
        r1, c1 = find_position(matrix, a)
        r2, c2 = find_position(matrix, b)

        if r1 == r2:
            ciphertext += matrix[r1][(c1+1)%8] + matrix[r2][(c2+1)%8]
        elif c1 == c2:
            ciphertext += matrix[(r1+1)%8][c1] + matrix[(r2+1)%8][c2]
        else:
            ciphertext += matrix[r1][c2] + matrix[r2][c1]

    return ciphertext

def decrypt(ciphertext, key):
    matrix = generate_matrix(key)
    plaintext = ""

    for i in range(0, len(ciphertext), 2):
        a, b = ciphertext[i], ciphertext[i+1]
        r1, c1 = find_position(matrix, a)
        r2, c2 = find_position(matrix, b)

        if r1 == r2:
            plaintext += matrix[r1][(c1-1)%8] + matrix[r2][(c2-1)%8]
        elif c1 == c2:
            plaintext += matrix[(r1-1)%8][c1] + matrix[(r2-1)%8][c2]
        else:
            plaintext += matrix[r1][c2] + matrix[r2][c1]

    return plaintext

message = "Random"
key = "Random"

enc = encrypt(message, key)
print("Encrypted:", enc)

dec = decrypt(enc, key)
print("Decrypted:", dec)