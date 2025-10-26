import socket

HOST = '127.0.0.1'
PORT = 65432

with socket.socket(socket.AF_INET, socket.SOCK_DGRAM) as s:
    s.bind((HOST, PORT))
    print(f"UDP Listening on {HOST}:{PORT}")
    while True:
        data, addr = s.recvfrom(1024)
        if not data:
            continue
        msg = data.decode()
        print(f"Client {addr}: {msg}")
        reply = input("Server: ")
        s.sendto(reply.encode(), addr)
