# Lab 02 - Mã hoá với Python (Flask + Postman)

Các mật mã cổ điển: Caesar, Vigenère, Rail Fence, Playfair, Transposition.
Mỗi mật mã có API (Flask, cổng 5000) và giao diện web (Flask, cổng 5050).

## Cấu trúc

```
Lab02_Python/
├── .vscode/                     # Cấu hình VS Code (chạy/debug api.py, app.py)
├── .gitignore
└── lab-02/
    ├── requirements.txt         # Flask
    ├── api.py                   # API JSON (http://127.0.0.1:5000/api/...)
    ├── app.py                   # Giao diện web (http://127.0.0.1:5050)
    ├── cipher/
    │   ├── caesar/              # alphabet.py, caesar_cipher.py, __init__.py
    │   ├── vigenere/            # vigenere_cipher.py, __init__.py
    │   ├── railfence/           # railfence_cipher.py, __init__.py
    │   ├── playfair/            # playfair_cipher.py, __init__.py
    │   └── transposition/       # transposition_cipher.py, __init__.py
    ├── templates/               # base, index, caesar, vigenere, railfence, playfair, transposition
    ├── postman/                 # Collection + Globals import sẵn vào Postman
    ├── test_ciphers.py          # Kiểm tra thuật toán, API và web: python test_ciphers.py
    ├── run_api.bat              # Double-click để chạy API (Windows)
    ├── run_web.bat              # Double-click để chạy web (Windows)
    └── setup_venv.bat           # (được gọi tự động) tìm Python, tạo venv, cài Flask
```

Cấu trúc này là kết quả cuối của đề (đã gộp `ex01` ra ngoài, dùng chung thư mục `cipher`).

## Cách chạy

Cần cài Python 3.9+ (kiểm tra: gõ `py --version` hoặc `python --version` trong Command Prompt).

**Cách 1 - nhanh nhất (Windows):** vào thư mục `lab-02`, double-click `run_api.bat` (API) hoặc `run_web.bat` (web).
Lần đầu nó tự tìm Python (lệnh `py`, `python` hoặc thư mục cài đặt, không cần tick *Add to PATH*), tạo môi trường ảo `venv`
và cài Flask (cần có mạng), các lần sau chạy luôn.

**Cách 2 - Terminal trong VS Code** (mở thư mục `Lab02_Python`, Ctrl+Shift+`):
```
cd lab-02
python -m venv venv
venv\Scripts\activate
pip install -r requirements.txt
python api.py
```
Nếu `python` báo *Python was not found; run without arguments to install from the Microsoft Store* thì thay `python -m venv venv`
bằng `py -3 -m venv venv` (máy chưa thêm Python vào PATH). Sau khi kích hoạt `venv` thì `python` trong Terminal đó chạy bình thường.
Chạy web: mở một Terminal khác (nút Split Terminal), kích hoạt `venv` rồi gõ `python app.py`.
Nếu PowerShell báo *running scripts is disabled* khi chạy `activate` thì dùng Cách 1, hoặc mở Terminal kiểu *Command Prompt*.

**Cách 3:** trong VS Code bấm Run and Debug (Ctrl+Shift+D), chọn "API - api.py" hoặc "Web - app.py" rồi bấm ▶
(cần đã cài Flask vào Python đang chọn, hoặc chọn interpreter là `venv`).

## API (Postman)

Tất cả đều là `POST`, body JSON, header `Content-Type: application/json`. Biến `base_url` = `http://127.0.0.1:5000/api`.

| Endpoint | Body | Kết quả |
|---|---|---|
| `/caesar/encrypt` | `{"plain_text": "HELLO", "key": 3}` | `{"encrypted_message": "KHOOR"}` |
| `/caesar/decrypt` | `{"cipher_text": "KHOOR", "key": 3}` | `{"decrypted_message": "HELLO"}` |
| `/vigenere/encrypt` | `{"plain_text": "HELLO", "key": "KEY"}` | `{"encrypted_text": "RIJVS"}` |
| `/vigenere/decrypt` | `{"cipher_text": "RIJVS", "key": "KEY"}` | `{"decrypted_text": "HELLO"}` |
| `/railfence/encrypt` | `{"plain_text": "HELLO WORLD", "key": 3}` | `{"encrypted_text": "HOREL OLLWD"}` |
| `/railfence/decrypt` | `{"cipher_text": "HOREL OLLWD", "key": 3}` | `{"decrypted_text": "HELLO WORLD"}` |
| `/playfair/creatematrix` | `{"key": "MONARCHY"}` | `{"playfair_matrix": [[...5x5...]]}` |
| `/playfair/encrypt` | `{"plain_text": "HELLOWORLD", "key": "KEYWORD"}` | `{"encrypted_text": "GYIZKOKCGC"}` |
| `/playfair/decrypt` | `{"cipher_text": "GYIZKOKCGC", "key": "KEYWORD"}` | `{"decrypted_text": "HELXOWORLD"}` |
| `/transposition/encrypt` | `{"plain_text": "HELLO WORLD", "key": 3}` | `{"encrypted_text": "HLWLEOODL R"}` |
| `/transposition/decrypt` | `{"cipher_text": "HLWLEOODL R", "key": 3}` | `{"decrypted_text": "HELLO WORLD"}` |

Dữ liệu sai (thiếu trường, key không hợp lệ...) trả về HTTP 400 kèm `{"error": "..."}`.

**Import vào Postman:** File → Import → kéo thả tất cả file trong thư mục `postman/` (5 collection: CAESAR, VIGENERE, RAIL FENCE, PLAY FAIR, TRANSPOSITION).
Biến `base_url`: nếu file `bmtt-python.postman_globals.json` không nhận thì tạo tay ở Environments → Globals:
Variable `base_url`, Initial/Current value `http://127.0.0.1:5000/api`.
Nhớ chạy API (cổng 5000) trước khi bấm Send.

## Giao diện web

Chạy `app.py` rồi mở http://127.0.0.1:5050. Menu trên cùng chuyển giữa 5 loại mật mã, mỗi trang có form Encrypt và Decrypt
(trang Playfair hiện thêm ma trận 5x5 của khoá).

## Ghi chú

- Caesar và Vigenère giữ nguyên chữ hoa / chữ thường và các ký tự không phải chữ cái.
- Rail Fence và Transposition xử lý mọi ký tự, kể cả khoảng trắng (đúng như ví dụ `HELLO WORLD` -> `HOREL OLLWD` trong đề).
- Ví dụ Vigenère trong đề ghi `HELLO` + khoá `KEY` -> `VIQPU`, nhưng tính đúng theo thuật toán là `RIJVS`
  (H+K=R, E+E=I, L+Y=J, L+K=V, O+E=S). Code tính đúng theo thuật toán.
- Playfair làm theo quy tắc của đề: cặp trùng nhau thì thay ký tự thứ hai bằng X (`LL` -> `LX`), nên bản giải mã của `HELLOWORLD`
  là `HELXOWORLD`. Kết quả mã hoá `GYIZKOKCGC` khớp với ví dụ trong đề.

## Đẩy lên Git (theo đề, nhánh lab02)

Trong thư mục repo `bmttnc-Hutech-<MSSV>`:
```
git checkout main
git pull
git checkout -b lab02
```
Copy thư mục `lab-02` vào repo (cùng cấp với `lab-01`), rồi:
```
git add .
git commit -m "Lab 02: Ma hoa voi Python"
git push -u origin lab02
```
Sau đó tạo Pull Request từ `lab02` về `main` trên GitHub và Merge.
