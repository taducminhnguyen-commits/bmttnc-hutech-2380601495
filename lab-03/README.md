# Lab 03 – Lập trình giao diện ứng dụng bảo mật (PyQt5 + Flask)

Ứng dụng desktop (PyQt5, thiết kế bằng Qt Designer) gọi API Flask để mã hoá / giải mã / ký số.
Hai phần chạy theo mô hình client – server: `api.py` là server, các file `*_cipher.py` ở thư mục gốc là client GUI.

## Cấu trúc

```
lab-03/
├── api.py                    # Flask API: Caesar, Vigenere, Rail Fence, Playfair, Transposition, RSA, ECC
├── requirements.txt
├── caesar_cipher.py          # GUI Bài 01  – Caesar
├── rsa_cipher.py             # GUI Bài 02  – RSA (tạo khoá, mã hoá, giải mã, ký, xác minh)
├── ecc_cipher.py             # GUI Bài 03  – ECC (tạo khoá, ký, xác minh)
├── vigenere_cipher.py        # GUI Mở rộng Câu 01
├── railfence_cipher.py       #   "
├── playfair_cipher.py        #   "
├── transposition_cipher.py   #   "
├── signature_cipher.py       # GUI Mở rộng Câu 02 – ký/xác minh RSA và ECC trên cùng một màn hình
├── ui/                       # *.ui (Qt Designer) và *.py sinh bằng pyuic5
├── cipher/                   # thuật toán: caesar, rsa, ecc, vigenere, railfence, playfair, transposition
├── platforms/                # (tuỳ chọn) plugin Qt của PyQt5, xem mục Lưu ý
├── tests/test_api.py         # kiểm thử API
└── docs/images/              # ảnh kết quả chạy
```

## Cài đặt và chạy

```bash
cd lab-03
pip install -r requirements.txt

# Terminal 1 – chạy server
python api.py

# Terminal 2 – chạy giao diện (mỗi lệnh một cửa sổ)
python caesar_cipher.py
python rsa_cipher.py          # bấm "Generate Keys" trước khi Encrypt / Sign
python ecc_cipher.py          # bấm "Generate Keys" trước khi Sign
python vigenere_cipher.py
python railfence_cipher.py
python playfair_cipher.py
python transposition_cipher.py
python signature_cipher.py
```

Chạy kiểm thử API: `python -m pytest -q tests` (trong thư mục `lab-03`).

Sinh lại code giao diện sau khi sửa file `.ui`: `pyuic5 -x ./ui/caesar.ui -o ./ui/caesar.py`.

## Danh sách API

| Phương thức | Đường dẫn | Dữ liệu gửi | Kết quả |
|---|---|---|---|
| POST | `/api/caesar/encrypt` · `decrypt` | `plain_text`/`cipher_text`, `key` | `encrypted_message` / `decrypted_message` |
| POST | `/api/vigenere/…`, `/api/railfence/…`, `/api/playfair/…`, `/api/transposition/…` | như Caesar | như Caesar |
| GET | `/api/rsa/generate_keys` | – | `message` |
| POST | `/api/rsa/encrypt` · `decrypt` | `message`/`ciphertext`, `key_type` | `encrypted_message` / `decrypted_message` (hex) |
| POST | `/api/rsa/sign` · `verify` | `message` (+ `signature`) | `signature` / `is_verified` |
| GET | `/api/ecc/generate_keys` | – | `message` |
| POST | `/api/ecc/sign` · `verify` | `message` (+ `signature`) | `signature` / `is_verified` |

## Kết quả

### Bài 01 – Caesar
![Caesar mã hoá](docs/images/02_caesar_encrypt.png)
![Caesar giải mã](docs/images/03_caesar_decrypt.png)

### Bài 02 – RSA
![RSA tạo khoá](docs/images/05_rsa_generate_keys.png)
![RSA mã hoá](docs/images/06_rsa_encrypt.png)
![RSA giải mã](docs/images/07_rsa_decrypt.png)
![RSA ký](docs/images/08_rsa_sign.png)
![RSA xác minh đúng](docs/images/09_rsa_verify_ok.png)
![RSA xác minh sai chữ ký](docs/images/10_rsa_verify_fail.png)

### Bài 03 – ECC
![ECC tạo khoá](docs/images/12_ecc_generate_keys.png)
![ECC ký](docs/images/13_ecc_sign.png)
![ECC xác minh đúng](docs/images/14_ecc_verify_ok.png)
![ECC xác minh sai chữ ký](docs/images/15_ecc_verify_fail.png)

### Mở rộng Câu 01 – Vigenère, Rail Fence, Playfair, Transposition
![Vigenere](docs/images/16_vigenere_encrypt.png)
![Rail Fence](docs/images/18_railfence_encrypt.png)
![Playfair](docs/images/20_playfair_encrypt.png)
![Transposition](docs/images/22_transposition_encrypt.png)

### Mở rộng Câu 02 – Chữ ký số RSA và ECC trên cùng một màn hình
![Signature OK](docs/images/25_signature_verify_ok.png)
![Signature ECC sai](docs/images/26_signature_ecc_fail.png)

## Lưu ý

- Khoá RSA 2048 bit, ký SHA-256; khoá ECC dùng thư viện `ecdsa` (NIST192p mặc định). Khoá lưu trong `cipher/*/keys/*.pem` và **được bỏ qua bởi `.gitignore`** (không đưa khoá riêng tư lên GitHub).
- Server chạy ở `127.0.0.1:5000`. Caesar dùng cùng đường dẫn API với lab-02 nên có thể chạy bằng `api.py` của lab-02 hoặc của lab này.
- Nếu trên Windows gặp lỗi *"could not find or load the Qt platform plugin"*, copy các file trong `<Python>\Lib\site-packages\PyQt5\Qt5\plugins\platforms` vào thư mục `platforms/`; các file trong `ui/` sẽ tự nhận.
- Playfair: I và J dùng chung ô, chỉ xử lý chữ cái A–Z; khi giải mã các chữ `X` đệm được loại bỏ.
