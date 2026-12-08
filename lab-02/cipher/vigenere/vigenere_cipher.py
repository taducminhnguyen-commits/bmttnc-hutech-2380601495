from string import ascii_letters


class VigenereCipher:
    def vigenere_encrypt(self, plain_text, key):
        return self._process(plain_text, key, 1)

    def vigenere_decrypt(self, encrypted_text, key):
        return self._process(encrypted_text, key, -1)

    def _process(self, text, key, direction):
        if not key or any(k not in ascii_letters for k in key):
            raise ValueError("Khóa Vigenère chỉ gồm chữ cái A-Z và không được rỗng")
        result = ""
        key_index = 0
        for char in text:
            if char in ascii_letters:
                key_shift = ord(key[key_index % len(key)].upper()) - ord('A')
                base = ord('A') if char.isupper() else ord('a')
                result += chr((ord(char) - base + direction * key_shift) % 26 + base)
                key_index += 1
            else:
                result += char
        return result
