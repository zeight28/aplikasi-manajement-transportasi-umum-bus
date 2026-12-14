
import unittest
from models.pelanggan import Pelanggan


class TestPelanggan(unittest.TestCase):

    def setUp(self):
        self.pelanggan = Pelanggan(
            id_pelanggan="P001",
            nama="Nibras",
            email="nibras@example.com",
            no_hp="081234567890",
            password="password123"
        )

    def test_atribut_pelanggan(self):
        self.assertEqual(self.pelanggan.id_pelanggan, "P001")
        self.assertEqual(self.pelanggan.nama, "Nibras")
        self.assertEqual(
            self.pelanggan.email,
            "nibras@example.com"
        )
        self.assertEqual(
            self.pelanggan.no_hp,
            "081234567890"
        )
        self.assertEqual(
            self.pelanggan.password,
            "password123"
        )

    def test_get_info(self):
        hasil = self.pelanggan.get_info()

        self.assertIn("P001", hasil)
        self.assertIn("Nibras", hasil)
        self.assertIn("nibras@example.com", hasil)
        self.assertIn("081234567890", hasil)

    def test_password_tidak_ditampilkan(self):
        hasil = self.pelanggan.get_info()

        self.assertNotIn("password123", hasil)


if __name__ == "__main__":
    unittest.main()
