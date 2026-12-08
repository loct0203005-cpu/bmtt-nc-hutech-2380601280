from .alphabet import ALPHABET


class CaesarCipher:
    """Mật mã Caesar: dịch chuyển mỗi chữ cái đi `key` vị trí trong bảng chữ cái.

    - Giữ nguyên chữ hoa / chữ thường.
    - Ký tự không phải chữ cái (khoảng trắng, số, dấu câu...) được giữ nguyên.
    """

    def __init__(self):
        self.alphabet = ALPHABET

    def _shift_text(self, text, shift):
        if not isinstance(shift, int) or isinstance(shift, bool):
            raise ValueError("key phải là một số nguyên")
        size = len(self.alphabet)
        result = []
        for ch in text:
            if ch.isascii() and ch.isalpha():
                index = self.alphabet.index(ch.upper())
                new_letter = self.alphabet[(index + shift) % size]
                result.append(new_letter if ch.isupper() else new_letter.lower())
            else:
                result.append(ch)
        return "".join(result)

    def encrypt_text(self, text, key):
        """E(x) = (x + key) mod 26"""
        return self._shift_text(text, key)

    def decrypt_text(self, text, key):
        """D(x) = (x - key) mod 26"""
        return self._shift_text(text, -key)
