def encrypt(text, key):
    result = ""

    for ch in text:
        if ch.isupper():
            result += chr((ord(ch) - 65 + key) % 26 + 65)

        elif ch.islower():
            result += chr((ord(ch) - 97 + key) % 26 + 97)

        else:
            result += ch

    return result


def decrypt(text, key):
    return encrypt(text, -key)


print("Enter the input string")
plain_text = input("Enter the String: ")
key = int(input("Enter the key: "))

encryptedText = encrypt(plain_text, key)
print("The encrypted string:", encryptedText)

decryptedText = decrypt(encryptedText, key)
print("The decrypted string:", decryptedText)