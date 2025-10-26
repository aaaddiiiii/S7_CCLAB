import socket
import threading

HOST = '127.0.0.1'
PORT = 65432

s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
s.bind((HOST, PORT))
s.listen()
clients = {}

print(f"Server listening on {HOST}:{PORT}")


def handle_client(c):
    while True:
        try:
            data = c.recv(1024)
            if not data:
                username = clients.get(c, "Unknown")
                print(f"{username} disconnected")
                del clients[c]
                c.close()
                break
            msg = data.decode()
            for cl in clients:
                if cl != c:
                    cl.send(f"{clients[c]}: {msg}".encode())
        except:
            if c in clients:
                del clients[c]
            c.close()
            break


while True:
    conn, addr = s.accept()
    conn.send(b"USERNAME")
    username = conn.recv(1024).decode()
    clients[conn] = username
    print(f"{username} connected from {addr}")
    # Notify everyone
    for cl in clients:
        if cl == conn:
            cl.send(b"You entered the server")
        else:
            cl.send(f"{username} entered the server".encode())
    threading.Thread(target=handle_client, args=(conn,), daemon=True).start()
