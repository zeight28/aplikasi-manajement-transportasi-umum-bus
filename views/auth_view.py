import streamlit as st

from controllers.auth_controller import login, registrasi
from views.ui_components import render_hero, terminal_svg


def tampilkan_auth():
    st.markdown("<div style='height:12px'></div>", unsafe_allow_html=True)
    render_hero("Jelajahi perjalanan antarkota", "Pesan tiket bus dengan tampilan yang lebih sederhana, informasi perjalanan yang jelas, dan pengalaman yang nyaman.", "NUSABUS · BUS TICKET BOOKING")
    kiri, kanan = st.columns([1.05, 1], gap="large")
    with kiri:
        st.markdown("### 🧭 Perjalananmu, lebih terencana")
        st.markdown(f"<div class='soft-card'>{terminal_svg()}</div>", unsafe_allow_html=True)
        st.markdown("<div class='soft-card'><h3>🚌 Pilihan armada</h3><div class='soft-muted'>Lihat kelas ekonomi dan eksekutif beserta informasi kendaraan.</div></div><div class='soft-card'><h3>🎟️ Pemesanan praktis</h3><div class='soft-muted'>Cari jadwal, pilih jumlah tiket, dan pantau status pesanan.</div></div><div class='soft-card'><h3>💳 Pembayaran transparan</h3><div class='soft-muted'>Pantau status pembayaran pesanan dengan mudah. Seluruh proses pembayaran di aplikasi ini hanya simulasi dan tidak memproses uang sungguhan.</div></div>", unsafe_allow_html=True)
    with kanan:
        tab1, tab2 = st.tabs(["🔐 Masuk", "✨ Buat akun"])
        with tab1:
            st.subheader("Selamat datang kembali")
            with st.form("form_login"):
                nama_email = st.text_input("Nama pengguna atau email", placeholder="Masukkan nama atau email")
                password = st.text_input("Password", type="password")
                masuk = st.form_submit_button("Masuk ke akun", type="primary", use_container_width=True)
            if masuk:
                if login(nama_email, password):
                    st.success("Login berhasil. Selamat datang!")
                    st.rerun()
                else:
                    st.error("Nama/email atau password salah.")
        with tab2:
            st.subheader("Daftar pelanggan")
            with st.form("form_registrasi"):
                nama = st.text_input("Nama lengkap")
                email = st.text_input("Email")
                no_hp = st.text_input("Nomor HP", help="10–15 digit angka.")
                password_baru = st.text_input("Password", type="password", help="Minimal 8 karakter.")
                daftar = st.form_submit_button("Buat akun", type="primary", use_container_width=True)
            if daftar:
                berhasil, pesan = registrasi(nama, email, no_hp, password_baru)
                (st.success if berhasil else st.error)(pesan)
    st.markdown("<div class='footer-note'>Aplikasi demonstrasi akademik · NusaBus</div>", unsafe_allow_html=True)
