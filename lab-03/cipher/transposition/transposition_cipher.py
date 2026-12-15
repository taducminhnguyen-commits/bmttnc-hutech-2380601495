import math


class TranspositionCipher:
    """Columnar transposition: ghi van ban thanh cac hang `key` cot, doc lai theo tung cot."""

    def __init__(self):
        pass

    @staticmethod
    def _check(key):
        key = int(key)
        if key < 1:
            raise ValueError("Key must be >= 1")
        return key

    def encrypt(self, text, key):
        key = self._check(key)
        return "".join(text[col::key] for col in range(key))

    def decrypt(self, text, key):
        key = self._check(key)
        n = len(text)
        rows = math.ceil(n / key)
        # so cot day du (co `rows` ky tu); cac cot con lai co `rows - 1` ky tu
        full_cols = n - (rows - 1) * key if rows else 0
        lengths = [rows if c < full_cols else rows - 1 for c in range(key)]
        cols, pos = [], 0
        for L in lengths:
            cols.append(text[pos:pos + L])
            pos += L
        return "".join(cols[c][r] for r in range(rows) for c in range(key) if r < len(cols[c]))
