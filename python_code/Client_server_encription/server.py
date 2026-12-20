
import socket
import threading

clients = []

def handle_client(conn, addr):
    print("Connected:", addr)

    while True:
        try:
            msg = conn.recv(1024).decode()

            if not msg:
                break

            print("Encrypted message:", msg)

            for client in clients:
                if client != conn:
                    client.send(msg.encode())

        except:
            break

    clients.remove(conn)
    conn.close()


server = socket.socket(socket.AF_INET, socket.SOCK_STREAM)

server.bind(("localhost", 1234))
server.listen()

print("Server waiting for clients...")

while True:
    conn, addr = server.accept()
    clients.append(conn)

    t = threading.Thread(target=handle_client, args=(conn, addr))
    t.start()
