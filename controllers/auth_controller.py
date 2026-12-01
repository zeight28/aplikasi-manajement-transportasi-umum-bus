
import streamlit as st

from sqlalchemy import or_, func
from sqlalchemy.exc import IntegrityError
from sqlalchemy.orm import joinedload

from database.db import get_session
from models.pelanggan import Pelanggan
from models.kendaraan import Kendaraan
from models.jadwal import Jadwal
from models.pemesanan_tiket import PemesananTiket


ADMIN = {
    "username": "admin",
    "password": "admin123"
}


def inisialisasi_session():
    data = {
        "pelanggan": [],
        "kendaraan": [],
        "jadwal": [],
        "pemesanan": [],
        "login": False,
        "role": None
    }

    for key, nilai in data.items():
        if key not in st.session_state:
            st.session_state[key] = nilai

    db = get_session()

    try:
        # Mengambil data pelanggan
        st.session_state.pelanggan = db.query(Pelanggan).all()

        # Mengambil data kendaraan
        st.session_state.kendaraan = db.query(Kendaraan).all()

        # Mengambil jadwal beserta kendaraannya
        st.session_state.jadwal = db.query(Jadwal).options(
            joinedload(Jadwal.kendaraan)
        ).all()

        # Mengambil pemesanan beserta relasinya
        st.session_state.pemesanan = db.query(PemesananTiket).options(
            joinedload(PemesananTiket.pelanggan),
            joinedload(PemesananTiket.jadwal).joinedload(
                Jadwal.kendaraan
            )
        ).all()

    finally:
        db.close()


def login(nama_email, password):
    nama_email = nama_email.strip()

    if not nama_email or not password:
        return False

    # Login Admin
    if (
        nama_email.lower() == ADMIN["username"]
        and password == ADMIN["password"]
    ):
        st.session_state.login = True
        st.session_state.role = "Admin"
        return True

    db = get_session()

    try:
        akun = db.query(Pelanggan).filter(
            or_(
                func.lower(Pelanggan.nama) == nama_email.lower(),
                func.lower(Pelanggan.email) == nama_email.lower()
            ),
            Pelanggan.password == password
        ).first()

        if akun:
            st.session_state.login = True
            st.session_state.role = "Pelanggan"
            st.session_state.id_pelanggan = akun.id_pelanggan
            return True

        return False

    finally:
        db.close()


def registrasi(nama, email, no_hp, password):
    nama = nama.strip()
    email = email.strip()
    no_hp = no_hp.strip()

    # Validasi data kosong
    if not nama or not email or not no_hp or not password:
        return False, "Semua data harus diisi."

    # Validasi nomor HP
    if not no_hp.isdigit():
        return False, "Nomor HP hanya boleh berisi angka."

    if len(no_hp) < 10 or len(no_hp) > 15:
        return False, "Nomor HP harus terdiri dari 10–15 digit."

    db = get_session()

    try:
        # Memeriksa email yang sudah terdaftar
        email_ada = db.query(Pelanggan).filter(
            func.lower(Pelanggan.email) == email.lower()
        ).first()

        if email_ada:
            return False, "Email sudah terdaftar."

        # Memeriksa nomor HP yang sudah terdaftar
        hp_ada = db.query(Pelanggan).filter(
            Pelanggan.no_hp == no_hp
        ).first()

        if hp_ada:
            return False, "Nomor HP sudah terdaftar."

        # Membuat ID pelanggan otomatis
        nomor_terakhir = 0

        semua_pelanggan = db.query(Pelanggan).all()

        for pelanggan in semua_pelanggan:
            try:
                id_lama = str(pelanggan.id_pelanggan)

                if id_lama.startswith("PLG"):
                    nomor = int(id_lama[3:])
                else:
                    nomor = int(id_lama)

                nomor_terakhir = max(nomor_terakhir, nomor)

            except ValueError:
                continue

        id_baru = f"PLG{nomor_terakhir + 1:03d}"

        # Membuat objek pelanggan baru
        pelanggan_baru = Pelanggan(
            id_pelanggan=id_baru,
            nama=nama,
            email=email,
            no_hp=no_hp,
            password=password
        )

        db.add(pelanggan_baru)
        db.commit()

        # Memperbarui data pelanggan di session
        st.session_state.pelanggan = db.query(Pelanggan).all()

        return True, (
            f"Registrasi berhasil! ID Pelanggan kamu: {id_baru}"
        )

    except IntegrityError:
        db.rollback()
        return False, "Email atau nomor HP sudah terdaftar."

    finally:
        db.close()


def logout():
    st.session_state.login = False
    st.session_state.role = None

    if "id_pelanggan" in st.session_state:
        del st.session_state.id_pelanggan

    st.rerun()
