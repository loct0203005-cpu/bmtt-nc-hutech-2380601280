from flask import Flask, abort, render_template, request

from cipher import (
    CaesarCipher,
    PlayfairCipher,
    RailFenceCipher,
    TranspositionCipher,
    VigenereCipher,
    to_int,
)

app = Flask(__name__)

# Thông tin từng loại mật mã dùng chung cho menu, các trang và xử lý form
CIPHERS = {
    "caesar": {
        "title": "Caesar Cipher",
        "short": "Dịch chuyển mỗi chữ cái đi key vị trí trong bảng chữ cái.",
        "cipher": CaesarCipher(),
        "key_label": "Key (số nguyên)",
        "key_type": "number",
        "key_default": "3",
        "parse_key": to_int,
    },
    "vigenere": {
        "title": "Vigenère Cipher",
        "short": "Dùng một chuỗi khoá lặp lại để dịch chuyển từng chữ cái.",
        "cipher": VigenereCipher(),
        "key_label": "Key (chuỗi chữ cái)",
        "key_type": "text",
        "key_default": "KEY",
        "parse_key": str.strip,
    },
    "railfence": {
        "title": "Rail Fence Cipher",
        "short": "Viết bản rõ theo đường zig-zag trên nhiều hàng rồi đọc từng hàng.",
        "cipher": RailFenceCipher(),
        "key_label": "Key (số hàng)",
        "key_type": "number",
        "key_default": "3",
        "parse_key": to_int,
    },
    "playfair": {
        "title": "Playfair Cipher",
        "short": "Mã hoá từng cặp chữ cái bằng ma trận 5x5 sinh từ khoá.",
        "cipher": PlayfairCipher(),
        "key_label": "Key (chuỗi chữ cái)",
        "key_type": "text",
        "key_default": "MONARCHY",
        "parse_key": str.strip,
    },
    "transposition": {
        "title": "Transposition Cipher",
        "short": "Xếp bản rõ thành các hàng rồi đọc theo từng cột (hoán vị vị trí ký tự).",
        "cipher": TranspositionCipher(),
        "key_label": "Key (số cột)",
        "key_type": "number",
        "key_default": "3",
        "parse_key": to_int,
    },
}


@app.context_processor
def inject_menu():
    return {"menu": CIPHERS}


@app.route("/")
def index():
    return render_template("index.html", name=None)


@app.route("/favicon.ico")
def favicon():
    return "", 204  # không có icon, tránh log lỗi 404 mỗi lần mở trang


@app.route("/<name>")
def cipher_page(name):
    meta = CIPHERS.get(name)
    if meta is None:
        abort(404)
    return render_template(
        f"{name}.html", name=name, meta=meta,
        mode=None, form={}, result=None, error=None, matrix=None,
    )


@app.route("/<name>/<mode>", methods=["POST"])
def cipher_action(name, mode):
    meta = CIPHERS.get(name)
    if meta is None or mode not in ("encrypt", "decrypt"):
        abort(404)

    text = request.form.get("text", "")
    key_raw = request.form.get("key", "")
    result = error = matrix = None
    try:
        key = meta["parse_key"](key_raw)
        cipher = meta["cipher"]
        action = cipher.encrypt_text if mode == "encrypt" else cipher.decrypt_text
        result = action(text, key)
        if name == "playfair":
            matrix = cipher.create_playfair_matrix(key)
    except ValueError as exc:
        error = str(exc)

    return render_template(
        f"{name}.html", name=name, meta=meta,
        mode=mode, form={"text": text, "key": key_raw},
        result=result, error=error, matrix=matrix,
    )


if __name__ == "__main__":
    app.run(host="127.0.0.1", port=5050, debug=True)
