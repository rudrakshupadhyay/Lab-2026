
import socket
import threading

key = 3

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


def receive(client):
    while True:
        try:
            msg = client.recv(1024).decode()

            if not msg:
                break

            original = decrypt(msg, key)
            print("\nReceived message:", original)

        except:
            break


client = socket.socket(socket.AF_INET, socket.SOCK_STREAM)

client.connect(("localhost", 1234))

t = threading.Thread(target=receive, args=(client,))
t.start()

while True:
    msg = input("Enter message (exit to quit): ")

    if msg == "exit":
        break

    encrypted = encrypt(msg, key)

    print("Encrypted message:", encrypted)

    client.send(encrypted.encode())

client.close()
