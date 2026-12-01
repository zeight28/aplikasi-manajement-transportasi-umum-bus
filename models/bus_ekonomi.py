
from .kendaraan import Kendaraan


class BusEkonomi(Kendaraan):

    __mapper_args__ = {
        "polymorphic_identity": "ekonomi"
    }

    def hitung_tarif(self, jarak):
        return super().hitung_tarif(jarak)
