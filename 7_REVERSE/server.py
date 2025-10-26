import socket
import threading

HOST = '127.0.0.1'
PORT = 65432

s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
s.bind((HOST, PORT))
s.listen()
clients = {}


def handle_client(c):
    username = c.recv(1024).decode()
    clients[c] = username
    c.send(f"Welcome {username}!".encode())
    while True:
        try:
            data = c.recv(1024)
            if not data:
                break
            msg = data.decode()
            reversed_msg = " ".join([w[::-1]
                                    for w in msg.split()])  # Reverse each word
            for cl in clients:
                if cl != c:
                    cl.send(f"{clients[c]}: {reversed_msg}".encode())
        except:
            break
    del clients[c]
    c.close()


while True:
    conn, addr = s.accept()
    threading.Thread(target=handle_client, args=(conn,), daemon=True).start()
