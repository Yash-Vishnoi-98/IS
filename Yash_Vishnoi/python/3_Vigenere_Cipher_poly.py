def vigenere_cipher(text, key, encrypt=True):
    factor = 1 if encrypt else -1
    result = []
    j = 0
    for char in text:
        if char.isalpha():
            base = ord('A') if char.isupper() else ord('a')     # 65
            k = ord(key[j % len(key)].upper()) - ord('A')       # 0
            shifted = chr((ord(char) - base + factor * k) % 26 + base)
            result.append(shifted)
        else:
            result.append(char)
        j += 1
    return ''.join(result)


def menu():
    while True:
        print("Vigenere Cipher Menu:")
        print("1. Encrypt")
        print("2. Decrypt")
        print("3. Exit")

        choice = input("Enter your choice (1/2/3): ")

        if choice == '1':
            plaintext = input("Enter the plaintext: ")
            key = input("Enter the key: ")
            ciphertext = vigenere_cipher(plaintext, key)
            print(f'Encrypted text: {ciphertext}')
        elif choice == '2':
            ciphertext = input("Enter the ciphertext: ")
            key = input("Enter the key: ")
            decrypted_text = vigenere_cipher(ciphertext, key, encrypt=False)
            print(f'Decrypted text: {decrypted_text}')

        elif choice == '3':
            print("Exiting program.")
            break
        else:
            print("Invalid choice. Please enter 1, 2 or 3.")


if __name__ == "__main__":
    menu()
