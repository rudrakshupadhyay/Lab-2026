import socket

client = socket.socket(socket.AF_INET, socket.SOCK_STREAM)

client.connect(("localhost", 12345))

msg = input("Enter your message: ")

client.send(msg.encode())

response = client.recv(1024).decode()

print("Server response:", response)

client.close()

'''
1. What is the question asking?
The question asks you to create a client-server communication system using socket programming and multithreading.

Let's break it into parts.
What is client-server communication?
There are two components:
- Server: Waits for clients, receives their messages and sends responses.
- Client: Connects to the server, sends a message and receives a response.
For example:
One Server

Receives messages and sends replies

Client 1
Thread 1
Message: Hello

Client 2
Thread 2
Message: How are you?


Both clients communicate with the same server concurrently.

What does the question specifically require?
There are four requirements:
1. Create a server using socket programming.
2. Allow multiple clients to connect to the server.
3. Use multithreading so that each client is handled independently.
4. Receive a message from each client and send a response to that particular client.
Why multithreading?

Suppose Client 1 connects and starts communicating. Without multithreading, the server might remain busy handling Client 1 and not handle Client 2 until Client 1 finishes.

With multithreading, the server creates a separate thread for each client.

That is the main concept being tested.
'''