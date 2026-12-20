from multiprocessing import Process, Pipe

def sender(conn):
    message = "Hello from Process 1"
    conn.send(message)
    print("Message sent:", message)
    conn.close()

def receiver(conn):
    message = conn.recv()
    print("Message received:", message)
    conn.close()


if __name__ == "__main__":

    parent_conn, child_conn = Pipe()

    p1 = Process(target=sender, args=(parent_conn,))
    p2 = Process(target=receiver, args=(child_conn,))

    p1.start()
    p2.start()

    p1.join()
    p2.join()



'''
1. What is the question asking?
The question says:

"Write a Python program to demonstrate communication between two processes using IPC."

Let's break it down.

What is IPC?

IPC stands for Inter-Process Communication.

Suppose two programs are running independently:

Process 1 wants to send some information.

Process 2 wants to receive that information.

The mechanism used to exchange information between these processes is called IPC.

What does the question want us to do?

It wants us to:

Create two separate processes.

Process 1 should send a message.

Process 2 should receive that message.

Process 2 should display the received message.

We will use a Pipe for communication.

Think of a Pipe as a telephone connection between two processes. One process speaks, and the other listens.
'''