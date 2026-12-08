class PlayfairCipher:
    """Mật mã Playfair với ma trận 5x5 (J được gộp vào I).

    Quy tắc xử lý văn bản (theo đề bài):
    - Chuyển thành chữ hoa, đổi J -> I, bỏ mọi ký tự không phải chữ cái.
    - Chia thành từng cặp ký tự.
    - Cặp có hai ký tự giống nhau: ký tự thứ hai được thay bằng "X" (ví dụ LL -> LX).
    - Ký tự lẻ ở cuối được ghép với "X".
    (Nếu ký tự cần ghép chính là "X" thì dùng "Q" để hai ký tự trong cặp không trùng nhau.)
    """

    ALPHABET = "ABCDEFGHIKLMNOPQRSTUVWXYZ"  # 25 chữ cái, không có J

    @staticmethod
    def _normalize(text):
        return "".join(
            "I" if ch == "J" else ch
            for ch in str(text).upper()
            if "A" <= ch <= "Z"
        )

    def create_playfair_matrix(self, key):
        """Tạo ma trận 5x5 từ khoá: các chữ cái của khoá (không trùng) rồi đến phần còn lại của bảng chữ cái."""
        letters = []
        for ch in self._normalize(key) + self.ALPHABET:
            if ch not in letters:
                letters.append(ch)
        return [letters[i:i + 5] for i in range(0, 25, 5)]

    @staticmethod
    def _positions(matrix):
        return {
            letter: (row, col)
            for row, line in enumerate(matrix)
            for col, letter in enumerate(line)
        }

    @staticmethod
    def _convert_pair(matrix, positions, a, b, shift):
        row_a, col_a = positions[a]
        row_b, col_b = positions[b]
        if row_a == row_b:  # cùng hàng: lấy ký tự bên phải (mã hoá) / bên trái (giải mã)
            return matrix[row_a][(col_a + shift) % 5] + matrix[row_b][(col_b + shift) % 5]
        if col_a == col_b:  # cùng cột: lấy ký tự bên dưới (mã hoá) / bên trên (giải mã)
            return matrix[(row_a + shift) % 5][col_a] + matrix[(row_b + shift) % 5][col_b]
        # hình chữ nhật: lấy ký tự ở góc còn lại cùng hàng
        return matrix[row_a][col_b] + matrix[row_b][col_a]

    def encrypt_text(self, plain_text, key):
        matrix = self.create_playfair_matrix(key)
        positions = self._positions(matrix)
        text = self._normalize(plain_text)

        result = []
        for i in range(0, len(text), 2):
            first = text[i]
            pad = "Q" if first == "X" else "X"
            second = text[i + 1] if i + 1 < len(text) else pad
            if first == second:
                second = pad
            result.append(self._convert_pair(matrix, positions, first, second, 1))
        return "".join(result)

    def decrypt_text(self, cipher_text, key):
        matrix = self.create_playfair_matrix(key)
        positions = self._positions(matrix)
        text = self._normalize(cipher_text)
        if len(text) % 2 != 0:
            raise ValueError("Bản mã Playfair phải có số ký tự chẵn")

        result = []
        for i in range(0, len(text), 2):
            result.append(self._convert_pair(matrix, positions, text[i], text[i + 1], -1))
        return "".join(result)
