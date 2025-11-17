import math
 
def encrypt_columnar(plaintext, key):
    key_order = sorted(range(len(key)), key=key.__getitem__)
    num_columns = len(key)
    num_rows = math.ceil(len(plaintext) / num_columns)
    plaintext += 'X' * (num_rows * num_columns - len(plaintext))
    grid = [list(plaintext[i:i+num_columns]) for i in range(0, len(plaintext), num_columns)]
    ciphertext = ""
    for col_index in key_order:
        for row_index in range(num_rows):
            ciphertext += grid[row_index][col_index]
    return ciphertext


def decrypt_columnar(ciphertext, key):
    key_order = sorted(range(len(key)), key=key.__getitem__)
    num_columns = len(key)
    num_rows = math.ceil(len(ciphertext) / num_columns)
    grid = [['' for _ in range(num_columns)] for _ in range(num_rows)]
    char_index = 0
    for col_index in key_order:
        for row_index in range(num_rows):
            grid[row_index][col_index] = ciphertext[char_index]
            char_index += 1
    plaintext = "".join("".join(row) for row in grid)
    plaintext = plaintext.rstrip('X')
    return plaintext


message = "Not Get Placed tiLL Now Hey Prabhu Hey Parmatama "
key = "KEY"

# Encrypt the message
encrypted_message = encrypt_columnar(message.replace(" ", ""), key)
print(f"Original Message: {message}")
print(f"Key: {key}")
print(f"Encrypted Message: {encrypted_message}")

# Decrypt the message
decrypted_message = decrypt_columnar(encrypted_message, key)
print(f"Decrypted Message: {decrypted_message}")