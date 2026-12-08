class VigenereCipher:
    """Mật mã Vigenère: dùng chuỗi khoá lặp lại để dịch chuyển từng chữ cái.

    - Chỉ các chữ cái trong key (A-Z) được dùng; ký tự khác trong key bị bỏ qua.
    - Giữ nguyên chữ hoa / chữ thường; ký tự không phải chữ cái được giữ nguyên
      và không làm "tiêu hao" ký tự của key.
    """

    @staticmethod
    def _key_shifts(key):
        shifts = [ord(c) - ord("A") for c in str(key).upper() if "A" <= c <= "Z"]
        if not shifts:
            raise ValueError("key phải chứa ít nhất một chữ cái (A-Z)")
        return shifts

    def _process(self, text, key, direction):
        shifts = self._key_shifts(key)
        result = []
        key_index = 0
        for ch in text:
            if ch.isascii() and ch.isalpha():
                base = ord("A") if ch.isupper() else ord("a")
                shift = shifts[key_index % len(shifts)] * direction
                result.append(chr((ord(ch) - base + shift) % 26 + base))
                key_index += 1
            else:
                result.append(ch)
        return "".join(result)

    def encrypt_text(self, plain_text, key):
        return self._process(plain_text, key, 1)

    def decrypt_text(self, cipher_text, key):
        return self._process(cipher_text, key, -1)
