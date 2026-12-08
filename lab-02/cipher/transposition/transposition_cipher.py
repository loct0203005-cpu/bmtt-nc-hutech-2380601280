class TranspositionCipher:
    """Mật mã Transposition (hoán vị cột) với khoá là số cột `key`.

    Mã hoá: viết bản rõ thành từng hàng, mỗi hàng `key` ký tự, rồi đọc theo từng cột
    (từ cột 1 đến cột `key`).
    Ví dụ: "HELLO WORLD", key = 3 -> hàng: HEL / LO  / WOR / LD -> "HLWLEOODL R" (đọc theo cột).
    """

    @staticmethod
    def _check_key(key):
        if not isinstance(key, int) or isinstance(key, bool) or key < 1:
            raise ValueError("key phải là số nguyên dương (số cột)")

    def encrypt_text(self, plain_text, key):
        self._check_key(key)
        return "".join(plain_text[col::key] for col in range(key))

    def decrypt_text(self, cipher_text, key):
        self._check_key(key)
        length = len(cipher_text)
        base, extra = divmod(length, key)

        # Cột thứ c có base + 1 ký tự nếu c < extra, ngược lại có base ký tự
        columns = []
        position = 0
        for col in range(key):
            size = base + (1 if col < extra else 0)
            columns.append(cipher_text[position:position + size])
            position += size

        # Đọc lại theo từng hàng
        rows = base + (1 if extra else 0)
        result = []
        for row in range(rows):
            for col in range(key):
                if row < len(columns[col]):
                    result.append(columns[col][row])
        return "".join(result)
