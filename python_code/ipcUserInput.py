
from multiprocessing import Process, Pipe

def sender(conn, message):
    conn.send(message)
    print("Message sent:", message)
    conn.close()

def receiver(conn):
    message = conn.recv()
    print("Message received:", message)
    conn.close()


if __name__ == "__main__":

    message = input("Enter the message: ")

    parent_conn, child_conn = Pipe()

    p1 = Process(target=sender, args=(parent_conn, message))
    p2 = Process(target=receiver, args=(child_conn,))

    p1.start()
    p2.start()

    p1.join()
    p2.join()
