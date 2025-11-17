import string
import random 

def generate_key():
    alphabet = list(string.ascii_uppercase)
    shuffled = alphabet[:]
    random.shuffle(shuffled)
    return dict(zip(alphabet, shuffled))

def monoalphabetic_encrypt(text, key_map):
    result = []
    for char in text:
        if char.isalpha():
            if char.isupper():
                result.append(key_map[char])
            else:
                result.append(key_map[char.upper()].lower())
        else:
            result.append(char)
    return ''.join(result)

def monoalphabetic_decrypt(text, key_map):

    reverse_map = {v: k for k, v in key_map.items()}
    result = []
    for char in text:
        if char.isalpha():
            if char.isupper():
                result.append(reverse_map[char])
            else:
                result.append(reverse_map[char.upper()].lower())
        else:
            result.append(char)
    return ''.join(result)

def menu():
    key_map = generate_key()
    print("Generated Substitution Key (A-Z):")
    print("".join(key_map.keys()))
    print("".join(key_map.values()))
    print()

    while True:
        print("Monoalphabetic Substitution Cipher Menu:")
        print("1. Encrypt")
        print("2. Decrypt")
        print("3. Exit")

        choice = input("Enter your choice (1/2/3): ")

        if choice == '1':
            plaintext = input("Enter the plaintext: ")
            ciphertext = monoalphabetic_encrypt(plaintext, key_map)
            print(f"Encrypted text: {ciphertext}\n")

        elif choice == '2':
            ciphertext = input("Enter the ciphertext: ")
            decrypted_text = monoalphabetic_decrypt(ciphertext, key_map)
            print(f"Decrypted text: {decrypted_text}\n")

        elif choice == '3':
            print("Exiting program.")
            break
        else:
            print("Invalid choice. Please enter 1, 2 or 3.\n")

if __name__ == "__main__":
    menu()