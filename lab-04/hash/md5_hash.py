import math

# Số bit xoay trái của từng bước (RFC 1321)
SHIFTS = ([7, 12, 17, 22] * 4 + [5, 9, 14, 20] * 4 +
          [4, 11, 16, 23] * 4 + [6, 10, 15, 21] * 4)

# 64 hằng số T[i] = floor(|sin(i + 1)| * 2^32)
CONSTANTS = [int(abs(math.sin(i + 1)) * 2**32) & 0xFFFFFFFF for i in range(64)]

def left_rotate(value, shift):
    return ((value << shift) | (value >> (32 - shift))) & 0xFFFFFFFF

def md5(message):
    # Khởi tạo các biến ban đầu
    a = 0x67452301
    b = 0xEFCDAB89
    c = 0x98BADCFE
    d = 0x10325476

    # Tiền xử lý chuỗi văn bản (độ dài tính bằng bit)
    original_length = (len(message) * 8) & 0xFFFFFFFFFFFFFFFF
    message += b'\x80'
    while len(message) % 64 != 56:
        message += b'\x00'
    message += original_length.to_bytes(8, 'little')

    # Chia chuỗi thành các block 512-bit
    for i in range(0, len(message), 64):
        block = message[i:i+64]
        words = [int.from_bytes(block[j:j+4], 'little') for j in range(0, 64, 4)]

        a0, b0, c0, d0 = a, b, c, d

        # Vòng lặp chính của thuật toán MD5
        for j in range(64):
            if j < 16:
                f = (b & c) | ((~b) & d)
                g = j
            elif j < 32:
                f = (d & b) | ((~d) & c)
                g = (5*j + 1) % 16
            elif j < 48:
                f = b ^ c ^ d
                g = (3*j + 5) % 16
            else:
                f = c ^ (b | (~d))
                g = (7*j) % 16

            temp = d
            d = c
            c = b
            total = (a + f + CONSTANTS[j] + words[g]) & 0xFFFFFFFF
            b = (b + left_rotate(total, SHIFTS[j])) & 0xFFFFFFFF
            a = temp

        a = (a + a0) & 0xFFFFFFFF
        b = (b + b0) & 0xFFFFFFFF
        c = (c + c0) & 0xFFFFFFFF
        d = (d + d0) & 0xFFFFFFFF

    # Kết quả ghép theo thứ tự little-endian
    return b''.join(x.to_bytes(4, 'little') for x in (a, b, c, d)).hex()

if __name__ == "__main__":
    input_string = input("Nhập chuỗi cần băm: ")
    md5_hash = md5(input_string.encode('utf-8'))

    print("Mã băm MD5 của chuỗi '{}' là: {}".format(input_string, md5_hash))
