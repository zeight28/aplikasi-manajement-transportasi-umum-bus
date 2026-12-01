from .kendaraan import Kendaraan


class BusEksekutif(Kendaraan):
    __mapper_args__ = {
        "polymorphic_identity": "eksekutif"
    }

    fasilitas = [
        "TV pribadi per kursi",
        "Kursi lebih nyaman dan lega",
        "AC",
        "WiFi",
        "USB Charging",
        "Reclining Seat",
        "Bagasi"
    ]