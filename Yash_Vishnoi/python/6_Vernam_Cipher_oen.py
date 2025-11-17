import random

def generate_key(plaintext_length):
    key = ''.join(random.choice('ABCDEFGHIJKLMNOPQRSTUVWXYZ') for _ in range(plaintext_length))
    return key

def vernam_encrypt(plaintext, key):
    plaintext = plaintext.replace(" ", "").upper()
    ciphertext = []

    for i in range(len(plaintext)):
        p = ord(plaintext[i]) - 65                  #y -->24
        k = ord(key[i % len(key)]) - 65             #b -->1
        c = p ^ k
        ciphertext.append(chr(c + 65))

    return "".join(ciphertext)

def vernam_decrypt(ciphertext, key):
    ciphertext = ciphertext.replace(" ", "").upper()
    plaintext = []

    for i in range(len(ciphertext)):
        c = ord(ciphertext[i]) - 65
        k = ord(key[i % len(key)]) - 65
        p = c ^ k
        plaintext.append(chr(p + 65))

    return "".join(plaintext)

def main():
    while True:
        print("\nMenu:")
        print("1. Encrypt")
        print("2. Decrypt")
        print("3. Quit")

        choice = input("Enter your choice (1/2/3): ")

        if choice == "1":
            plaintext = input("Enter the plaintext: ")
            key = generate_key(len(plaintext.replace(" ", "")))
            ciphertext = vernam_encrypt(plaintext, key)
            print("Generated Key:   ", key)
            print("Encrypted text:  ", ciphertext)
        elif choice == "2":
            ciphertext = input("Enter the ciphertext: ")
            key = input("Enter the key (must be same length as ciphertext): ")
            if len(ciphertext.replace(" ", "")) != len(key):
                print("Error: Key length must match ciphertext length!")
            else:
                plaintext = vernam_decrypt(ciphertext, key)
                print("Decrypted text:", plaintext)
        elif choice == "3":
            print("Exiting program.")
            break
        else:
            print("Invalid choice. Please enter 1, 2, or 3.")

if __name__ == "__main__":
    main()