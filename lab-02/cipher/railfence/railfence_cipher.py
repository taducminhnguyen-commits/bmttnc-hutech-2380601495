class RailFenceCipher:
    def rail_fence_encrypt(self, plain_text, num_rails):
        rails = [[] for _ in range(num_rails)] if num_rails >= 2 else []
        for char, rail in zip(plain_text, self._pattern(len(plain_text), num_rails)):
            rails[rail].append(char)
        return ''.join(''.join(rail) for rail in rails)

    def rail_fence_decrypt(self, cipher_text, num_rails):
        pattern = self._pattern(len(cipher_text), num_rails)

        # Cắt bản mã thành từng hàng rào theo đúng độ dài
        rails = []
        start = 0
        for rail in range(num_rails):
            length = pattern.count(rail)
            rails.append(iter(cipher_text[start:start + length]))
            start += length

        return ''.join(next(rails[rail]) for rail in pattern)

    def _pattern(self, length, num_rails):
        """Trả về số thứ tự hàng của từng ký tự theo đường zigzag."""
        if num_rails < 2:
            raise ValueError("Số hàng rào phải từ 2 trở lên")
        pattern = []
        rail_index = 0
        direction = 1  # 1: đi xuống, -1: đi lên
        for _ in range(length):
            pattern.append(rail_index)
            if rail_index == 0:
                direction = 1
            elif rail_index == num_rails - 1:
                direction = -1
            rail_index += direction
        return pattern
