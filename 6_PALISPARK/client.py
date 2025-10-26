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
username = simpledialog.askstring("Name", "Enter your name:", parent=root)
root.title(username)
root.deiconify()

t = tk.Text(root, state='disabled', height=15, width=60)
t.pack(padx=10, pady=10)

e = tk.Entry(root, width=50)
e.pack(side='left', padx=10, pady=10)


def send_words(event=None):
    words = e.get()
    if words:
        c.send(words.encode())
        t.config(state='normal')
        t.insert(tk.END, f"You sent: {words}\n")
        t.config(state='disabled')
        e.delete(0, tk.END)
        threading.Thread(target=receive_result, daemon=True).start()


def receive_result():
    try:
        data = c.recv(1024)
        if data:
            t.config(state='normal')
            t.insert(tk.END, f"Palindrome words: {data.decode()}\n")
            t.config(state='disabled')
    except:
        pass


e.bind('<Return>', send_words)
b = tk.Button(root, text="Send", command=send_words)
b.pack(side='left', padx=10)

root.mainloop()
c.close()
