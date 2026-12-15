class VigenereCipher:
    """Vigenere: moi chu cai cua ban ro duoc dich theo chu cai tuong ung cua khoa (khoa lap lai)."""

    def __init__(self):
        pass

    @staticmethod
    def _clean_key(key):
        key = "".join(c for c in key.upper() if c.isalpha() and c.isascii())
        if not key:
            raise ValueError("Key must contain at least one letter A-Z")
        return key

    def _process(self, text, key, sign):
        key = self._clean_key(key)
        out, j = [], 0
        for ch in text:
            if ch.isascii() and ch.isalpha():
                base = ord("A") if ch.isupper() else ord("a")
                shift = ord(key[j % len(key)]) - ord("A")
                out.append(chr((ord(ch) - base + sign * shift) % 26 + base))
                j += 1                      # chi tang vi tri khoa khi gap chu cai
            else:
                out.append(ch)
        return "".join(out)

    def vigenere_encrypt(self, plain_text, key):
        return self._process(plain_text, key, +1)

    def vigenere_decrypt(self, cipher_text, key):
        return self._process(cipher_text, key, -1)
