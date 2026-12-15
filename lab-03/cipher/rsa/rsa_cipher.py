import os
import rsa

KEY_DIR = os.path.join(os.path.dirname(os.path.abspath(__file__)), "keys")
PRIVATE_KEY_PATH = os.path.join(KEY_DIR, "privateKey.pem")
PUBLIC_KEY_PATH = os.path.join(KEY_DIR, "publicKey.pem")
KEY_BITS = 2048


class RSACipher:
    def __init__(self):
        os.makedirs(KEY_DIR, exist_ok=True)

    def generate_keys(self):
        public_key, private_key = rsa.newkeys(KEY_BITS)
        with open(PRIVATE_KEY_PATH, "wb") as p:
            p.write(private_key.save_pkcs1("PEM"))
        with open(PUBLIC_KEY_PATH, "wb") as p:
            p.write(public_key.save_pkcs1("PEM"))

    def load_keys(self):
        with open(PRIVATE_KEY_PATH, "rb") as p:
            private_key = rsa.PrivateKey.load_pkcs1(p.read())
        with open(PUBLIC_KEY_PATH, "rb") as p:
            public_key = rsa.PublicKey.load_pkcs1(p.read())
        return private_key, public_key

    def encrypt(self, message, key):
        return rsa.encrypt(message.encode("utf-8"), key)

    def decrypt(self, ciphertext, key):
        try:
            return rsa.decrypt(ciphertext, key).decode("utf-8")
        except Exception:
            return False

    def sign(self, message, key):
        return rsa.sign(message.encode("utf-8"), key, "SHA-256")

    def verify(self, message, signature, key):
        try:
            return rsa.verify(message.encode("utf-8"), signature, key) == "SHA-256"
        except rsa.VerificationError:
            return False
