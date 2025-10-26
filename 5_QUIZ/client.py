import socket
import threading
import tkinter as tk
from tkinter import simpledialog

HOST = '127.0.0.1'
PORT = 65432

c = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
c.connect((HOST, PORT))

root = tk.Tk()
root.withdraw()
username = simpledialog.askstring(
    "Username", "Enter your username:", parent=root)
root.title(username)
root.deiconify()

c.send(username.encode())

t = tk.Text(root, state='disabled', height=20, width=60)
t.pack(padx=10, pady=10)

e = tk.Entry(root, width=50)
e.pack(side='left', padx=10, pady=10)


def send_msg(event=None):
    msg = e.get()
    if msg:
        c.send(msg.encode())
        t.config(state='normal')
        t.insert(tk.END, f"You: {msg}\n")
        t.config(state='disabled')
        e.delete(0, tk.END)


e.bind('<Return>', send_msg)
b = tk.Button(root, text="Send", command=send_msg)
b.pack(side='left', padx=10)


def receive_msg():
    while True:
        try:
            data = c.recv(1024)
            if not data:
                break
            t.config(state='normal')
            t.insert(tk.END, f"{data.decode()}\n")
            t.config(state='disabled')
        except:
            break


threading.Thread(target=receive_msg, daemon=True).start()
root.mainloop()
