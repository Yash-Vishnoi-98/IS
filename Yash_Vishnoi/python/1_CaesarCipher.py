def caesar_cipher(text, key, encrypt=True):
    result = ""
    factor = (1 if encrypt else -1)
    for letter in text:
        if letter.isupper():
            result += chr((((ord(letter) - ord('A'))+key*factor) %
                          26)+ord('A'))
        elif letter.islower():
            result += chr((((ord(letter) - ord('a'))+key*factor) %
                          26)+ord('a'))
        else:
            result += letter
    return result


def menu():
    while True:
        print("Caesar Cipher Menu:")
        print("1. Encrypt")
        print("2. Decrypt")
        print("3. Exit")

        choice = input("Enter your choice (1/2/3): ")

        if choice == '1':
            plaintext = input("Enter the plaintext: ")
            shift_amount = int(input("Enter the shift amount: "))
            ciphertext = caesar_cipher(plaintext, shift_amount)
            print(f'Encrypted text: {ciphertext}')
        elif choice == '2':
            ciphertext = input("Enter the ciphertext: ")
            shift_amount = int(input("Enter the shift amount: "))
            decrypted_text = caesar_cipher(
                ciphertext, shift_amount, encrypt=False)
            print(f'Decrypted text: {decrypted_text}')
        elif choice == '3':
            print("Exiting program.")
            break
        else:
            print("Invalid choice. Please enter 1, 2, or 3.")


if __name__ == "__main__":
    menu()
