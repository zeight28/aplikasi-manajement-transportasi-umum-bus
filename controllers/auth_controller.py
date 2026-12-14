import hashlib
import hmac
import os

import streamlit as st
from sqlalchemy import or_, func
from sqlalchemy.exc import IntegrityError
from sqlalchemy.orm import joinedload

from database.db import get_session
from models.pelanggan import Pelanggan
from models.kendaraan import Kendaraan
from models.jadwal import Jadwal
from models.pemesanan_tiket import PemesananTiket


ADMIN = {"username": "admin", "password": "admin123"}
_HASH_PREFIX = "pbkdf2_sha256$"
_HASH_ITERATIONS = 310_000


def hash_password(password: str) -> str:
    """Hash password dengan PBKDF2-HMAC-SHA256 dan salt acak."""
    salt = os.urandom(16)
    digest = hashlib.pbkdf2_hmac(
        "sha256", password.encode("utf-8"), salt, _HASH_ITERATIONS
    )
    return (
        f"{_HASH_PREFIX}{_HASH_ITERATIONS}$"
        f"{salt.hex()}${digest.hex()}"
    )


def verify_password(password: str, stored_password: str) -> bool:
    """Mendukung hash baru dan password teks lama untuk migrasi saat login."""
    if not stored_password:
        return False
    if not stored_password.startswith(_HASH_PREFIX):
        return hmac.compare_digest(password, stored_password)
    try:
        algorithm, iterations, salt_hex, digest_hex = stored_password.split("$")
        if algorithm != "pbkdf2_sha256":
            return False
        calculated = hashlib.pbkdf2_hmac(
            "sha256", password.encode("utf-8"), bytes.fromhex(salt_hex), int(iterations)
        ).hex()
        return hmac.compare_digest(calculated, digest_hex)
    except (ValueError, TypeError):
        return False


def inisialisasi_session():
    data = {
        "pelanggan": [], "kendaraan": [], "jadwal": [], "pemesanan": [],
        "login": False, "role": None
    }
    for key, nilai in data.items():
        if key not in st.session_state:
            st.session_state[key] = nilai

    db = get_session()
    try:
        st.session_state.pelanggan = db.query(Pelanggan).all()
        st.session_state.kendaraan = db.query(Kendaraan).all()
        st.session_state.jadwal = db.query(Jadwal).options(
            joinedload(Jadwal.kendaraan)
        ).all()
        st.session_state.pemesanan = db.query(PemesananTiket).options(
            joinedload(PemesananTiket.pelanggan),
            joinedload(PemesananTiket.jadwal).joinedload(Jadwal.kendaraan)
        ).all()
    finally:
        db.close()


def login(nama_email, password):
    nama_email = (nama_email or "").strip()
    if not nama_email or not password:
        return False

    if nama_email.lower() == ADMIN["username"] and password == ADMIN["password"]:
        st.session_state.login = True
        st.session_state.role = "Admin"
        return True

    db = get_session()
    try:
        akun = db.query(Pelanggan).filter(
            or_(
                func.lower(Pelanggan.nama) == nama_email.lower(),
                func.lower(Pelanggan.email) == nama_email.lower()
            )
        ).first()
        if akun and verify_password(password, akun.password):
            # Upgrade password lama (teks biasa) setelah login valid.
            if not akun.password.startswith(_HASH_PREFIX):
                akun.password = hash_password(password)
                db.commit()
            st.session_state.login = True
            st.session_state.role = "Pelanggan"
            st.session_state.id_pelanggan = akun.id_pelanggan
            return True
        return False
    finally:
        db.close()


def registrasi(nama, email, no_hp, password):
    nama, email, no_hp = nama.strip(), email.strip(), no_hp.strip()
    if not nama or not email or not no_hp or not password:
        return False, "Semua data harus diisi."
    if "@" not in email or "." not in email.split("@")[-1]:
        return False, "Format email tidak valid."
    if not no_hp.isdigit() or not 10 <= len(no_hp) <= 15:
        return False, "Nomor HP harus terdiri dari 10–15 digit angka."
    if len(password) < 8:
        return False, "Password minimal 8 karakter."

    db = get_session()
    try:
        if db.query(Pelanggan).filter(func.lower(Pelanggan.email) == email.lower()).first():
            return False, "Email sudah terdaftar."
        if db.query(Pelanggan).filter(Pelanggan.no_hp == no_hp).first():
            return False, "Nomor HP sudah terdaftar."

        nomor_terakhir = 0
        for pelanggan in db.query(Pelanggan).all():
            try:
                id_lama = str(pelanggan.id_pelanggan)
                nomor = int(id_lama[3:]) if id_lama.startswith("PLG") else int(id_lama)
                nomor_terakhir = max(nomor_terakhir, nomor)
            except ValueError:
                continue
        id_baru = f"PLG{nomor_terakhir + 1:03d}"
        db.add(Pelanggan(
            id_pelanggan=id_baru, nama=nama, email=email, no_hp=no_hp,
            password=hash_password(password)
        ))
        db.commit()
        st.session_state.pelanggan = db.query(Pelanggan).all()
        return True, f"Registrasi berhasil! ID Pelanggan kamu: {id_baru}"
    except IntegrityError:
        db.rollback()
        return False, "Email atau nomor HP sudah terdaftar."
    finally:
        db.close()


def perbarui_profil(id_pelanggan, nama, email, no_hp):
    nama, email, no_hp = nama.strip(), email.strip(), no_hp.strip()
    if not nama or not email or not no_hp:
        return False, "Nama, email, dan nomor HP wajib diisi."
    if "@" not in email or "." not in email.split("@")[-1]:
        return False, "Format email tidak valid."
    if not no_hp.isdigit() or not 10 <= len(no_hp) <= 15:
        return False, "Nomor HP harus terdiri dari 10–15 digit angka."

    db = get_session()
    try:
        akun = db.query(Pelanggan).filter_by(id_pelanggan=id_pelanggan).first()
        if not akun:
            return False, "Akun pelanggan tidak ditemukan."
        email_ada = db.query(Pelanggan).filter(
            func.lower(Pelanggan.email) == email.lower(),
            Pelanggan.id_pelanggan != id_pelanggan
        ).first()
        hp_ada = db.query(Pelanggan).filter(
            Pelanggan.no_hp == no_hp, Pelanggan.id_pelanggan != id_pelanggan
        ).first()
        if email_ada:
            return False, "Email sudah digunakan akun lain."
        if hp_ada:
            return False, "Nomor HP sudah digunakan akun lain."
        akun.nama, akun.email, akun.no_hp = nama, email, no_hp
        db.commit()
        st.session_state.pelanggan = db.query(Pelanggan).all()
        return True, "Profil berhasil diperbarui."
    except IntegrityError:
        db.rollback()
        return False, "Email atau nomor HP sudah digunakan akun lain."
    finally:
        db.close()


def ubah_password(id_pelanggan, password_lama, password_baru, konfirmasi):
    if not password_lama or not password_baru or not konfirmasi:
        return False, "Semua kolom password wajib diisi."
    if len(password_baru) < 8:
        return False, "Password baru minimal 8 karakter."
    if password_baru != konfirmasi:
        return False, "Konfirmasi password baru tidak sama."

    db = get_session()
    try:
        akun = db.query(Pelanggan).filter_by(id_pelanggan=id_pelanggan).first()
        if not akun or not verify_password(password_lama, akun.password):
            return False, "Password lama tidak sesuai."
        akun.password = hash_password(password_baru)
        db.commit()
        return True, "Password berhasil diubah."
    finally:
        db.close()


def logout():
    st.session_state.login = False
    st.session_state.role = None
    for key in ("id_pelanggan", "menu_pelanggan", "menu_pelanggan_v2", "id_jadwal_dipilih", "payment_order_id"):
        st.session_state.pop(key, None)
    st.rerun()
