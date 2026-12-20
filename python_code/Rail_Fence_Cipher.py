def encryptText(text, key):
    res = [""] * key
    row = 0
    down = True

    for ch in text:
        res[row] += ch

        if row == 0:
            down = True
        elif row == key - 1:
            down = False

        if down:
            row += 1
        else:
            row -= 1

    result = ""
    for i in range(key):
        result += res[i]

    return result


def decryptText(text, key):
    res = [[""] * len(text) for _ in range(key)]
    row = 0
    down = True

    for col in range(len(text)):
        res[row][col] = "*"

        if row == 0:
            down = True
        elif row == key - 1:
            down = False

        if down:
            row += 1
        else:
            row -= 1

    index = 0

    for i in range(key):
        for j in range(len(text)):
            if res[i][j] == '*':
                res[i][j] = text[index]
                index += 1

    result = ""
    row = 0
    down = True

    for col in range(len(text)):
        result += res[row][col]

        if row == 0:
            down = True
        elif row == key - 1:
            down = False

        if down:
            row += 1
        else:
            row -= 1

    return result


plain_text = input("Enter the text: ")
key = int(input("Enter the key: "))

encrypted = encryptText(plain_text, key)
print("Encrypted:", encrypted)

decrypted = decryptText(encrypted, key)
print("Decrypted:", decrypted)
