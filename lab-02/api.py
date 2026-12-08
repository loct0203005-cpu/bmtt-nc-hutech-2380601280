from flask import Flask, jsonify, request

from cipher import (
    CaesarCipher,
    PlayfairCipher,
    RailFenceCipher,
    TranspositionCipher,
    VigenereCipher,
    to_int,
)

app = Flask(__name__)
app.json.ensure_ascii = False  # trả về tiếng Việt / Unicode nguyên dạng, không bị \uXXXX

caesar_cipher = CaesarCipher()
vigenere_cipher = VigenereCipher()
railfence_cipher = RailFenceCipher()
playfair_cipher = PlayfairCipher()
transposition_cipher = TranspositionCipher()


class ApiError(ValueError):
    """Lỗi do dữ liệu gửi lên không hợp lệ (trả về HTTP 400)."""


def get_fields(*names):
    """Lấy các trường bắt buộc từ body JSON của request."""
    data = request.get_json(silent=True)
    if not isinstance(data, dict):
        raise ApiError("Body phải là JSON object (kèm header Content-Type: application/json)")
    missing = [name for name in names if name not in data]
    if missing:
        raise ApiError("Thiếu trường: " + ", ".join(missing))
    return [data[name] for name in names]


@app.errorhandler(ValueError)
def handle_value_error(err):
    return jsonify({"error": str(err)}), 400


@app.route("/")
@app.route("/api")
def index():
    return jsonify({
        "message": "API mã hoá cổ điển đang chạy. Dùng Postman gửi POST (JSON) tới các endpoint bên dưới.",
        "endpoints": [
            "POST /api/caesar/encrypt        {plain_text, key}",
            "POST /api/caesar/decrypt        {cipher_text, key}",
            "POST /api/vigenere/encrypt      {plain_text, key}",
            "POST /api/vigenere/decrypt      {cipher_text, key}",
            "POST /api/railfence/encrypt     {plain_text, key}",
            "POST /api/railfence/decrypt     {cipher_text, key}",
            "POST /api/playfair/creatematrix {key}",
            "POST /api/playfair/encrypt      {plain_text, key}",
            "POST /api/playfair/decrypt      {cipher_text, key}",
            "POST /api/transposition/encrypt {plain_text, key}",
            "POST /api/transposition/decrypt {cipher_text, key}",
        ],
    })


# ---------------------------------------------------------------- Caesar
@app.route("/api/caesar/encrypt", methods=["POST"])
def caesar_encrypt():
    plain_text, key = get_fields("plain_text", "key")
    encrypted_text = caesar_cipher.encrypt_text(str(plain_text), to_int(key))
    return jsonify({"encrypted_message": encrypted_text})


@app.route("/api/caesar/decrypt", methods=["POST"])
def caesar_decrypt():
    cipher_text, key = get_fields("cipher_text", "key")
    decrypted_text = caesar_cipher.decrypt_text(str(cipher_text), to_int(key))
    return jsonify({"decrypted_message": decrypted_text})


# -------------------------------------------------------------- Vigenère
@app.route("/api/vigenere/encrypt", methods=["POST"])
def vigenere_encrypt():
    plain_text, key = get_fields("plain_text", "key")
    encrypted_text = vigenere_cipher.encrypt_text(str(plain_text), str(key))
    return jsonify({"encrypted_text": encrypted_text})


@app.route("/api/vigenere/decrypt", methods=["POST"])
def vigenere_decrypt():
    cipher_text, key = get_fields("cipher_text", "key")
    decrypted_text = vigenere_cipher.decrypt_text(str(cipher_text), str(key))
    return jsonify({"decrypted_text": decrypted_text})


# ------------------------------------------------------------- Rail Fence
@app.route("/api/railfence/encrypt", methods=["POST"])
def railfence_encrypt():
    plain_text, key = get_fields("plain_text", "key")
    encrypted_text = railfence_cipher.encrypt_text(str(plain_text), to_int(key))
    return jsonify({"encrypted_text": encrypted_text})


@app.route("/api/railfence/decrypt", methods=["POST"])
def railfence_decrypt():
    cipher_text, key = get_fields("cipher_text", "key")
    decrypted_text = railfence_cipher.decrypt_text(str(cipher_text), to_int(key))
    return jsonify({"decrypted_text": decrypted_text})


# --------------------------------------------------------------- Playfair
@app.route("/api/playfair/creatematrix", methods=["POST"])
def playfair_creatematrix():
    (key,) = get_fields("key")
    return jsonify({"playfair_matrix": playfair_cipher.create_playfair_matrix(str(key))})


@app.route("/api/playfair/encrypt", methods=["POST"])
def playfair_encrypt():
    plain_text, key = get_fields("plain_text", "key")
    encrypted_text = playfair_cipher.encrypt_text(str(plain_text), str(key))
    return jsonify({"encrypted_text": encrypted_text})


@app.route("/api/playfair/decrypt", methods=["POST"])
def playfair_decrypt():
    cipher_text, key = get_fields("cipher_text", "key")
    decrypted_text = playfair_cipher.decrypt_text(str(cipher_text), str(key))
    return jsonify({"decrypted_text": decrypted_text})


# ---------------------------------------------------------- Transposition
@app.route("/api/transposition/encrypt", methods=["POST"])
def transposition_encrypt():
    plain_text, key = get_fields("plain_text", "key")
    encrypted_text = transposition_cipher.encrypt_text(str(plain_text), to_int(key))
    return jsonify({"encrypted_text": encrypted_text})


@app.route("/api/transposition/decrypt", methods=["POST"])
def transposition_decrypt():
    cipher_text, key = get_fields("cipher_text", "key")
    decrypted_text = transposition_cipher.decrypt_text(str(cipher_text), to_int(key))
    return jsonify({"decrypted_text": decrypted_text})


if __name__ == "__main__":
    app.run(host="127.0.0.1", port=5000, debug=True)
