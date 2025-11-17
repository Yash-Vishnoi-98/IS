def rail_fence_encrypt(plaintext, key):
    fence = [[] for _ in range(key)]
    rail = 0
    direction = 1  # 1 for down, -1 for up

    for char in plaintext:
        fence[rail].append(char)
        if rail == 0:
            direction = 1
        elif rail == key - 1:
            direction = -1
        rail += direction

    ciphertext = "".join("".join(rail) for rail in fence)
    return ciphertext


def rail_fence_decrypt(ciphertext, key):
    fence = [[] for _ in range(key)]

    rail = 0
    direction = 1
    for _ in range(len(ciphertext)):
        fence[rail].append('*')  # Use a placeholder
        if rail == 0:
            direction = 1
        elif rail == key - 1:
            direction = -1
        rail += direction

    k = 0
    for r in range(key):
        for c in range(len(fence[r])):
            fence[r][c] = ciphertext[k]
            k += 1

    plaintext = ""
    rail = 0
    direction = 1
    for _ in range(len(ciphertext)):
        plaintext += fence[rail].pop(0)
        if rail == 0:
            direction = 1
        elif rail == key - 1:
            direction = -1
        rail += direction

    return plaintext


message = "Not Get Placed tiLL Now,Hey Prabhu Hey Parmatma "
key = 3

# Encrypt the message
encrypted_message = rail_fence_encrypt(message, key)
print(f"Original Message: {message}")
print(f"Key: {key}")
print(f"Encrypted Message: {encrypted_message}")

# Decrypt the message
decrypted_message = rail_fence_decrypt(encrypted_message, key)
print(f"Decrypted Message: {decrypted_message}")
