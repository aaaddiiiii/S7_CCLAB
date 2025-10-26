import socket

HOST = '127.0.0.1'
PORT = 65432

with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as c:
    c.connect((HOST, PORT))
    print(f"Connected to {HOST}:{PORT}")
    while True:
        msg = input("Client: ")
        if msg.lower() == "exit":
            break
        c.sendall(msg.encode())
        data = c.recv(1024)
        print("Server:", data.decode())
