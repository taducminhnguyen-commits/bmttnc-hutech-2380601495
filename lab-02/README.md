# Lab 02 - Mã hoá với Python

Caesar, Vigenère, Rail Fence, Playfair, Transposition: API (Flask) và giao diện web.

## Cấu trúc
- `cipher/`: thuật toán
- `api.py`: API, cổng 5000 (Bài 01-05)
- `app.py`: web, cổng 5050 (Bài 06 và bài mở rộng câu 01, 02)
- `templates/`: giao diện
- `postman/`: collection để Import vào Postman

## Chạy
```
cd lab-02
pip install -r requirements.txt
python api.py     # http://127.0.0.1:5000/api/...
python app.py     # http://127.0.0.1:5050
```

## Kết quả kiểm thử mẫu
| Thuật toán | Bản rõ | Khóa | Bản mã |
|---|---|---|---|
| Caesar | HUTECH | 3 | KXWHFK |
| Vigenère | HUTECH | ABC | HVVEDJ |
| Rail Fence | HUTECHUNIVERSITY | 3 | HCISUEHNVRIYTUET |
| Playfair | HOMNAYHANHDONG | MONARCHY | FHOANBBOOYHRYQ |
| Transposition | HUTECH | 3 | HEUCTH |

## Điểm chỉnh sửa so với code trong giáo trình
- Transposition: hàm giải mã in trong sách chỉ đúng với một số trường hợp (ví dụ `HUTECH`, khóa 3). Với khóa 2, bản mã `HTCUEH` không giải lại được thành `HUTECH`.
- Caesar: không còn lỗi khi bản rõ có khoảng trắng, số, dấu câu.
- Vigenère: kiểm tra khóa; ký tự có dấu được giữ nguyên.
- Rail Fence: báo lỗi khi số hàng nhỏ hơn 2.
- Playfair: bỏ ký tự trùng trong khóa; chèn X (hoặc Q) giữa hai chữ trùng trong một cặp; sửa bước bỏ ký tự đệm khi giải mã.
- API trả mã 400 kèm thông báo khi dữ liệu sai; web chống XSS.
- Menu: thay liên kết RSA (chưa có trong bài này) bằng 4 thuật toán của bài mở rộng.

## Giới hạn
- Playfair coi J là I, bỏ khoảng trắng, số, dấu câu. Khi giải mã, một chữ X thật nằm ở vị trí
  ký tự đệm cũng sẽ bị bỏ.
- Ví dụ lý thuyết Playfair trong sách thay chữ L thứ hai bằng X (làm mất một chữ L). Code này chèn X
  theo quy tắc chuẩn nên `HELLOWORLD` (khóa KEYWORD) ra `GYIZSCOKCFBU`, không phải `GYIZKOKCGC`.
- `debug=True` và `host="0.0.0.0"` theo giáo trình, chỉ dùng để thực hành, không chạy trên mạng công cộng.
