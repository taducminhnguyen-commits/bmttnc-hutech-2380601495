import os
import ecdsa

KEY_DIR = os.path.join(os.path.dirname(os.path.abspath(__file__)), "keys")
PRIVATE_KEY_PATH = os.path.join(KEY_DIR, "privateKey.pem")
PUBLIC_KEY_PATH = os.path.join(KEY_DIR, "publicKey.pem")


class ECCCipher:
    def __init__(self):
        os.makedirs(KEY_DIR, exist_ok=True)

    def generate_keys(self):
        sk = ecdsa.SigningKey.generate()          # Tao khoa rieng tu (mac dinh duong cong NIST192p)
        vk = sk.get_verifying_key()               # Lay khoa cong khai tu khoa rieng tu

        with open(PRIVATE_KEY_PATH, "wb") as p:
            p.write(sk.to_pem())

        with open(PUBLIC_KEY_PATH, "wb") as p:
            p.write(vk.to_pem())

    def load_keys(self):
        with open(PRIVATE_KEY_PATH, "rb") as p:
            sk = ecdsa.SigningKey.from_pem(p.read())

        with open(PUBLIC_KEY_PATH, "rb") as p:
            vk = ecdsa.VerifyingKey.from_pem(p.read())

        return sk, vk

    def sign(self, message, key):
        # Ky du lieu bang khoa rieng tu
        return key.sign(message.encode("utf-8"))

    def verify(self, message, signature, key):
        try:
            return key.verify(signature, message.encode("utf-8"))
        except ecdsa.BadSignatureError:
            return False
