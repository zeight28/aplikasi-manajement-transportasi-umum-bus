
import streamlit as st

from controllers.auth_controller import login, registrasi


def tampilkan_auth():
    st.title("🚌 Sistem Pemesanan Tiket Bus")

    tab1, tab2 = st.tabs(["Login", "Registrasi"])

    with tab1:
        st.subheader("Login")

        nama_email = st.text_input("Nama / Email")

        password = st.text_input(
            "Password",
            type="password",
            key="login_password"
        )

        if st.button("Masuk"):
            if login(nama_email, password):
                st.rerun()
            else:
                st.error("Nama/email atau password salah.")

    with tab2:
        st.subheader("Registrasi Pelanggan")

        nama = st.text_input("Nama Pelanggan")
        email = st.text_input("Email")
        no_hp = st.text_input(
            "Nomor HP",
            help="Masukkan 10–15 digit angka."
        )

        password_baru = st.text_input(
            "Password",
            type="password",
            key="register_password"
        )

        if st.button("Daftar"):
            berhasil, pesan = registrasi(
                nama,
                email,
                no_hp,
                password_baru
            )

            if berhasil:
                st.success(pesan)
            else:
                st.error(pesan)
