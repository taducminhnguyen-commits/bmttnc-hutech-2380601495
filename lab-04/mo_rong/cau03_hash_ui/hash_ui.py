# Giao diện desktop cho Bài 03: MD5, SHA-256, SHA-3, BLAKE2
import hashlib
import tkinter as tk
from tkinter import ttk

from Crypto.Hash import SHA3_256

ALGORITHMS = {
    "MD5": lambda data: hashlib.md5(data).hexdigest(),
    "SHA-256": lambda data: hashlib.sha256(data).hexdigest(),
    "SHA-3 (256)": lambda data: SHA3_256.new(data).hexdigest(),
    "BLAKE2b (512)": lambda data: hashlib.blake2b(data, digest_size=64).hexdigest(),
}

def main():
    root = tk.Tk()
    root.title("Hàm băm")

    tk.Label(root, text="Chuỗi cần băm:").pack(anchor='w', padx=8, pady=(8, 0))
    text = tk.Text(root, width=70, height=6)
    text.pack(fill='both', expand=True, padx=8)

    algorithm = ttk.Combobox(root, values=list(ALGORITHMS), state='readonly')
    algorithm.current(0)
    algorithm.pack(pady=8)

    output = tk.Text(root, width=70, height=3, wrap='char')

    def calculate():
        data = text.get('1.0', 'end-1c').encode('utf-8')
        output.delete('1.0', 'end')
        output.insert('end', ALGORITHMS[algorithm.get()](data))

    tk.Button(root, text="Băm", command=calculate).pack()
    tk.Label(root, text="Kết quả:").pack(anchor='w', padx=8)
    output.pack(fill='x', padx=8, pady=(0, 8))
    root.mainloop()

if __name__ == "__main__":
    main()
