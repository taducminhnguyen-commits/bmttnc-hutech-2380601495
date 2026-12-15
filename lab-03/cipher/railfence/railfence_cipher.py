class RailFenceCipher:
    """Rail Fence: viet van ban theo duong zig-zag tren `key` hang, doc lai theo tung hang."""

    def __init__(self):
        pass

    @staticmethod
    def _pattern(length, rails):
        """Tra ve danh sach chi so hang cua tung vi tri 0..length-1."""
        if rails < 2:
            return [0] * length
        rows, r, step = [], 0, 1
        for _ in range(length):
            rows.append(r)
            if r == 0:
                step = 1
            elif r == rails - 1:
                step = -1
            r += step
        return rows

    def rail_fence_encrypt(self, plain_text, num_rails):
        num_rails = int(num_rails)
        if num_rails < 1:
            raise ValueError("Number of rails must be >= 1")
        pattern = self._pattern(len(plain_text), num_rails)
        rails = [[] for _ in range(num_rails)]
        for ch, r in zip(plain_text, pattern):
            rails[r].append(ch)
        return "".join("".join(rail) for rail in rails)

    def rail_fence_decrypt(self, cipher_text, num_rails):
        num_rails = int(num_rails)
        if num_rails < 1:
            raise ValueError("Number of rails must be >= 1")
        pattern = self._pattern(len(cipher_text), num_rails)
        # so ky tu o moi hang
        counts = [pattern.count(r) for r in range(num_rails)]
        rails, pos = [], 0
        for c in counts:
            rails.append(list(cipher_text[pos:pos + c]))
            pos += c
        idx = [0] * num_rails
        out = []
        for r in pattern:
            out.append(rails[r][idx[r]])
            idx[r] += 1
        return "".join(out)
