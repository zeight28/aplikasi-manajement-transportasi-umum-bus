
from sqlalchemy import Column, String, Float, ForeignKey
from sqlalchemy.orm import relationship

from database.db import Base


class Jadwal(Base):
    __tablename__ = "jadwal"

    id_jadwal = Column(String(20), primary_key=True)
    asal = Column(String(100), nullable=False)
    tujuan = Column(String(100), nullable=False)
    jam_berangkat = Column(String(10), nullable=False)
    tanggal_berangkat = Column(String(10), nullable=True)
    jarak_km = Column(Float, nullable=False)

    kendaraan_id = Column(
        String(20),
        ForeignKey("kendaraan.id_kendaraan"),
        nullable=True
    )

    kendaraan = relationship(
        "Kendaraan",
        back_populates="jadwal"
    )

    def __init__(
        self,
        id_jadwal,
        asal,
        tujuan,
        jam_berangkat,
        jarak_km,
        kendaraan=None,
        tanggal_berangkat=None
    ):
        self.id_jadwal = id_jadwal
        self.asal = asal
        self.tujuan = tujuan
        self.jam_berangkat = jam_berangkat
        self.tanggal_berangkat = tanggal_berangkat
        self.jarak_km = jarak_km
        self.kendaraan = kendaraan

    def get_info(self):
        return (
            f"ID Jadwal: {self.id_jadwal}\n"
            f"Asal: {self.asal}\n"
            f"Tujuan: {self.tujuan}\n"
            f"Jam Berangkat: {self.jam_berangkat}\n"
            f"Tanggal Berangkat: {self.tanggal_berangkat or 'Belum ditentukan'}\n"
            f"Jarak: {self.jarak_km} km"
        )

    def validasi_jadwal(self):
        if not self.id_jadwal:
            return False

        if not self.asal or not self.tujuan:
            return False

        if self.asal.strip().lower() == self.tujuan.strip().lower():
            return False

        if not self.jam_berangkat:
            return False

        if self.jarak_km is None or self.jarak_km <= 0:
            return False

        return True
