
import unittest
from models.bus_eksekutif import BusEksekutif


class TestBusEksekutif(unittest.TestCase):

    def setUp(self):
        self.bus = BusEksekutif(
            "BX001",
            "G 5678 CD",
            30,
            3000
        )

    def test_inheritance_kendaraan(self):
        self.assertEqual(self.bus.id_kendaraan, "BX001")
        self.assertEqual(self.bus.plat_nomor, "G 5678 CD")
        self.assertEqual(self.bus.kapasitas, 30)
        self.assertEqual(self.bus.tarif_per_km, 3000)

    def test_fasilitas(self):
        self.assertEqual(
            self.bus.fasilitas,
            [
                "TV pribadi per kursi",
                "Kursi lebih nyaman dan lega",
                "AC",
                "WiFi",
                "USB Charging",
                "Reclining Seat",
                "Bagasi"
            ]
        )

    def test_hitung_tarif(self):
        hasil = self.bus.hitung_tarif(100)
        self.assertEqual(hasil, 300000)


if __name__ == "__main__":
    unittest.main()
