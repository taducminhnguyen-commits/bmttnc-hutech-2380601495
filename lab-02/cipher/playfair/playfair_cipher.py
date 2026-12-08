from string import ascii_letters

ALPHABET = "ABCDEFGHIKLMNOPQRSTUVWXYZ"  # không có J (J được tính là I)


class PlayFairCipher:
    def create_playfair_matrix(self, key):
        key = self._clean(key)
        if not key:
            raise ValueError("Khóa Playfair phải có ít nhất một chữ cái")
        # dict.fromkeys: bỏ ký tự trùng nhưng giữ nguyên thứ tự
        letters = list(dict.fromkeys(key + ALPHABET))
        return [letters[i:i + 5] for i in range(0, 25, 5)]

    def find_letter_coords(self, matrix, letter):
        for row in range(len(matrix)):
            for col in range(len(matrix[row])):
                if matrix[row][col] == letter:
                    return row, col
        raise ValueError(f"Ký tự '{letter}' không có trong ma trận")

    def playfair_encrypt(self, plain_text, matrix):
        pairs = self._make_pairs(self._clean(plain_text))
        return "".join(self._transform(pair, matrix, 1) for pair in pairs)

    def playfair_decrypt(self, cipher_text, matrix):
        cipher_text = self._clean(cipher_text)
        pairs = [cipher_text[i:i + 2] for i in range(0, len(cipher_text), 2)]
        if any(len(p) != 2 or p[0] == p[1] for p in pairs):
            raise ValueError("Bản mã Playfair không hợp lệ")
        text = "".join(self._transform(pair, matrix, -1) for pair in pairs)
        return self._remove_padding(text)

    def _clean(self, text):
        if any(c.isalpha() and c not in ascii_letters for c in text):
            raise ValueError("Playfair chỉ nhận chữ cái không dấu A-Z")
        return "".join(c for c in text if c in ascii_letters).upper().replace("J", "I")

    def _filler(self, letter):
        return "Q" if letter == "X" else "X"

    def _make_pairs(self, text):
        pairs = []
        i = 0
        while i < len(text):
            first = text[i]
            if i + 1 < len(text) and text[i + 1] != first:
                pairs.append(first + text[i + 1])
                i += 2
            else:
                # Hai ký tự trùng nhau hoặc bị lẻ: chèn ký tự đệm
                pairs.append(first + self._filler(first))
                i += 1
        return pairs

    def _transform(self, pair, matrix, step):
        row1, col1 = self.find_letter_coords(matrix, pair[0])
        row2, col2 = self.find_letter_coords(matrix, pair[1])
        if row1 == row2:      # cùng hàng
            return matrix[row1][(col1 + step) % 5] + matrix[row2][(col2 + step) % 5]
        if col1 == col2:      # cùng cột
            return matrix[(row1 + step) % 5][col1] + matrix[(row2 + step) % 5][col2]
        return matrix[row1][col2] + matrix[row2][col1]  # hình chữ nhật

    def _remove_padding(self, text):
        result = ""
        for i in range(0, len(text), 2):
            first, second = text[i], text[i + 1]
            is_last = i + 2 == len(text)
            padded = second == self._filler(first) and (is_last or text[i + 2] == first)
            result += first if padded else first + second
        return result
