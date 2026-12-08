"""Kiểm tra nhanh toàn bộ bài Lab 02 (thuật toán, API và giao diện web).

Chạy:  python test_ciphers.py
"""
import random
import string
import unittest

from api import app as api_app
from app import app as web_app
from cipher import (
    CaesarCipher,
    PlayfairCipher,
    RailFenceCipher,
    TranspositionCipher,
    VigenereCipher,
)


class TestCaesar(unittest.TestCase):
    c = CaesarCipher()

    def test_textbook_example(self):
        self.assertEqual(self.c.encrypt_text("HELLO", 3), "KHOOR")
        self.assertEqual(self.c.decrypt_text("KHOOR", 3), "HELLO")

    def test_keeps_case_and_symbols(self):
        self.assertEqual(self.c.encrypt_text("Hello, World! 123", 3), "Khoor, Zruog! 123")

    def test_wraps_around_and_big_or_negative_keys(self):
        self.assertEqual(self.c.encrypt_text("XYZ", 3), "ABC")
        self.assertEqual(self.c.encrypt_text("ABC", 29), self.c.encrypt_text("ABC", 3))
        self.assertEqual(self.c.encrypt_text("ABC", -3), "XYZ")

    def test_round_trip(self):
        for key in range(-30, 60):
            text = "The Quick Brown Fox, 2026!"
            self.assertEqual(self.c.decrypt_text(self.c.encrypt_text(text, key), key), text)


class TestVigenere(unittest.TestCase):
    v = VigenereCipher()

    def test_known_vector(self):
        self.assertEqual(self.v.encrypt_text("ATTACKATDAWN", "LEMON"), "LXFOPVEFRNHR")
        self.assertEqual(self.v.decrypt_text("LXFOPVEFRNHR", "LEMON"), "ATTACKATDAWN")

    def test_hello_key(self):
        # H+K=R, E+E=I, L+Y=J, L+K=V, O+E=S
        self.assertEqual(self.v.encrypt_text("HELLO", "KEY"), "RIJVS")

    def test_keeps_case_and_symbols(self):
        self.assertEqual(self.v.encrypt_text("Attack at Dawn", "lemon"), "Lxfopv ef Rnhr")
        self.assertEqual(self.v.decrypt_text("Lxfopv ef Rnhr", "lemon"), "Attack at Dawn")

    def test_invalid_key(self):
        with self.assertRaises(ValueError):
            self.v.encrypt_text("HELLO", "123")


class TestRailFence(unittest.TestCase):
    r = RailFenceCipher()

    def test_textbook_example(self):
        self.assertEqual(self.r.encrypt_text("HELLO WORLD", 3), "HOREL OLLWD")
        self.assertEqual(self.r.decrypt_text("HOREL OLLWD", 3), "HELLO WORLD")

    def test_one_rail_is_identity(self):
        self.assertEqual(self.r.encrypt_text("HELLO", 1), "HELLO")
        self.assertEqual(self.r.decrypt_text("HELLO", 1), "HELLO")

    def test_two_rails(self):
        self.assertEqual(self.r.encrypt_text("HELLOWORLD", 2), "HLOOLELWRD")

    def test_round_trip_random(self):
        rng = random.Random(1)
        for _ in range(300):
            text = "".join(rng.choice(string.printable) for _ in range(rng.randint(0, 40)))
            rails = rng.randint(1, 9)
            self.assertEqual(self.r.decrypt_text(self.r.encrypt_text(text, rails), rails), text)

    def test_invalid_rails(self):
        with self.assertRaises(ValueError):
            self.r.encrypt_text("HELLO", 0)


class TestPlayfair(unittest.TestCase):
    p = PlayfairCipher()

    def test_matrix_monarchy(self):
        self.assertEqual(self.p.create_playfair_matrix("MONARCHY"), [
            list("MONAR"), list("CHYBD"), list("EFGIK"), list("LPQST"), list("UVWXZ"),
        ])

    def test_matrix_merges_j_into_i(self):
        matrix = self.p.create_playfair_matrix("JAZZ")
        letters = [x for row in matrix for x in row]
        self.assertEqual(len(letters), 25)
        self.assertEqual(len(set(letters)), 25)
        self.assertNotIn("J", letters)

    def test_textbook_example(self):
        # HELLOWORLD -> HE LX OW OR LD -> GY IZ KO KC GC
        self.assertEqual(self.p.encrypt_text("HELLOWORLD", "KEYWORD"), "GYIZKOKCGC")
        self.assertEqual(self.p.decrypt_text("GYIZKOKCGC", "KEYWORD"), "HELXOWORLD")

    def test_wikipedia_vector_prefix(self):
        # Ví dụ chuẩn (Wikipedia) - phần đầu không có cặp trùng nhau
        self.assertEqual(
            self.p.encrypt_text("HIDETHEGOLDINTHETR", "PLAYFAIR EXAMPLE"),
            "BMODZBXDNABEKUDMUI",
        )

    def test_odd_length_is_padded(self):
        encrypted = self.p.encrypt_text("HELLOWORLDS", "KEYWORD")
        self.assertEqual(len(encrypted) % 2, 0)
        self.assertTrue(self.p.decrypt_text(encrypted, "KEYWORD").startswith("HELXOWORLDS"))

    def test_round_trip_without_repeated_pairs(self):
        text = "BAOMATTHONGTINHUTECH"
        decrypted = self.p.decrypt_text(self.p.encrypt_text(text, "MONARCHY"), "MONARCHY")
        self.assertEqual(decrypted, text.replace("J", "I"))

    def test_odd_ciphertext_rejected(self):
        with self.assertRaises(ValueError):
            self.p.decrypt_text("ABC", "KEY")


class TestTransposition(unittest.TestCase):
    t = TranspositionCipher()

    def test_known_vector(self):
        text = "Common sense is not so common."
        self.assertEqual(self.t.encrypt_text(text, 8), "Cenoonommstmme oo snnio. s s c")
        self.assertEqual(self.t.decrypt_text("Cenoonommstmme oo snnio. s s c", 8), text)

    def test_hello_world(self):
        self.assertEqual(self.t.encrypt_text("HELLO WORLD", 3), "HLWLEOODL R")
        self.assertEqual(self.t.decrypt_text("HLWLEOODL R", 3), "HELLO WORLD")

    def test_round_trip_random(self):
        rng = random.Random(2)
        for _ in range(500):
            text = "".join(rng.choice(string.printable) for _ in range(rng.randint(0, 50)))
            key = rng.randint(1, 15)
            self.assertEqual(self.t.decrypt_text(self.t.encrypt_text(text, key), key), text)

    def test_invalid_key(self):
        with self.assertRaises(ValueError):
            self.t.encrypt_text("HELLO", 0)


class TestApi(unittest.TestCase):
    def setUp(self):
        self.client = api_app.test_client()

    def post(self, url, payload):
        response = self.client.post(url, json=payload)
        return response.status_code, response.get_json()

    def test_caesar(self):
        self.assertEqual(self.post("/api/caesar/encrypt", {"plain_text": "HELLO", "key": 3}),
                         (200, {"encrypted_message": "KHOOR"}))
        self.assertEqual(self.post("/api/caesar/decrypt", {"cipher_text": "KHOOR", "key": "3"}),
                         (200, {"decrypted_message": "HELLO"}))

    def test_vigenere(self):
        self.assertEqual(self.post("/api/vigenere/encrypt", {"plain_text": "HELLO", "key": "KEY"}),
                         (200, {"encrypted_text": "RIJVS"}))
        self.assertEqual(self.post("/api/vigenere/decrypt", {"cipher_text": "RIJVS", "key": "KEY"}),
                         (200, {"decrypted_text": "HELLO"}))

    def test_railfence(self):
        self.assertEqual(self.post("/api/railfence/encrypt", {"plain_text": "HELLO WORLD", "key": 3}),
                         (200, {"encrypted_text": "HOREL OLLWD"}))
        self.assertEqual(self.post("/api/railfence/decrypt", {"cipher_text": "HOREL OLLWD", "key": 3}),
                         (200, {"decrypted_text": "HELLO WORLD"}))

    def test_playfair(self):
        status, body = self.post("/api/playfair/creatematrix", {"key": "MONARCHY"})
        self.assertEqual(status, 200)
        self.assertEqual(body["playfair_matrix"][0], list("MONAR"))
        self.assertEqual(self.post("/api/playfair/encrypt", {"plain_text": "HELLOWORLD", "key": "KEYWORD"}),
                         (200, {"encrypted_text": "GYIZKOKCGC"}))
        self.assertEqual(self.post("/api/playfair/decrypt", {"cipher_text": "GYIZKOKCGC", "key": "KEYWORD"}),
                         (200, {"decrypted_text": "HELXOWORLD"}))

    def test_transposition(self):
        self.assertEqual(self.post("/api/transposition/encrypt", {"plain_text": "HELLO WORLD", "key": 3}),
                         (200, {"encrypted_text": "HLWLEOODL R"}))
        self.assertEqual(self.post("/api/transposition/decrypt", {"cipher_text": "HLWLEOODL R", "key": 3}),
                         (200, {"decrypted_text": "HELLO WORLD"}))

    def test_errors_return_400(self):
        status, body = self.post("/api/caesar/encrypt", {"plain_text": "HELLO"})
        self.assertEqual(status, 400)
        self.assertIn("key", body["error"])
        status, body = self.post("/api/caesar/encrypt", {"plain_text": "HELLO", "key": "abc"})
        self.assertEqual(status, 400)
        status, _ = self.post("/api/railfence/encrypt", {"plain_text": "HELLO", "key": 0})
        self.assertEqual(status, 400)
        status, _ = self.post("/api/vigenere/encrypt", {"plain_text": "HELLO", "key": "123"})
        self.assertEqual(status, 400)
        response = self.client.post("/api/caesar/encrypt", data="not json")
        self.assertEqual(response.status_code, 400)

    def test_unicode_is_returned_unescaped(self):
        response = self.client.post("/api/railfence/encrypt", json={"plain_text": "Xin chào", "key": 2})
        self.assertIn("à".encode("utf-8"), response.data)  # chữ "à" trả về nguyên dạng
        self.assertNotIn(b"\\u", response.data)           # không bị escape thành à


class TestWeb(unittest.TestCase):
    def setUp(self):
        self.client = web_app.test_client()

    def test_pages_load(self):
        for url in ["/", "/caesar", "/vigenere", "/railfence", "/playfair", "/transposition"]:
            response = self.client.get(url)
            self.assertEqual(response.status_code, 200, url)
        self.assertEqual(self.client.get("/abc").status_code, 404)
        self.assertEqual(self.client.get("/favicon.ico").status_code, 204)
        self.assertEqual(self.client.post("/caesar/hack", data={}).status_code, 404)

    def test_menu_is_on_every_page(self):
        html = self.client.get("/caesar").get_data(as_text=True)
        for title in ["Caesar Cipher", "Vigenère Cipher", "Rail Fence Cipher",
                      "Playfair Cipher", "Transposition Cipher"]:
            self.assertIn(title, html)

    def test_encrypt_and_decrypt(self):
        cases = [
            ("caesar", "encrypt", "HELLO", "3", "KHOOR"),
            ("caesar", "decrypt", "KHOOR", "3", "HELLO"),
            ("vigenere", "encrypt", "HELLO", "KEY", "RIJVS"),
            ("railfence", "encrypt", "HELLO WORLD", "3", "HOREL OLLWD"),
            ("railfence", "decrypt", "HOREL OLLWD", "3", "HELLO WORLD"),
            ("playfair", "encrypt", "HELLOWORLD", "KEYWORD", "GYIZKOKCGC"),
            ("transposition", "encrypt", "HELLO WORLD", "3", "HLWLEOODL R"),
        ]
        for name, mode, text, key, expected in cases:
            response = self.client.post(f"/{name}/{mode}", data={"text": text, "key": key})
            self.assertEqual(response.status_code, 200)
            self.assertIn(expected, response.get_data(as_text=True), (name, mode))

    def test_playfair_page_shows_matrix(self):
        html = self.client.post("/playfair/encrypt", data={"text": "HELLO", "key": "MONARCHY"}).get_data(as_text=True)
        self.assertIn('class="matrix"', html)

    def test_invalid_key_shows_error_not_500(self):
        response = self.client.post("/caesar/encrypt", data={"text": "HELLO", "key": "abc"})
        self.assertEqual(response.status_code, 200)
        self.assertIn("Lỗi", response.get_data(as_text=True))

    def test_user_input_is_escaped(self):
        response = self.client.post("/caesar/encrypt", data={"text": "<script>alert(1)</script>", "key": "3"})
        html = response.get_data(as_text=True)
        self.assertNotIn("<script>alert(1)</script>", html)
        self.assertIn("&lt;script&gt;", html)


if __name__ == "__main__":
    unittest.main(verbosity=2)
