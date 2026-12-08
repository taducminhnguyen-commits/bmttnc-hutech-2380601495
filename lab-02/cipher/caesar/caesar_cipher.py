from cipher.caesar.alphabet import ALPHABET


class CaesarCipher:
    def __init__(self):
        self.alphabet = ALPHABET

    def encrypt_text(self, text: str, key: int) -> str:
        return self._shift(text, key)

    def decrypt_text(self, text: str, key: int) -> str:
        return self._shift(text, -key)

    def _shift(self, text: str, key: int) -> str:
        alphabet_len = len(self.alphabet)
        result = []
        for letter in text.upper():
            if letter not in self.alphabet:
                # Giữ nguyên khoảng trắng, chữ số, dấu câu
                result.append(letter)
                continue
            output_index = (self.alphabet.index(letter) + key) % alphabet_len
            result.append(self.alphabet[output_index])
        return "".join(result)
