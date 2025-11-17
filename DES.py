#DES

IP_TABLE = [58, 50, 42, 34, 26, 18, 10, 2,
            60, 52, 44, 36, 28, 20, 12, 4,
            62, 54, 46, 38, 30, 22, 14, 6,
            64, 56, 48, 40, 32, 24, 16, 8,
            57, 49, 41, 33, 25, 17, 9, 1,
            59, 51, 43, 35, 27, 19, 11, 3,
            61, 53, 45, 37, 29, 21, 13, 5,
            63, 55, 47, 39, 31, 23, 15, 7]

FP_TABLE = [40, 8, 48, 16, 56, 24, 64, 32,
            39, 7, 47, 15, 55, 23, 63, 31,
            38, 6, 46, 14, 54, 22, 62, 30,
            37, 5, 45, 13, 53, 21, 61, 29,
            36, 4, 44, 12, 52, 20, 60, 28,
            35, 3, 43, 11, 51, 19, 59, 27,
            34, 2, 42, 10, 50, 18, 58, 26,
            33, 1, 41, 9, 49, 17, 57, 25]

PC1_TABLE = [57, 49, 41, 33, 25, 17, 9, 1,
             58, 50, 42, 34, 26, 18, 10, 2,
             59, 51, 43, 35, 27, 19, 11, 3,
             60, 52, 44, 36, 28, 20, 12, 4,
             61, 53, 45, 37, 29, 21, 13, 5,
             62, 54, 46, 38, 30, 22, 14, 6,
             63, 55, 47, 39, 31, 23, 15, 7]

PC2_TABLE = [14, 17, 11, 24, 1, 5, 3, 28,
             15, 6, 21, 10, 23, 19, 12, 4,
             26, 8, 16, 7, 27, 20, 13, 2,
             41, 52, 31, 37, 47, 55, 30, 40,
             51, 45, 33, 48, 44, 49, 39, 56,
             34, 53, 46, 42, 50, 36, 29, 32]

SHIFT_TABLE = [1, 1, 2, 2, 2, 2, 2, 2,
               1, 2, 2, 2, 2, 2, 2, 1]

E_TABLE = [32, 1, 2, 3, 4, 5,
           4, 5, 6, 7, 8, 9,
           8, 9, 10, 11, 12, 13,
           12, 13, 14, 15, 16, 17,
           16, 17, 18, 19, 20, 21,
           20, 21, 22, 23, 24, 25,
           24, 25, 26, 27, 28, 29,
           28, 29, 30, 31, 32, 1]

S_BOXES = [
    # S1
    [[14, 4, 13, 1, 2, 15, 11, 8, 3, 10, 6, 12, 5, 9, 0, 7],
     [0, 15, 7, 4, 14, 2, 13, 1, 10, 6, 12, 11, 9, 5, 3, 8],
     [4, 1, 14, 8, 13, 6, 2, 11, 15, 12, 9, 7, 3, 10, 5, 0],
     [15, 12, 8, 2, 4, 9, 1, 7, 5, 11, 3, 14, 10, 0, 6, 13]],
    # S2
    [[15, 1, 8, 14, 6, 11, 3, 4, 9, 7, 2, 13, 12, 0, 5, 10],
     [3, 13, 4, 7, 15, 2, 8, 14, 12, 0, 1, 10, 6, 9, 11, 5],
     [0, 14, 7, 11, 10, 4, 13, 1, 5, 8, 12, 6, 9, 3, 2, 15],
     [13, 8, 10, 1, 3, 15, 4, 2, 11, 6, 7, 12, 0, 5, 14, 9]],
    # S3
    [[10, 0, 9, 14, 6, 3, 15, 5, 1, 13, 12, 7, 11, 4, 2, 8],
     [13, 7, 0, 9, 3, 4, 6, 10, 2, 8, 5, 14, 12, 11, 15, 1],
     [13, 6, 4, 9, 8, 15, 3, 0, 11, 1, 2, 12, 5, 10, 14, 7],
     [1, 10, 13, 0, 6, 9, 8, 7, 4, 15, 14, 3, 11, 5, 2, 12]],
    # S4
    [[7, 13, 14, 3, 0, 6, 9, 10, 1, 2, 8, 5, 11, 12, 4, 15],
     [13, 8, 11, 5, 6, 15, 0, 3, 4, 7, 2, 12, 1, 10, 14, 9],
     [10, 6, 9, 0, 12, 11, 7, 13, 15, 1, 3, 14, 5, 2, 8, 4],
     [3, 15, 0, 6, 10, 1, 13, 8, 9, 4, 5, 11, 12, 7, 2, 14]],
    # S5
    [[2, 12, 4, 1, 7, 10, 11, 6, 8, 5, 3, 15, 13, 0, 14, 9],
     [14, 11, 2, 12, 4, 7, 13, 1, 5, 0, 15, 10, 3, 9, 8, 6],
     [4, 2, 1, 11, 10, 13, 7, 8, 15, 9, 12, 5, 6, 3, 0, 14],
     [11, 8, 12, 7, 1, 14, 2, 13, 6, 15, 0, 9, 10, 4, 5, 3]],
    # S6
    [[12, 1, 10, 15, 9, 2, 6, 8, 0, 13, 3, 4, 14, 7, 5, 11],
     [10, 15, 4, 2, 7, 12, 9, 5, 6, 1, 13, 14, 0, 11, 3, 8],
     [9, 14, 15, 5, 2, 8, 12, 3, 7, 0, 4, 10, 1, 13, 11, 6],
     [4, 3, 2, 12, 9, 5, 15, 10, 11, 14, 1, 7, 6, 0, 8, 13]],
    # S7
    [[4, 11, 2, 14, 15, 0, 8, 13, 3, 12, 9, 7, 5, 10, 6, 1],
     [13, 0, 11, 7, 4, 9, 1, 10, 14, 3, 5, 12, 2, 15, 8, 6],
     [1, 4, 11, 13, 12, 3, 7, 14, 10, 15, 6, 8, 0, 5, 9, 2],
     [6, 11, 13, 8, 1, 4, 10, 7, 9, 5, 0, 15, 14, 2, 3, 12]],
    # S8
    [[13, 2, 8, 4, 6, 15, 11, 1, 10, 9, 3, 14, 5, 0, 12, 7],
     [1, 15, 13, 8, 10, 3, 7, 4, 12, 5, 6, 11, 0, 14, 9, 2],
     [7, 11, 4, 1, 9, 12, 14, 2, 0, 6, 10, 13, 15, 3, 5, 8],
     [2, 1, 14, 7, 4, 10, 8, 13, 15, 12, 9, 0, 3, 5, 6, 11]]
]

P_TABLE = [16, 7, 20, 21, 29, 12, 28, 17,
           1, 15, 23, 26, 5, 18, 31, 10,
           2, 8, 24, 14, 32, 27, 3, 9,
           19, 13, 30, 6, 22, 11, 4, 25]

def permute(block, table):
    return "".join(block[i - 1] for i in table)

def generate_subkeys(key):
    key = permute(key, PC1_TABLE)

    c = key[:28]
    d = key[28:]

    subkeys = []
    for i in range(16):
        num_shifts = SHIFT_TABLE[i]
        c = c[num_shifts:] + c[:num_shifts]
        d = d[num_shifts:] + d[:num_shifts]
        subkey = permute(c + d, PC2_TABLE)
        subkeys.append(subkey)

    return subkeys

def xor(block1, block2):
    return "".join(str(int(b1) ^ int(b2)) for b1, b2 in zip(block1, block2))

def to_binary(n, bits):
    return format(n, '0' + str(bits) + 'b')

def from_binary(s):
    return int(s, 2)

def des_round_function(right_half, subkey):
  expanded_right = permute(right_half, E_TABLE)
  xored_output = xor(expanded_right, subkey)

  s_box_output = ""
  for i in range(8):
    box_input = xored_output[i*6 : (i+1)*6]
    row = from_binary(box_input[0] + box_input[5])
    col = from_binary(box_input[1:5])

    s_value = S_BOXES[i][row][col]
    s_box_output += to_binary(s_value, 4)

  permuted_output = permute(s_box_output, P_TABLE)
  return permuted_output

def des_encrypt(plaintext, key):
    plaintext = "".join(format(ord(c), '08b') for c in plaintext)
    key = "".join(format(ord(c), '08b') for c in key)

    while len(plaintext) % 64 != 0:
        plaintext += '0'

    subkeys = generate_subkeys(key)

    ciphertext = ""

    for i in range(0, len(plaintext), 64):
        block = plaintext[i:i+64]

        block = permute(block, IP_TABLE)

        left_half = block[:32]
        right_half = block[32:]

        for j in range(16):
            temp = left_half
            left_half = right_half
            right_half = xor(temp, des_round_function(right_half, subkeys[j]))

        block = right_half + left_half
        block = permute(block, FP_TABLE)
        ciphertext += block

    return ciphertext

def des_decrypt(ciphertext, key):
    key = "".join(format(ord(c), '08b') for c in key)
    subkeys = generate_subkeys(key)
    subkeys.reverse()

    plaintext = ""
    for i in range(0, len(ciphertext), 64):
        block = ciphertext[i:i+64]

        block = permute(block, IP_TABLE)
        left_half = block[:32]
        right_half = block[32:]

        for j in range(16):
            temp = left_half
            left_half = right_half
            right_half = xor(temp, des_round_function(right_half, subkeys[j]))

        block = right_half + left_half
        block = permute(block, FP_TABLE)
        plaintext += block

    return plaintext

# Note: The key should be 8 characters long (64 bits).
message = input("Enter your message: ")
key = "ABCDEFGH"

encrypted_binary = des_encrypt(message, key)
print(f"Original Text: {message}")
print(f"Encrypted Binary: {encrypted_binary}")

decrypted_binary = des_decrypt(encrypted_binary, key)

decrypted_text = ""
for i in range(0, len(decrypted_binary), 8):
    byte = decrypted_binary[i:i+8]
    decrypted_text += chr(int(byte, 2))

print(f"Decrypted Text: {decrypted_text}")

