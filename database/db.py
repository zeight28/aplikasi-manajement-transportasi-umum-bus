
from pathlib import Path

from sqlalchemy import URL, create_engine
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
    """Membuat tabel yang belum tersedia."""
    Base.metadata.create_all(bind=engine)
