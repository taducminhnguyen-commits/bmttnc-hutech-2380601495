# Giao diện desktop cho Bài 01. Chạy lab-04/aes_rsa_socket/server.py trước.
import queue
import socket
import threading
import tkinter as tk
from tkinter import messagebox, scrolledtext

from Crypto.Cipher import AES, PKCS1_OAEP
from Crypto.PublicKey import RSA
from Crypto.Util.Padding import pad, unpad

def encrypt_message(key, message):
    cipher = AES.new(key, AES.MODE_CBC)
    return cipher.iv + cipher.encrypt(pad(message.encode(), AES.block_size))

def decrypt_message(key, data):
    cipher = AES.new(key, AES.MODE_CBC, data[:AES.block_size])
    return unpad(cipher.decrypt(data[AES.block_size:]), AES.block_size).decode()

def send_data(sock, data):
    sock.sendall(len(data).to_bytes(4, 'big') + data)

def recv_exact(sock, size):
    data = b''
    while len(data) < size:
        chunk = sock.recv(size - len(data))
        if not chunk:
            raise ConnectionError("Connection closed")
        data += chunk
    return data

def connect():
    sock = socket.create_connection(('localhost', 12345))
    client_key = RSA.generate(2048)
    RSA.import_key(sock.recv(2048))  # khoá công khai của server
    sock.send(client_key.publickey().export_key(format='PEM'))
    aes_key = PKCS1_OAEP.new(client_key).decrypt(sock.recv(2048))
    return sock, aes_key

class ChatApp:
    def __init__(self, root, sock, aes_key):
        self.root, self.sock, self.aes_key = root, sock, aes_key
        self.inbox = queue.Queue()
        root.title("Chat mã hoá AES + RSA")

        self.log = scrolledtext.ScrolledText(root, width=60, height=20, state='disabled')
        self.log.pack(fill='both', expand=True, padx=8, pady=8)
        bottom = tk.Frame(root)
        bottom.pack(fill='x', padx=8, pady=(0, 8))
        self.entry = tk.Entry(bottom)
        self.entry.pack(side='left', fill='x', expand=True)
        self.entry.bind('<Return>', lambda event: self.send())
        self.entry.focus()
        tk.Button(bottom, text="Gửi", command=self.send).pack(side='left', padx=(8, 0))

        root.protocol('WM_DELETE_WINDOW', self.close)
        threading.Thread(target=self.receive, daemon=True).start()
        self.poll()

    def show(self, text):
        self.log.config(state='normal')
        self.log.insert('end', text + '\n')
        self.log.config(state='disabled')
        self.log.see('end')

    def receive(self):
        try:
            while True:
                size = int.from_bytes(recv_exact(self.sock, 4), 'big')
                data = recv_exact(self.sock, size)
                self.inbox.put("Nhận: " + decrypt_message(self.aes_key, data))
        except (OSError, ValueError):
            self.inbox.put("(Đã ngắt kết nối)")

    def poll(self):
        # Chỉ cập nhật giao diện từ luồng chính
        while not self.inbox.empty():
            self.show(self.inbox.get())
        self.root.after(100, self.poll)

    def send(self):
        message = self.entry.get()
        if not message:
            return
        if message == "exit":
            self.close()
            return
        try:
            send_data(self.sock, encrypt_message(self.aes_key, message))
        except OSError:
            self.show("(Không gửi được: mất kết nối)")
            return
        self.show("Bạn: " + message)
        self.entry.delete(0, 'end')

    def close(self):
        try:
            send_data(self.sock, encrypt_message(self.aes_key, "exit"))
        except OSError:
            pass
        self.sock.close()
        self.root.destroy()

def main():
    root = tk.Tk()
    try:
        sock, aes_key = connect()
    except (OSError, ValueError) as error:
        root.withdraw()
        messagebox.showerror("Lỗi", f"Không kết nối được server:\n{error}")
        return
    ChatApp(root, sock, aes_key)
    root.mainloop()

if __name__ == "__main__":
    main()
