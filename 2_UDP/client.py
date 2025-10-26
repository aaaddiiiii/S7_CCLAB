import socket

HOST = '127.0.0.1'
PORT = 65432

with socket.socket(socket.AF_INET, socket.SOCK_DGRAM) as c:
    while True:
        message = input("Client: ")
        if message.lower() == "exit":
            print("Client exited.")
            break
        c.sendto(message.encode(), (HOST, PORT))
        data, addr = c.recvfrom(1024)
        print("Server:", data.decode())
