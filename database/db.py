
from pathlib import Path

from sqlalchemy import URL, create_engine, inspect, text
from sqlalchemy.orm import declarative_base, sessionmaker


# Menentukan lokasi database di folder utama proyek
PROJECT_ROOT = Path(__file__).resolve().parent.parent
DATABASE_PATH = PROJECT_ROOT / "bus.db"

# Membuat URL koneksi database SQLite
DATABASE_URL = URL.create(
    drivername="sqlite",
    database=str(DATABASE_PATH)
)

# Membuat koneksi database
engine = create_engine(
    DATABASE_URL,
    connect_args={"check_same_thread": False}
)

# Membuat session database
SessionLocal = sessionmaker(
    autocommit=False,
    autoflush=False,
    bind=engine
)

# Dasar untuk membuat model database
Base = declarative_base()


def get_session():
    """Membuat session database baru."""
    return SessionLocal()


def create_tables():
    """Membuat tabel baru dan menambahkan kolom opsional secara aman.

    Migrasi bersifat additive: tabel dan data lama tidak dihapus.
    """
    Base.metadata.create_all(bind=engine)

    # Kolom tambahan untuk tanggal keberangkatan dan alur pembayaran.
    # Pemeriksaan ini membuat fungsi aman dijalankan berulang kali.
    migrations = {
        "jadwal": {
            "tanggal_berangkat": "VARCHAR(10)"
        },
        "pemesanan": {
            "metode_pembayaran": "VARCHAR(30)",
            "referensi_pembayaran": "VARCHAR(40)",
            "waktu_pembayaran": "VARCHAR(30)",
            "waktu_verifikasi": "VARCHAR(30)"
        }
    }

    inspector = inspect(engine)
    with engine.begin() as connection:
        for table_name, columns in migrations.items():
            if not inspector.has_table(table_name):
                continue
            existing = {column["name"] for column in inspector.get_columns(table_name)}
            for column_name, column_type in columns.items():
                if column_name not in existing:
                    connection.execute(
                        text(
                            f'ALTER TABLE "{table_name}" '
                            f'ADD COLUMN "{column_name}" {column_type}'
                        )
                    )
