class RailFenceCipher:
    """Mật mã Rail Fence (zig-zag) với `num_rails` hàng.

    Mọi ký tự (kể cả khoảng trắng) đều được xếp vào đường zig-zag.
    Ví dụ: "HELLO WORLD", 3 hàng -> "HOREL OLLWD".
    """

    @staticmethod
    def _check_rails(num_rails):
        if not isinstance(num_rails, int) or isinstance(num_rails, bool) or num_rails < 1:
            raise ValueError("Số hàng (key) phải là số nguyên dương")

    @staticmethod
    def _rail_pattern(length, num_rails):
        """Trả về danh sách chỉ số hàng của từng vị trí trong chuỗi."""
        pattern = []
        rail = 0
        direction = 1
        for _ in range(length):
            pattern.append(rail)
            if num_rails > 1:
                if rail == 0:
                    direction = 1
                elif rail == num_rails - 1:
                    direction = -1
                rail += direction
        return pattern

    def encrypt_text(self, plain_text, num_rails):
        self._check_rails(num_rails)
        pattern = self._rail_pattern(len(plain_text), num_rails)
        rails = [[] for _ in range(num_rails)]
        for ch, rail in zip(plain_text, pattern):
            rails[rail].append(ch)
        return "".join("".join(rail) for rail in rails)

    def decrypt_text(self, cipher_text, num_rails):
        self._check_rails(num_rails)
        pattern = self._rail_pattern(len(cipher_text), num_rails)

        # Chia bản mã thành các hàng theo số ký tự của mỗi hàng
        rails = []
        position = 0
        for rail in range(num_rails):
            count = pattern.count(rail)
            rails.append(list(cipher_text[position:position + count]))
            position += count

        # Đọc lại theo đường zig-zag
        next_index = [0] * num_rails
        result = []
        for rail in pattern:
            result.append(rails[rail][next_index[rail]])
            next_index[rail] += 1
        return "".join(result)
