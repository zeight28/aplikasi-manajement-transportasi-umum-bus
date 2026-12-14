
from sqlalchemy import Column, String, Integer, Float, ForeignKey, JSON
from sqlalchemy.orm import relationship

from database.db import Base


class PemesananTiket(Base):
    __tablename__ = "pemesanan"

    id_pemesanan = Column(String(20), primary_key=True)
    tanggal_pesan = Column(String(30), nullable=False)
    jumlah_kursi = Column(Integer, nullable=False)
    daftar_kursi = Column(JSON, nullable=False, default=list)
    total_harga = Column(Float, nullable=False)
    status = Column(String(30), nullable=False)
    metode_pembayaran = Column(String(30), nullable=True)
    referensi_pembayaran = Column(String(40), nullable=True)
    waktu_pembayaran = Column(String(30), nullable=True)
    waktu_verifikasi = Column(String(30), nullable=True)

    pelanggan_id = Column(
        String(10),
        ForeignKey("pelanggan.id_pelanggan"),
        nullable=False
    )

    jadwal_id = Column(
        String(20),
        ForeignKey("jadwal.id_jadwal"),
        nullable=False
    )

    pelanggan = relationship(
        "Pelanggan",
        back_populates="pemesanan"
    )

    jadwal = relationship("Jadwal")

    def __init__(
        self,
        id_pemesanan,
        tanggal_pesan,
        jumlah_kursi,
        daftar_kursi,
        total_harga,
        status,
        pelanggan=None,
        jadwal=None
    ):
        self.id_pemesanan = id_pemesanan
        self.tanggal_pesan = tanggal_pesan
        self.jumlah_kursi = jumlah_kursi
        self.daftar_kursi = (
            daftar_kursi if daftar_kursi is not None else []
        )
        self.total_harga = total_harga
        self.status = status
        self.pelanggan = pelanggan
        self.jadwal = jadwal

    def pilih_kursi(self, nomor):
        if self.daftar_kursi is None:
            self.daftar_kursi = []

        self.daftar_kursi.append(nomor)

    def hitung_total(self):
        return self.total_harga

    def batalkan(self):
        self.status = "Dibatalkan"

    def cetak_tiket(self):
        return (
            f"ID Pemesanan: {self.id_pemesanan}\n"
            f"Tanggal Pesan: {self.tanggal_pesan}\n"
            f"Jumlah Kursi: {self.jumlah_kursi}\n"
            f"Daftar Kursi: {self.daftar_kursi}\n"
            f"Total Harga: Rp{self.total_harga}\n"
            f"Status: {self.status}"
        )
