class TranspositionCipher:
    def encrypt(self, text, key):
        self._check(key)
        return ''.join(text[col::key] for col in range(key))

    def decrypt(self, text, key):
        self._check(key)
        # Các cột đầu tiên dài hơn 1 ký tự nếu độ dài không chia hết cho khóa
        rows, extra = divmod(len(text), key)
        result = [''] * len(text)
        start = 0
        for col in range(min(key, len(text))):
            length = rows + (1 if col < extra else 0)
            result[col::key] = text[start:start + length]
            start += length
        return ''.join(result)

    def _check(self, key):
        if key < 1:
            raise ValueError("Khóa phải là số nguyên dương")
