import tkinter as tk

root = tk.Tk()
root.title("Chat Window")
chat_box = tk.Text(root, height=20, width=20)
chat_box.pack()
text_entry = tk.Entry(root, width=20)
text_entry.pack()
sub_butt = tk.Button(root, text="Send")
sub_butt.pack()

root.mainloop()
