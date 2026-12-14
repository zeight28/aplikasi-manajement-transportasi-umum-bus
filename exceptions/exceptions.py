class KursiPenuhError(Exception):
    """Error ketika kapasitas kursi bus sudah penuh."""
    pass


class PelangganTidakTerdaftarError(Exception):
    """Error ketika pelanggan tidak terdaftar."""
    pass