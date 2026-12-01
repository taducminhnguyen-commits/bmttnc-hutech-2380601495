import re

chuoi = input("Nhập chuỗi: ")
# Theo kết quả mẫu của đề: tổng dương cộng mọi cụm chữ số (không xét dấu),
# tổng âm chỉ cộng các cụm có dấu '-' đứng trước
duong = sum(int(x) for x in re.findall(r"\d+", chuoi))
am = sum(int(x) for x in re.findall(r"-\d+", chuoi))
print(f"Giá trị dương: {duong}. Giá trị âm: {am}.")
