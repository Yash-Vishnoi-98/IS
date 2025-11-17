def encrypt(key,plainText):
    cipherText=""
    for ch in plainText:
        if 'a' <= ch <= 'z':
            cipherText += chr(((ord(ch) - ord('a') + key) % 26) + ord('a'))
        elif 'A' <= ch <= 'Z':
            cipherText += chr(((ord(ch) - ord('A') + key) % 26) + ord('A'))
        elif '0' <= ch <= '9':
            cipherText += chr(((ord(ch) - ord('0') + key) % 10) + ord('0'))
        else:
            cipherText += ch
    return cipherText

def decrypt(key,cipherText):
    plainText = ""
    for ch in cipherText:
        if 'a' <= ch <= 'z':
            plainText += chr(((ord(ch) - ord('a') - key) % 26) + ord('a'))
        elif 'A' <= ch <= 'Z':
            plainText += chr(((ord(ch) - ord('A') - key) % 26) + ord('A'))
        elif '0' <= ch <= '9':
            plainText += chr(((ord(ch) - ord('0') - key) % 10) + ord('0'))
        else:
            plainText += ch
    return plainText

key = 7
plainText = "HELLOUSER1"

en = encrypt(key, plainText)
print("Encrypted:", en)

de = decrypt(key, en)
print("Decrypted:", de)