import socket
import threading

def receive(client):
    while True:
        try:
            msg = client.recv(1024).decode()

            if not msg:
                break

            print("\nMessage from other client:", msg)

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

    client.send(msg.encode())

client.close()
