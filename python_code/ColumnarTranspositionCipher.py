def encryptText(text, key):
    col = len(key)

    # Padding
    while len(text) % col != 0:
        text += 'X'

    row = len(text) // col

    # Create matrix
    matrix = []
    index = 0

    for i in range(row):
        temp = []
        for j in range(col):
            temp.append(text[index])
            index += 1
        matrix.append(temp)

    # Read columns according to sorted key
    result = ""

    for k in sorted(key):
        j = key.index(k)

        for i in range(row):
            result += matrix[i][j]

    return result


def decryptText(text, key):
    col = len(key)
    row = len(text) // col

    # Create empty matrix
    matrix = [[""] * col for i in range(row)]

    index = 0

    # Fill columns according to sorted key
    for k in sorted(key):
        j = key.index(k)

        for i in range(row):
            matrix[i][j] = text[index]
            index += 1

    # Read row-wise
    result = ""

    for i in range(row):
        for j in range(col):
            result += matrix[i][j]

    return result


# Main function
plain_text = input("Enter the text: ")
key = input("Enter the key: ")

encrypted = encryptText(plain_text, key)
print("Encrypted text:", encrypted)

decrypted = decryptText(encrypted, key)
print("Decrypted text:", decrypted)
