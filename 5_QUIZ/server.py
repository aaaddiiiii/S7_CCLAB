import socket
import threading
import time

HOST = '127.0.0.1'
PORT = 65432

s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
s.bind((HOST, PORT))
s.listen()
clients = {}
scores = {}
ready_clients = []

questions = [
    ("Capital of France?", "Paris"),
    ("5 + 7 = ?", "12"),
    ("Python keyword to define a function?", "def"),
    ("Color of the sky?", "blue"),
    ("2 * 6 = ?", "12")
]


def handle_client(c):
    username = c.recv(1024).decode()
    clients[c] = username
    scores[c] = 0
    ready_clients.append(c)
    c.send(f"Welcome {username}! Waiting for quiz to start...\n".encode())


while len(ready_clients) < 2:
    conn, addr = s.accept()
    conn.send(b"Enter username:")
    threading.Thread(target=handle_client, args=(conn,), daemon=True).start()
    time.sleep(0.1)

time.sleep(1)
for c in ready_clients:
    c.send(b"Quiz starting!\n")

for q, ans in questions:
    for c in ready_clients:
        c.send(f"Question: {q} (10s)\n".encode())
    start = time.time()
    answered = {}
    while time.time() - start < 10:
        for c in ready_clients:
            try:
                c.settimeout(0.1)
                data = c.recv(1024)
                if data and c not in answered:
                    if data.decode().strip().lower() == ans.lower():
                        scores[c] += 10
                    answered[c] = True
            except:
                continue
    for c in ready_clients:
        c.send(f"Correct answer: {ans}\n".encode())

results = sorted(scores.items(), key=lambda x: -x[1])
for idx, (c, pts) in enumerate(results, 1):
    for cl in ready_clients:
        cl.send(f"{idx}. {clients[c]} - {pts} pts\n".encode())

s.close()
