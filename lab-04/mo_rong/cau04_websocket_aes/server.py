# Câu 04: server nhận thông điệp, mã hoá AES-CBC rồi gửi kết quả (base64) về client
import base64

import tornado.ioloop
import tornado.web
import tornado.websocket
from Crypto.Cipher import AES
from Crypto.Random import get_random_bytes
from Crypto.Util.Padding import pad

AES_KEY = get_random_bytes(16)

def encrypt_message(message):
    cipher = AES.new(AES_KEY, AES.MODE_CBC)
    ciphertext = cipher.encrypt(pad(message.encode('utf-8'), AES.block_size))
    return base64.b64encode(cipher.iv + ciphertext).decode('ascii')

class EncryptHandler(tornado.websocket.WebSocketHandler):
    def on_message(self, message):
        print(f"Received: {message}")
        self.write_message(encrypt_message(message))

def main():
    app = tornado.web.Application([(r"/websocket/", EncryptHandler)])
    app.listen(8889)
    print("Server running at ws://localhost:8889/websocket/")
    tornado.ioloop.IOLoop.current().start()

if __name__ == "__main__":
    main()
