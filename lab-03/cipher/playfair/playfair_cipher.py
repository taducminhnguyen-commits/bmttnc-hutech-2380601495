class PlayfairCipher:
    """Playfair 5x5 (I va J dung chung o). Van ban chi xu ly cac chu cai A-Z."""

    def __init__(self):
        pass

    @staticmethod
    def _letters(text):
        return [c for c in text.upper().replace("J", "I") if "A" <= c <= "Z"]

    def create_playfair_matrix(self, key):
        seen, matrix = [], []
        for c in self._letters(key) + list("ABCDEFGHIKLMNOPQRSTUVWXYZ"):
            if c not in seen:
                seen.append(c)
        for i in range(0, 25, 5):
            matrix.append(seen[i:i + 5])
        return matrix

    @staticmethod
    def _find(matrix, ch):
        for r in range(5):
            for c in range(5):
                if matrix[r][c] == ch:
                    return r, c

    def _pairs(self, text):
        letters, pairs, i = self._letters(text), [], 0
        while i < len(letters):
            a = letters[i]
            b = letters[i + 1] if i + 1 < len(letters) else "X"
            if a == b:                      # hai chu giong nhau -> chen X
                pairs.append((a, "X"))
                i += 1
            else:
                pairs.append((a, b))
                i += 2
        return pairs

    def _transform(self, pairs, matrix, step):
        out = []
        for a, b in pairs:
            r1, c1 = self._find(matrix, a)
            r2, c2 = self._find(matrix, b)
            if r1 == r2:                    # cung hang
                out += [matrix[r1][(c1 + step) % 5], matrix[r2][(c2 + step) % 5]]
            elif c1 == c2:                  # cung cot
                out += [matrix[(r1 + step) % 5][c1], matrix[(r2 + step) % 5][c2]]
            else:                           # hinh chu nhat
                out += [matrix[r1][c2], matrix[r2][c1]]
        return "".join(out)

    def playfair_encrypt(self, plain_text, matrix_key):
        matrix = self.create_playfair_matrix(matrix_key)
        return self._transform(self._pairs(plain_text), matrix, +1)

    def playfair_decrypt(self, cipher_text, matrix_key):
        matrix = self.create_playfair_matrix(matrix_key)
        letters = self._letters(cipher_text)
        if len(letters) % 2:
            raise ValueError("Cipher text must contain an even number of letters")
        pairs = [(letters[i], letters[i + 1]) for i in range(0, len(letters), 2)]
        text = self._transform(pairs, matrix, -1)
        # Bo cac chu X dem: X nam giua hai chu giong nhau, va X o cuoi cung
        cleaned = []
        for i, ch in enumerate(text):
            if (ch == "X" and 0 < i < len(text) - 1 and text[i - 1] == text[i + 1]):
                continue
            cleaned.append(ch)
        if cleaned and cleaned[-1] == "X":
            cleaned.pop()
        return "".join(cleaned)
