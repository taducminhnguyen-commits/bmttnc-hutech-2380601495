# Giao diện desktop cho Bài 02: trao đổi khoá Diffie-Hellman giữa server và client
import queue
import threading
import tkinter as tk
from tkinter import scrolledtext

from cryptography.hazmat.primitives import serialization
from cryptography.hazmat.primitives.asymmetric import dh

def public_pem(private_key):
    return private_key.public_key().public_bytes(
        encoding=serialization.Encoding.PEM,
        format=serialization.PublicFormat.SubjectPublicKeyInfo,
    ).decode()

def run_exchange():
    parameters = dh.generate_parameters(generator=2, key_size=2048)
    server_key = parameters.generate_private_key()
    client_key = parameters.generate_private_key()
    server_secret = server_key.exchange(client_key.public_key())
    client_secret = client_key.exchange(server_key.public_key())
    return (
        f"Khoá công khai của server:\n{public_pem(server_key)}\n"
        f"Khoá công khai của client:\n{public_pem(client_key)}\n"
        f"Khoá bí mật phía server:\n{server_secret.hex()}\n\n"
        f"Khoá bí mật phía client:\n{client_secret.hex()}\n\n"
        f"Hai khoá giống nhau: {'CÓ' if server_secret == client_secret else 'KHÔNG'}\n"
    )

def main():
    root = tk.Tk()
    root.title("Trao đổi khoá Diffie-Hellman")
    results = queue.Queue()

    def start():
        button.config(state='disabled')
        status.config(text="Đang sinh tham số 2048-bit, vui lòng chờ...")
        threading.Thread(target=lambda: results.put(run_exchange()), daemon=True).start()
        poll()

    def poll():
        if results.empty():
            root.after(200, poll)
            return
        output.delete('1.0', 'end')
        output.insert('end', results.get())
        status.config(text="Hoàn tất")
        button.config(state='normal')

    button = tk.Button(root, text="Trao đổi khoá", command=start)
    button.pack(pady=8)
    status = tk.Label(root, text="")
    status.pack()
    output = scrolledtext.ScrolledText(root, width=80, height=30)
    output.pack(fill='both', expand=True, padx=8, pady=8)
    root.mainloop()

if __name__ == "__main__":
    main()
