ALPHABET = "ABCDEFGHIJKLMNOPQRSTUVWXYZ"


class CaesarCipher:
    def __init__(self):
        self.alphabet = ALPHABET

    def _shift(self, text, key):
        result = []
        for ch in text:
            if ch.upper() in self.alphabet:
                idx = self.alphabet.index(ch.upper())
                new = self.alphabet[(idx + key) % 26]
                result.append(new if ch.isupper() else new.lower())
            else:
                result.append(ch)
        return "".join(result)

    def encrypt_text(self, text, key):
        return self._shift(text, key)

    def decrypt_text(self, text, key):
        return self._shift(text, -key)
