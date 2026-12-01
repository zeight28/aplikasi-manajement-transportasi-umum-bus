
from sqlalchemy import Column, String
from sqlalchemy.orm import relationship

from database.db import Base


class Pelanggan(Base):
    __tablename__ = "pelanggan"

    id_pelanggan = Column(String(10), primary_key=True)
    nama = Column(String(100), nullable=False)
    email = Column(String(100), unique=True, nullable=False)
    no_hp = Column(String(15), unique=True, nullable=False)
    password = Column(String(255), nullable=False)

    pemesanan = relationship(
        "PemesananTiket",
        back_populates="pelanggan"
    )

    def get_info(self):
        return (
            f"ID Pelanggan: {self.id_pelanggan}\n"
            f"Nama Pelanggan: {self.nama}\n"
            f"Email: {self.email}\n"
            f"No. HP: {self.no_hp}"
        )
