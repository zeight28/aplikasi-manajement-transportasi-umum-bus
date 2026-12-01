
from sqlalchemy import create_engine
from sqlalchemy.orm import declarative_base, sessionmaker

# Membuat koneksi database SQLite
DATABASE_URL = "sqlite:///bus.db"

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

# Dasar untuk membuat tabel
Base = declarative_base()

def create_tables():
    Base.metadata.create_all(bind=engine)