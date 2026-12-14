import uuid
from html import escape
from datetime import datetime, date

import streamlit as st
from sqlalchemy.orm import joinedload

from controllers.auth_controller import perbarui_profil, ubah_password
from database.db import get_session
from models.bus_eksekutif import BusEksekutif
from models.pemesanan_tiket import PemesananTiket
from models.jadwal import Jadwal
from views.ui_components import render_hero, bus_svg


def muat_pemesanan():
    db = get_session()
    try:
        return db.query(PemesananTiket).options(
            joinedload(PemesananTiket.pelanggan),
            joinedload(PemesananTiket.jadwal).joinedload(Jadwal.kendaraan)
        ).all()
    finally:
        db.close()


def muat_jadwal():
    db = get_session()
    try:
        return db.query(Jadwal).options(joinedload(Jadwal.kendaraan)).all()
    finally:
        db.close()


def jumlah_kursi_tersisa(jadwal, semua_pemesanan):
    kendaraan = jadwal.kendaraan
    if kendaraan is None:
        return 0
    terpesan = sum(
        p.jumlah_kursi for p in semua_pemesanan
        if p.jadwal and p.jadwal.id_jadwal == jadwal.id_jadwal
        and p.status != "Dibatalkan"
    )
    return max(0, kendaraan.kapasitas - terpesan)


def mulai_pembayaran(id_pemesanan, metode):
    db = get_session()
    try:
        pesanan = db.query(PemesananTiket).filter_by(id_pemesanan=id_pemesanan).first()
        if not pesanan:
            return False, "Pesanan tidak ditemukan."
        if pesanan.status not in ("Dipesan", "Menunggu Pembayaran"):
            return False, "Pesanan ini tidak dapat memulai pembayaran."
        if pesanan.status == "Dipesan":
            pesanan.status = "Menunggu Pembayaran"
            pesanan.metode_pembayaran = metode
            pesanan.referensi_pembayaran = f"DEMO-{uuid.uuid4().hex[:10].upper()}"
            pesanan.waktu_pembayaran = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
            pesanan.waktu_verifikasi = None
        else:
            pesanan.metode_pembayaran = metode
        db.commit()
        return True, "Instruksi pembayaran berhasil dibuat."
    except Exception as exc:
        db.rollback()
        return False, f"Gagal membuat pembayaran: {exc}"
    finally:
        db.close()


def verifikasi_pembayaran_demo(id_pemesanan):
    db = get_session()
    try:
        pesanan = db.query(PemesananTiket).filter_by(id_pemesanan=id_pemesanan).first()
        if not pesanan or pesanan.status != "Menunggu Pembayaran":
            return False, "Tidak ada pembayaran yang menunggu verifikasi."
        # Konfirmasi ini hanya simulasi lokal, bukan verifikasi transaksi QRIS riil.
        pesanan.status = "Dibayar"
        pesanan.waktu_verifikasi = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        db.commit()
        return True, "Simulasi pembayaran berhasil dikonfirmasi."
    except Exception as exc:
        db.rollback()
        return False, f"Verifikasi gagal: {exc}"
    finally:
        db.close()




def buka_menu_cari_tiket():
    st.session_state.menu_pelanggan_v2 = "🔎 Cari Tiket"


def buka_menu_jadwal():
    st.session_state.menu_pelanggan_v2 = "🗓️ Jadwal"


def mulai_pembayaran_dan_buka_menu(id_pemesanan, metode):
    """Callback Streamlit agar status dan navigasi berubah sebelum rerun."""
    ok, pesan = mulai_pembayaran(id_pemesanan, metode)
    st.session_state["_notifikasi_pelanggan"] = (ok, pesan)
    if ok:
        st.session_state.menu_pelanggan_v2 = "💳 Pembayaran"


def konfirmasi_demo_dan_buka_pesanan(id_pemesanan):
    """Callback konfirmasi eksplisit untuk simulasi pembayaran."""
    ok, pesan = verifikasi_pembayaran_demo(id_pemesanan)
    st.session_state[f"konfirmasi_demo_{id_pemesanan}"] = False
    st.session_state["_notifikasi_pelanggan"] = (ok, pesan)
    if ok:
        st.session_state.menu_pelanggan_v2 = "🧾 Pesanan"


def ubah_status_pemesanan(id_pemesanan, status):
    db = get_session()
    try:
        pesanan = db.query(PemesananTiket).filter_by(id_pemesanan=id_pemesanan).first()
        if not pesanan:
            return False
        if status == "Dibatalkan" and pesanan.status == "Dibayar":
            return False
        pesanan.status = status
        db.commit()
        return True
    except Exception:
        db.rollback()
        raise
    finally:
        db.close()


def _status_badge(status):
    colors = {
        "Dipesan": ("#fff3d8", "#8a641c"),
        "Menunggu Pembayaran": ("#e9f1fb", "#315f8b"),
        "Dibayar": ("#e4f4ed", "#287451"),
        "Dibatalkan": ("#fce9e8", "#a3433d")
    }
    bg, fg = colors.get(status, ("#eef1f4", "#526575"))
    st.markdown(
        f'<span style="display:inline-block;background:{bg};color:{fg};padding:5px 11px;border-radius:999px;font-size:12px;font-weight:800">{status}</span>',
        unsafe_allow_html=True
    )


def _jenis_bus(kendaraan):
    return "Bus Eksekutif" if isinstance(kendaraan, BusEksekutif) else "Bus Ekonomi"


def _harga(jadwal):
    if not jadwal.kendaraan:
        return 0
    return jadwal.kendaraan.hitung_tarif(jadwal.jarak_km)


def _render_bus(jadwal, pemesanan, key_prefix="route"):
    kendaraan = jadwal.kendaraan
    if kendaraan is None:
        return
    kind = "eksekutif" if isinstance(kendaraan, BusEksekutif) else "ekonomi"
    left, right = st.columns([1, 1.7], gap="large")
    with left:
        st.markdown(f'<div class="soft-card">{bus_svg(kind)}</div>', unsafe_allow_html=True)
    with right:
        st.markdown(f'<div class="route-line">{escape(jadwal.asal)} <span style="color:#79a9ad">→</span> {escape(jadwal.tujuan)}</div>', unsafe_allow_html=True)
        demo_label = " · DATA SIMULASI" if jadwal.id_jadwal.startswith("DMO") else ""
        st.caption(f"{_jenis_bus(kendaraan)} · {jadwal.tanggal_berangkat or 'Tanggal belum ditentukan'} · {jadwal.jam_berangkat}{demo_label}")
        c1, c2, c3 = st.columns(3)
        c1.metric("Harga", f"Rp{_harga(jadwal):,.0f}")
        c2.metric("Kursi tersedia", jumlah_kursi_tersisa(jadwal, pemesanan))
        c3.metric("Jarak", f"{jadwal.jarak_km:,.0f} km")
        st.caption(f"Armada: {kendaraan.id_kendaraan} · Plat: {kendaraan.plat_nomor} · Kapasitas: {kendaraan.kapasitas} kursi")
        if isinstance(kendaraan, BusEksekutif):
            st.caption("Fasilitas: " + " · ".join(kendaraan.fasilitas))
        else:
            st.caption("Fasilitas mengikuti spesifikasi armada ekonomi yang dikelola admin.")


def buka_pemesanan_dari_pencarian(id_jadwal):
    """Callback navigasi: ubah pilihan radio sebelum widget dirender."""
    st.session_state.id_jadwal_dipilih = id_jadwal
    st.session_state.menu_pelanggan_v2 = "🎟️ Pesan Tiket"


def _render_ticket(p):
    jadwal = p.jadwal
    if not jadwal:
        st.warning("Detail jadwal tidak tersedia.")
        return
    with st.container(border=True):
        st.markdown(f"### 🎟️ {p.id_pemesanan}")
        st.caption("E-TIKET DIGITAL · SIMPAN KODE PEMESANAN INI")
        st.markdown(f"<div class='route-line'>{escape(jadwal.asal)} <span style='color:#79a9ad'>→</span> {escape(jadwal.tujuan)}</div>", unsafe_allow_html=True)
        a, b, c = st.columns(3)
        a.write(f"**Penumpang**\n{p.pelanggan.nama if p.pelanggan else '-'}")
        b.write(f"**Tanggal**\n{jadwal.tanggal_berangkat or '-'}")
        c.write(f"**Keberangkatan**\n{jadwal.jam_berangkat}")
        a, b, c = st.columns(3)
        a.write(f"**Jumlah tiket**\n{p.jumlah_kursi}")
        b.write(f"**Bus**\n{_jenis_bus(jadwal.kendaraan) if jadwal.kendaraan else '-'}")
        c.write(f"**Total**\nRp{p.total_harga:,.0f}")
        st.success(f"LUNAS · Diverifikasi {p.waktu_verifikasi or '-'}")
        st.caption(f"Metode pembayaran: {p.metode_pembayaran or '-'} · Referensi: {p.referensi_pembayaran or '-'}")


def tampilkan_pelanggan():
    pelanggan_login = next(
        (p for p in st.session_state.pelanggan
         if p.id_pelanggan == st.session_state.get("id_pelanggan")), None
    )
    if pelanggan_login is None:
        st.error("Data pelanggan tidak ditemukan. Silakan login kembali.")
        return

    st.sidebar.markdown("<div style='font-size:25px;font-weight:800'>🚌 NusaBus</div><div style='font-size:12px;opacity:.8'>Perjalanan nyaman dimulai di sini</div>", unsafe_allow_html=True)
    st.sidebar.divider()
    st.sidebar.markdown(f"**Halo, {pelanggan_login.nama.split()[0]}!**")
    menu_labels = [
        "🏠 Beranda", "🔎 Cari Tiket", "🗓️ Jadwal", "🎟️ Pesan Tiket",
        "🧾 Pesanan", "💳 Pembayaran", "👤 Profil"
    ]
    menu = st.sidebar.radio("MENU PELANGGAN", menu_labels, key="menu_pelanggan_v2")
    notifikasi = st.session_state.pop("_notifikasi_pelanggan", None)
    if notifikasi:
        berhasil, pesan = notifikasi
        (st.success if berhasil else st.error)(pesan)
    st.sidebar.markdown("<div class='footer-note'>NusaBus · Demo akademik</div>", unsafe_allow_html=True)

    # Muat ulang data supaya status dan profil selalu konsisten dengan database.
    st.session_state.jadwal = muat_jadwal()
    st.session_state.pemesanan = muat_pemesanan()
    jadwal_semua = st.session_state.jadwal
    pemesanan_semua = st.session_state.pemesanan
    pesanan_saya = [p for p in pemesanan_semua if p.pelanggan and p.pelanggan.id_pelanggan == pelanggan_login.id_pelanggan]

    if menu == "🏠 Beranda":
        render_hero(f"Halo, {pelanggan_login.nama.split()[0]}!", "Temukan perjalanan antarkota yang nyaman. Cari rute, pilih armada, dan kelola tiketmu dari satu tempat.")
        total = len(pesanan_saya)
        pending = sum(p.status == "Menunggu Pembayaran" for p in pesanan_saya)
        paid = sum(p.status == "Dibayar" for p in pesanan_saya)
        c1, c2, c3 = st.columns(3)
        c1.metric("Total pesanan", total)
        c2.metric("Menunggu pembayaran", pending)
        c3.metric("Tiket terbayar", paid)
        tombol_cari, tombol_jadwal, _ = st.columns([1, 1, 2])
        with tombol_cari:
            st.button("🔎 Cari Tiket", type="primary", use_container_width=True, on_click=buka_menu_cari_tiket)
        with tombol_jadwal:
            st.button("🗓️ Lihat Jadwal", use_container_width=True, on_click=buka_menu_jadwal)
        st.subheader("Rute yang tersedia")
        tersedia = [j for j in jadwal_semua if j.kendaraan and jumlah_kursi_tersisa(j, pemesanan_semua) > 0][:3]
        if not tersedia:
            st.info("Belum ada jadwal yang tersedia. Silakan cek kembali nanti.")
        for j in tersedia:
            with st.container(border=True):
                _render_bus(j, pemesanan_semua, "home")
        st.markdown("<div class='footer-note'>Jadwal dan tarif mengikuti data yang dimasukkan admin. Data demonstrasi bukan informasi operasional real-time.</div>", unsafe_allow_html=True)

    elif menu == "🔎 Cari Tiket":
        render_hero("Cari perjalanan", "Gunakan filter kota dan tanggal untuk menemukan jadwal bus yang sesuai.", "TEMUKAN RUTE PILIHANMU")
        with st.form("form_cari_perjalanan"):
            c1, c2 = st.columns(2)
            asal = c1.text_input("Kota asal", placeholder="Contoh: Pekalongan")
            tujuan = c2.text_input("Kota tujuan", placeholder="Contoh: Semarang")
            filter_tanggal = st.checkbox("Filter tanggal keberangkatan")
            tanggal = st.date_input("Tanggal keberangkatan", value=date.today(), disabled=not filter_tanggal)
            cari = st.form_submit_button("🔎 Cari perjalanan", use_container_width=True)
        if cari:
            st.session_state.filter_asal = asal.strip()
            st.session_state.filter_tujuan = tujuan.strip()
            st.session_state.filter_tanggal_aktif = filter_tanggal
            st.session_state.filter_tanggal = tanggal.isoformat() if filter_tanggal else None
            st.session_state.hasil_cari_aktif = True
        if st.session_state.get("hasil_cari_aktif"):
            a = st.session_state.get("filter_asal", "").lower()
            t = st.session_state.get("filter_tujuan", "").lower()
            d = st.session_state.get("filter_tanggal")
            hasil = [j for j in jadwal_semua if j.kendaraan
                     and (not a or a in j.asal.lower())
                     and (not t or t in j.tujuan.lower())
                     and (not d or j.tanggal_berangkat == d)]
            st.caption(f"Ditemukan {len(hasil)} jadwal. Kursi yang sudah dipesan atau menunggu pembayaran dihitung sebagai terisi.")
            if st.session_state.get("filter_tanggal_aktif") and not hasil:
                st.info("Tidak ada jadwal pada tanggal tersebut. Jadwal lama yang belum memiliki tanggal keberangkatan tidak akan masuk filter tanggal.")
            for j in hasil:
                with st.container(border=True):
                    _render_bus(j, pemesanan_semua)
                    sisa = jumlah_kursi_tersisa(j, pemesanan_semua)
                    if sisa > 0:
                        st.button(
                            "Pilih perjalanan",
                            key=f"pilih_cari_{j.id_jadwal}",
                            use_container_width=True,
                            on_click=buka_pemesanan_dari_pencarian,
                            args=(j.id_jadwal,)
                        )
                    else:
                        st.warning("Kursi pada jadwal ini sudah penuh.")

    elif menu == "🗓️ Jadwal":
        render_hero("Jadwal keberangkatan", "Lihat detail rute, kelas bus, harga, fasilitas, dan kapasitas kursi.", "JADWAL PERJALANAN")
        if not jadwal_semua:
            st.info("Belum ada jadwal. Admin perlu menambahkan jadwal terlebih dahulu.")
        else:
            for j in jadwal_semua:
                if not j.kendaraan:
                    continue
                with st.container(border=True):
                    _render_bus(j, pemesanan_semua)
                    st.caption(f"ID Jadwal: {j.id_jadwal}")

    elif menu == "🎟️ Pesan Tiket":
        render_hero("Pesan tiket bus", "Pilih jadwal, tentukan jumlah tiket, lalu lanjutkan ke pembayaran.", "PESAN DENGAN MUDAH")
        tersedia = [j for j in jadwal_semua if j.kendaraan and jumlah_kursi_tersisa(j, pemesanan_semua) > 0]
        if not tersedia:
            st.info("Belum ada jadwal dengan kursi tersedia.")
        else:
            ids = [j.id_jadwal for j in tersedia]
            pilihan_awal = st.session_state.get("id_jadwal_dipilih")
            index = ids.index(pilihan_awal) if pilihan_awal in ids else 0
            id_pilihan = st.selectbox("Pilih rute", ids, index=index, format_func=lambda value: next((f"{j.asal} → {j.tujuan} · {j.jam_berangkat} · {j.tanggal_berangkat or 'Tanggal belum ditentukan'}" for j in tersedia if j.id_jadwal == value), value))
            j = next(item for item in tersedia if item.id_jadwal == id_pilihan)
            st.session_state.id_jadwal_dipilih = id_pilihan
            with st.container(border=True):
                _render_bus(j, pemesanan_semua)
            sisa = jumlah_kursi_tersisa(j, pemesanan_semua)
            jumlah = st.number_input("Jumlah tiket", min_value=1, max_value=max(1, sisa), value=1, step=1)
            harga = _harga(j)
            total = harga * int(jumlah)
            st.markdown(f"<div class='soft-card'><div class='soft-muted'>RINGKASAN PEMESANAN</div><h3>{j.asal} → {j.tujuan}</h3><div class='soft-muted'>Keberangkatan: {j.tanggal_berangkat or "Tanggal belum ditentukan"} · {j.jam_berangkat}</div><div style='display:flex;justify-content:space-between;gap:10px;flex-wrap:wrap'><span>{jumlah} tiket × Rp{harga:,.0f}</span><strong style='font-size:21px;color:#244e70'>Rp{total:,.0f}</strong></div></div>", unsafe_allow_html=True)
            if st.button("Konfirmasi pemesanan", type="primary", use_container_width=True):
                if int(jumlah) > sisa:
                    st.error("Jumlah kursi melebihi ketersediaan.")
                else:
                    nomor = max((int(p.id_pemesanan[3:]) for p in pemesanan_semua if p.id_pemesanan.startswith("PSN") and p.id_pemesanan[3:].isdigit()), default=0) + 1
                    baru = PemesananTiket(
                        id_pemesanan=f"PSN{nomor:03d}",
                        tanggal_pesan=datetime.now().strftime("%Y-%m-%d %H:%M"),
                        jumlah_kursi=int(jumlah), daftar_kursi=[], total_harga=total,
                        status="Dipesan", pelanggan=pelanggan_login, jadwal=j
                    )
                    db = get_session()
                    try:
                        db.add(baru)
                        db.commit()
                        st.success(f"Pemesanan {baru.id_pemesanan} berhasil dibuat. Lanjutkan pembayaran dari menu Pesanan.")
                        st.session_state.pemesanan = muat_pemesanan()
                        st.rerun()
                    except Exception as exc:
                        db.rollback()
                        st.error(f"Gagal menyimpan pemesanan: {exc}")
                    finally:
                        db.close()

    elif menu == "🧾 Pesanan":
        render_hero("Pesanan saya", "Pantau status pemesanan, lanjutkan pembayaran, dan akses tiket digital.", "RIWAYAT & TIKET")
        if not pesanan_saya:
            st.info("Kamu belum memiliki pesanan. Mulai dengan mencari tiket.")
        for p in reversed(pesanan_saya):
            with st.expander(f"{p.id_pemesanan} · {p.status} · Rp{p.total_harga:,.0f}", expanded=p.status == "Menunggu Pembayaran"):
                if p.jadwal:
                    st.markdown(f"<div class='route-line'>{escape(p.jadwal.asal)} → {escape(p.jadwal.tujuan)}</div>", unsafe_allow_html=True)
                    st.caption(f"{p.jadwal.tanggal_berangkat or 'Tanggal belum ditentukan'} · {p.jadwal.jam_berangkat}")
                st.write(f"Jumlah tiket: **{p.jumlah_kursi}** · Total: **Rp{p.total_harga:,.0f}**")
                _status_badge(p.status)
                if p.status == "Dipesan":
                    metode = st.selectbox("Metode pembayaran", ["QRIS", "Transfer Bank", "Tunai"], key=f"metode_{p.id_pemesanan}")
                    st.button(
                        "Lanjut ke pembayaran",
                        key=f"mulai_{p.id_pemesanan}",
                        type="primary",
                        use_container_width=True,
                        on_click=mulai_pembayaran_dan_buka_menu,
                        args=(p.id_pemesanan, metode)
                    )
                    if st.button("Batalkan pesanan", key=f"batal_{p.id_pemesanan}"):
                        if ubah_status_pemesanan(p.id_pemesanan, "Dibatalkan"):
                            st.success("Pesanan dibatalkan.")
                            st.rerun()
                elif p.status == "Menunggu Pembayaran":
                    st.info("Pembayaran belum dikonfirmasi. Buka menu Pembayaran untuk melihat instruksi.")
                    if st.button("Batalkan pesanan", key=f"batal_pending_{p.id_pemesanan}"):
                        if ubah_status_pemesanan(p.id_pemesanan, "Dibatalkan"):
                            st.success("Pesanan dibatalkan.")
                            st.rerun()
                elif p.status == "Dibayar":
                    _render_ticket(p)
                elif p.status == "Dibatalkan":
                    st.caption("Pesanan ini telah dibatalkan.")

    elif menu == "💳 Pembayaran":
        render_hero("Pembayaran", "Selesaikan pembayaran dan periksa status transaksi. Mode pembayaran saat ini adalah simulasi akademik.", "PEMBAYARAN AMAN & TRANSPARAN")
        menunggu = [p for p in pesanan_saya if p.status == "Menunggu Pembayaran"]
        if not menunggu:
            st.info("Tidak ada pembayaran yang menunggu. Pesanan baru akan muncul di sini setelah kamu memilih metode pembayaran.")
        for p in menunggu:
            with st.container(border=True):
                st.subheader(f"Pesanan {p.id_pemesanan}")
                st.markdown(f"<div class='route-line'>{escape(p.jadwal.asal) if p.jadwal else '-'} → {escape(p.jadwal.tujuan) if p.jadwal else '-'}</div>", unsafe_allow_html=True)
                st.metric("Total yang harus dibayar", f"Rp{p.total_harga:,.0f}")
                st.write(f"**Metode:** {p.metode_pembayaran or '-'}")
                st.write(f"**Referensi DEMO:** `{p.referensi_pembayaran or '-'}`")
                if p.metode_pembayaran == "QRIS":
                    st.markdown("<div class='payment-demo'><div style='font-size:38px;line-height:1.2'>▦</div><strong>QRIS BELUM TERHUBUNG · DEMO</strong><p style='color:#766b52;margin:8px 0 0'>Area ini hanya penanda metode QRIS, bukan kode QR pembayaran. Aplikasi belum terhubung ke penyedia QRIS sehingga tidak ada transaksi atau penerimaan uang sungguhan.</p></div>", unsafe_allow_html=True)
                elif p.metode_pembayaran == "Transfer Bank":
                    st.info("DEMO: Informasi rekening tidak disediakan karena aplikasi belum terhubung dengan bank atau payment gateway.")
                else:
                    st.info("DEMO: Pembayaran tunai harus dikonfirmasi petugas pada sistem operasional. Tombol di bawah hanya mensimulasikan konfirmasi.")
                st.caption(f"Dibuat: {p.waktu_pembayaran or '-'}")
                st.warning("Mode DEMO: tidak ada uang sungguhan yang diproses. Status belum lunas sampai simulasi dikonfirmasi.")
                konfirmasi_key = f"konfirmasi_demo_{p.id_pemesanan}"
                if not st.session_state.get(konfirmasi_key, False):
                    if st.button("Periksa Pembayaran", key=f"periksa_{p.id_pemesanan}", type="primary", use_container_width=True):
                        st.session_state[konfirmasi_key] = True
                        st.rerun()
                else:
                    st.warning("Konfirmasi simulasi: tombol berikut akan mengubah status pesanan menjadi DIBAYAR untuk keperluan demonstrasi saja.")
                    konfirmasi_col, batal_col = st.columns(2)
                    with konfirmasi_col:
                        st.button(
                            "Konfirmasi Berhasil · DEMO",
                            key=f"konfirmasi_{p.id_pemesanan}",
                            type="primary",
                            use_container_width=True,
                            on_click=konfirmasi_demo_dan_buka_pesanan,
                            args=(p.id_pemesanan,)
                        )
                    with batal_col:
                        if st.button("Batalkan konfirmasi", key=f"batal_konfirmasi_{p.id_pemesanan}", use_container_width=True):
                            st.session_state[konfirmasi_key] = False
                            st.rerun()

    elif menu == "👤 Profil":
        render_hero("Profil saya", "Perbarui informasi akun dan jaga keamanan password-mu.", "PENGATURAN AKUN")
        with st.container(border=True):
            st.subheader("Informasi pribadi")
            with st.form("form_edit_profil"):
                nama = st.text_input("Nama lengkap", value=pelanggan_login.nama)
                email = st.text_input("Email", value=pelanggan_login.email)
                no_hp = st.text_input("Nomor telepon", value=pelanggan_login.no_hp)
                simpan = st.form_submit_button("Simpan perubahan profil", type="primary", use_container_width=True)
            if simpan:
                ok, pesan = perbarui_profil(pelanggan_login.id_pelanggan, nama, email, no_hp)
                (st.success if ok else st.error)(pesan)
                if ok:
                    st.rerun()
        with st.container(border=True):
            st.subheader("Ubah password")
            with st.form("form_ubah_password"):
                lama = st.text_input("Password lama", type="password")
                baru = st.text_input("Password baru", type="password", help="Minimal 8 karakter.")
                konfirmasi = st.text_input("Konfirmasi password baru", type="password")
                ubah = st.form_submit_button("Perbarui password", use_container_width=True)
            if ubah:
                ok, pesan = ubah_password(pelanggan_login.id_pelanggan, lama, baru, konfirmasi)
                (st.success if ok else st.error)(pesan)

    st.markdown("<div class='footer-note'>NusaBus · Sistem Manajemen Transportasi Umum · Informasi jadwal bersifat sesuai data aplikasi.</div>", unsafe_allow_html=True)
