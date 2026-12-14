
import streamlit as st

from controllers.auth_controller import (
    inisialisasi_session,
    logout
)

from views.auth_view import tampilkan_auth
from views.admin_view import tampilkan_admin
from views.pelanggan_view import tampilkan_pelanggan

from database.db import create_tables
from views.ui_components import render_global_styles


st.set_page_config(
    page_title="Sistem Pemesanan Tiket Bus",
    page_icon="🚌",
    layout="wide"
)


# Inisialisasi database dan session
create_tables()
render_global_styles()
inisialisasi_session()


# HALAMAN LOGIN
if not st.session_state.login:
    tampilkan_auth()

# HALAMAN SETELAH LOGIN
else:

    if st.session_state.role == "Admin":
        tampilkan_admin()

    elif st.session_state.role == "Pelanggan":
        tampilkan_pelanggan()

    st.sidebar.divider()

    if st.sidebar.button("🚪 Logout", use_container_width=True):
        logout()
