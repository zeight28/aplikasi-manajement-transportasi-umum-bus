
import streamlit as st
from datetime import date, timedelta
from sqlalchemy.orm import joinedload

from database.db import get_session
from models.bus_ekonomi import BusEkonomi
from models.bus_eksekutif import BusEksekutif
from models.jadwal import Jadwal
from models.kendaraan import Kendaraan
from views.ui_components import render_hero, bus_svg


def tampilkan_admin():

    st.sidebar.markdown("<div style='font-size:25px;font-weight:800'>🚌 NusaBus</div><div style='font-size:12px;opacity:.8'>Panel administrasi</div>", unsafe_allow_html=True)
    st.sidebar.write(f"Login sebagai: **{st.session_state.role}**")
    menu = st.sidebar.radio(
        "MENU ADMIN",
        ["🏠 Beranda Admin", "🚌 Data Kendaraan", "🗓️ Kelola Jadwal", "👥 Data Pelanggan", "🎟️ Pemesanan"],
        key="menu_admin"
    )
    menu_map = {
        "🏠 Beranda Admin": "Beranda Admin", "🚌 Data Kendaraan": "Data Kendaraan",
        "🗓️ Kelola Jadwal": "Kelola Jadwal", "👥 Data Pelanggan": "Data Pelanggan",
        "🎟️ Pemesanan": "Pemesanan"
    }
    menu = menu_map[menu]

    # HALAMAN BERANDA ADMIN
    if menu == "Beranda Admin":
        render_hero("Dashboard operasional", "Kelola armada, jadwal, pelanggan, dan pemesanan dari satu panel yang terorganisasi.", "NUSABUS · ADMIN PANEL")

        st.divider()
        st.subheader("Ringkasan Data")

        col1, col2, col3, col4 = st.columns(4)

        with col1:
            st.metric(
                label="Total Kendaraan",
                value=len(st.session_state.kendaraan)
            )

        with col2:
            st.metric(
                label="Total Jadwal",
                value=len(st.session_state.jadwal)
            )

        with col3:
            st.metric(
                label="Total Pelanggan",
                value=len(st.session_state.pelanggan)
            )

        with col4:
            st.metric(
                label="Total Pemesanan",
                value=len(st.session_state.pemesanan)
            )

        st.divider()
        st.subheader("Informasi Admin")

        st.info(
            "Gunakan menu di sebelah kiri untuk mengelola "
            "data sistem pemesanan tiket bus."
        )

    # HALAMAN DATA KENDARAAN
    elif menu == "Data Kendaraan":
        render_hero("Manajemen armada", "Pantau dan kelola kendaraan bus yang digunakan dalam layanan perjalanan.", "DATA KENDARAAN")

        st.divider()
        st.subheader("Tambah Kendaraan")
        st.caption("Tambahkan armada satu per satu melalui formulir, atau gunakan contoh armada DEMO untuk mengisi data awal dengan cepat.")

        if st.button(
            "⚡ Contoh Cepat · Tambahkan 5 Armada DEMO",
            key="contoh_cepat_kendaraan",
            use_container_width=True,
            type="primary"
        ):
            contoh_kendaraan = [
                ("DMO-BUS-001", "DEMO-001", "ekonomi", 40, 1500),
                ("DMO-BUS-002", "DEMO-002", "ekonomi", 45, 1600),
                ("DMO-BUS-003", "DEMO-003", "eksekutif", 32, 2200),
                ("DMO-BUS-004", "DEMO-004", "eksekutif", 30, 2500),
                ("DMO-BUS-005", "DEMO-005", "ekonomi", 40, 1700),
            ]

            db_demo = get_session()
            try:
                kendaraan_db = db_demo.query(Kendaraan).all()
                id_terpakai = {k.id_kendaraan.casefold() for k in kendaraan_db}
                plat_terpakai = {k.plat_nomor.casefold() for k in kendaraan_db}
                dibuat = 0
                dilewati = 0

                for id_bus, plat, jenis, kapasitas_demo, tarif_demo in contoh_kendaraan:
                    if id_bus.casefold() in id_terpakai or plat.casefold() in plat_terpakai:
                        dilewati += 1
                        continue

                    kelas_bus = BusEksekutif if jenis == "eksekutif" else BusEkonomi
                    db_demo.add(kelas_bus(
                        id_bus,
                        plat,
                        kapasitas_demo,
                        tarif_demo
                    ))
                    id_terpakai.add(id_bus.casefold())
                    plat_terpakai.add(plat.casefold())
                    dibuat += 1

                db_demo.commit()
                st.session_state.kendaraan = db_demo.query(Kendaraan).all()

                if dibuat:
                    st.success(
                        f"{dibuat} armada contoh berhasil ditambahkan. "
                        "Seluruh data bertanda DEMO dan bukan armada operasional nyata."
                    )
                else:
                    st.info("Semua armada contoh sudah tersedia. Tidak ada data duplikat yang ditambahkan.")

                if dilewati:
                    st.caption(f"{dilewati} data contoh dilewati karena ID atau plat nomornya sudah digunakan.")
                st.rerun()

            except Exception as e:
                db_demo.rollback()
                st.error(f"Gagal menambahkan contoh armada: {e}")
            finally:
                db_demo.close()

        st.info("Armada contoh menggunakan ID dan plat DEMO agar mudah dibedakan dari data kendaraan asli.")

        with st.form("form_tambah_kendaraan"):

            jenis_bus = st.selectbox(
                "Jenis Bus",
                ["Bus Ekonomi", "Bus Eksekutif"]
            )

            id_kendaraan = st.text_input("ID Kendaraan")
            plat_nomor = st.text_input("Plat Nomor")

            col1, col2 = st.columns(2)

            with col1:
                kapasitas = st.number_input(
                    "Kapasitas Penumpang",
                    min_value=1,
                    step=1
                )

            with col2:
                tarif_per_km = st.number_input(
                    "Tarif per KM (Rp)",
                    min_value=0,
                    step=1000
                )

            tombol_simpan = st.form_submit_button(
                "Simpan Kendaraan",
                use_container_width=True
            )

            if tombol_simpan:

                id_kendaraan = id_kendaraan.strip().upper()
                plat_nomor = plat_nomor.strip().upper()

                if not id_kendaraan or not plat_nomor:
                    st.warning(
                        "ID kendaraan dan plat nomor harus diisi."
                    )

                elif any(
                    k.id_kendaraan.lower() == id_kendaraan.lower()
                    or k.plat_nomor.lower() == plat_nomor.lower()
                    for k in st.session_state.kendaraan
                ):
                    st.error(
                        "ID kendaraan atau plat nomor sudah digunakan."
                    )

                else:
                    if jenis_bus == "Bus Ekonomi":
                        kendaraan_baru = BusEkonomi(
                            id_kendaraan,
                            plat_nomor,
                            kapasitas,
                            tarif_per_km
                        )
                    else:
                        kendaraan_baru = BusEksekutif(
                            id_kendaraan,
                            plat_nomor,
                            kapasitas,
                            tarif_per_km
                        )

                    db = get_session()

                    try:
                        db.add(kendaraan_baru)
                        db.commit()

                        st.session_state.kendaraan = db.query(
                            Kendaraan
                        ).all()

                        st.success(
                            "Kendaraan berhasil ditambahkan!"
                        )
                        st.rerun()

                    except Exception as e:
                        db.rollback()
                        st.error(
                            f"Gagal menyimpan kendaraan: {e}"
                        )

                    finally:
                        db.close()

        st.divider()
        st.subheader("Daftar Kendaraan")

        if not st.session_state.kendaraan:
            st.info("Belum ada data kendaraan.")

        else:
            st.write(
                f"Total kendaraan: {len(st.session_state.kendaraan)}"
            )

            for k in st.session_state.kendaraan:

                if isinstance(k, BusEksekutif):
                    jenis = "Bus Eksekutif"
                elif isinstance(k, BusEkonomi):
                    jenis = "Bus Ekonomi"
                else:
                    jenis = "Kendaraan"

                label_demo = " · DATA DEMO" if k.id_kendaraan.startswith("DMO-BUS-") else ""
                with st.expander(
                    f"{k.id_kendaraan} - {k.plat_nomor} ({jenis}){label_demo}"
                ):

                    st.markdown(bus_svg("eksekutif" if isinstance(k, BusEksekutif) else "ekonomi"), unsafe_allow_html=True)
                    st.text(k.get_info())

                    if isinstance(k, BusEksekutif):
                        st.write("**Fasilitas Bus Eksekutif:**")

                        for fasilitas in k.fasilitas:
                            st.write(f"✓ {fasilitas}")

                    st.divider()
                    st.write("**Simulasi Tarif Perjalanan**")

                    jarak = st.number_input(
                        "Jarak perjalanan (KM)",
                        min_value=1,
                        step=1,
                        key=f"jarak_{k.id_kendaraan}"
                    )

                    if st.button(
                        "Hitung Tarif",
                        key=f"hitung_{k.id_kendaraan}"
                    ):
                        total_tarif = k.hitung_tarif(jarak)

                        st.success(
                            f"Total tarif: Rp{total_tarif:,.0f}"
                        )

                    st.divider()

                    if st.button(
                        "Hapus Kendaraan",
                        key=f"hapus_{k.id_kendaraan}",
                        type="secondary"
                    ):
                        kendaraan_digunakan = any(
                            j.kendaraan
                            and j.kendaraan.id_kendaraan == k.id_kendaraan
                            for j in st.session_state.jadwal
                        )

                        if kendaraan_digunakan:
                            st.error(
                                "Kendaraan tidak bisa dihapus karena "
                                "masih digunakan dalam jadwal."
                            )

                        else:
                            db = get_session()

                            try:
                                kendaraan_db = db.query(
                                    Kendaraan
                                ).filter_by(
                                    id_kendaraan=k.id_kendaraan
                                ).first()

                                if kendaraan_db:
                                    db.delete(kendaraan_db)
                                    db.commit()

                                st.session_state.kendaraan = db.query(
                                    Kendaraan
                                ).all()

                                st.success(
                                    "Kendaraan berhasil dihapus."
                                )
                                st.rerun()

                            except Exception as e:
                                db.rollback()
                                st.error(
                                    f"Gagal menghapus kendaraan: {e}"
                                )

                            finally:
                                db.close()

    # HALAMAN KELOLA JADWAL
    elif menu == "Kelola Jadwal":

        db = get_session()

        try:
            st.session_state.jadwal = db.query(Jadwal).options(
                joinedload(Jadwal.kendaraan)
            ).all()

        finally:
            db.close()

        render_hero("Kelola jadwal bus", "Atur rute, jam keberangkatan, jarak perjalanan, dan kendaraan untuk setiap perjalanan.", "MANAJEMEN JADWAL")

        st.divider()
        st.subheader("Tambah Jadwal")

        if not st.session_state.kendaraan:
            st.warning(
                "Belum ada kendaraan. Tambahkan kendaraan terlebih dahulu."
            )

        else:
            st.info("Data jadwal simulasi dapat dibuat untuk kebutuhan demonstrasi. Pastikan label DEMO disampaikan saat presentasi.")
            if st.button("⚡ Contoh Cepat · Tambahkan 5 Trayek", use_container_width=True, type="primary"):
                contoh_rute = [
                    ("Pekalongan", "Semarang", 100.0, 0),
                    ("Pekalongan", "Jakarta", 350.0, 1),
                    ("Pekalongan", "Yogyakarta", 200.0, 2),
                    ("Semarang", "Solo", 110.0, 3),
                    ("Tegal", "Bandung", 260.0, 4),
                ]
                db_demo = get_session()
                try:
                    jadwal_db = db_demo.query(Jadwal).all()
                    nomor_demo = max((int(j.id_jadwal[3:]) for j in jadwal_db if j.id_jadwal.startswith("DMO") and j.id_jadwal[3:].isdigit()), default=0) + 1
                    dibuat = 0
                    for idx, (kota_asal, kota_tujuan, jarak, hari) in enumerate(contoh_rute):
                        ada = any(j.asal.lower() == kota_asal.lower() and j.tujuan.lower() == kota_tujuan.lower() for j in jadwal_db)
                        if ada:
                            continue
                        kendaraan = st.session_state.kendaraan[idx % len(st.session_state.kendaraan)]
                        db_demo.add(Jadwal(
                            id_jadwal=f"DMO{nomor_demo:03d}", asal=kota_asal, tujuan=kota_tujuan,
                            jam_berangkat=["07:00", "08:30", "09:00", "10:00", "19:00"][idx],
                            jarak_km=jarak, kendaraan=kendaraan,
                            tanggal_berangkat=(date.today() + timedelta(days=hari + 1)).isoformat()
                        ))
                        nomor_demo += 1
                        dibuat += 1
                    db_demo.commit()
                    st.session_state.jadwal = db_demo.query(Jadwal).options(joinedload(Jadwal.kendaraan)).all()
                    st.success(f"{dibuat} trayek simulasi berhasil ditambahkan. Data ini bukan jadwal operasional nyata.")
                    st.rerun()
                except Exception as exc:
                    db_demo.rollback()
                    st.error(f"Gagal membuat trayek simulasi: {exc}")
                finally:
                    db_demo.close()

            with st.form("form_tambah_jadwal"):

                kendaraan_dipilih = st.selectbox(
                    "Pilih Kendaraan",
                    st.session_state.kendaraan,
                    format_func=lambda k: (
                        f"{k.id_kendaraan} - {k.plat_nomor} "
                        f"({'Bus Eksekutif' if isinstance(k, BusEksekutif) else 'Bus Ekonomi'})"
                    )
                )

                col1, col2 = st.columns(2)

                with col1:
                    asal = st.text_input("Kota Asal")

                with col2:
                    tujuan = st.text_input("Kota Tujuan")

                jam = st.time_input("Jam Keberangkatan")

                jarak_km = st.number_input(
                    "Jarak Perjalanan (KM)",
                    min_value=0.1,
                    step=0.1,
                    format="%.1f"
                )

                tombol_simpan = st.form_submit_button(
                    "Simpan Jadwal",
                    use_container_width=True
                )

                if tombol_simpan:

                    if not asal.strip() or not tujuan.strip():
                        st.warning(
                            "Kota asal dan tujuan harus diisi."
                        )

                    elif (
                        asal.strip().lower()
                        == tujuan.strip().lower()
                    ):
                        st.error(
                            "Kota asal dan tujuan tidak boleh sama."
                        )

                    else:
                        nomor = max(
                            (
                                int(j.id_jadwal[3:])
                                for j in st.session_state.jadwal
                                if j.id_jadwal.startswith("JAD")
                                and j.id_jadwal[3:].isdigit()
                            ),
                            default=0
                        ) + 1

                        id_jadwal = f"JAD{nomor:03d}"

                        jadwal_baru = Jadwal(
                            id_jadwal=id_jadwal,
                            asal=asal.strip(),
                            tujuan=tujuan.strip(),
                            jam_berangkat=str(jam),
                            jarak_km=jarak_km,
                            kendaraan=kendaraan_dipilih,
                            # Tanggal jadwal manual ditetapkan otomatis untuk
                            # menjaga filter tanggal pelanggan tetap berfungsi.
                            tanggal_berangkat=(date.today() + timedelta(days=1)).isoformat()
                        )

                        if jadwal_baru.validasi_jadwal():

                            db = get_session()

                            try:
                                db.add(jadwal_baru)
                                db.commit()

                                st.session_state.jadwal = db.query(
                                    Jadwal
                                ).options(
                                    joinedload(Jadwal.kendaraan)
                                ).all()

                                st.success(
                                    "Jadwal berhasil ditambahkan!"
                                )
                                st.rerun()

                            except Exception as e:
                                db.rollback()
                                st.error(
                                    f"Gagal menyimpan jadwal: {e}"
                                )

                            finally:
                                db.close()

                        else:
                            st.error("Data jadwal tidak valid.")

        st.divider()
        st.subheader("Daftar Jadwal Bus")

        if not st.session_state.jadwal:
            st.info("Belum ada jadwal perjalanan.")

        else:
            st.write(
                f"Total jadwal: {len(st.session_state.jadwal)}"
            )

            for j in st.session_state.jadwal:

                label_demo = " · DATA DEMO" if j.id_jadwal.startswith("DMO") else ""
                with st.expander(
                    f"{j.id_jadwal}{label_demo} | {j.asal} → {j.tujuan}"
                ):

                    st.write(f"**Rute:** {j.asal} → {j.tujuan}")
                    st.write(f"**Jam Keberangkatan:** {j.jam_berangkat}")
                    st.write(f"**Jarak Perjalanan:** {j.jarak_km:,.1f} km")

                    if j.kendaraan:
                        st.write("**Informasi Kendaraan**")
                        st.text(j.kendaraan.get_info())

                        if isinstance(j.kendaraan, BusEksekutif):
                            st.write(
                                "**Fasilitas Bus Eksekutif:**"
                            )

                            for fasilitas in j.kendaraan.fasilitas:
                                st.write(f"✓ {fasilitas}")

                    st.divider()

                    if st.button(
                        "Hapus Jadwal",
                        key=f"hapus_jadwal_{j.id_jadwal}"
                    ):
                        db = get_session()

                        try:
                            jadwal_db = db.query(
                                Jadwal
                            ).filter_by(
                                id_jadwal=j.id_jadwal
                            ).first()

                            if jadwal_db:
                                db.delete(jadwal_db)
                                db.commit()

                            st.session_state.jadwal = db.query(
                                Jadwal
                            ).options(
                                joinedload(Jadwal.kendaraan)
                            ).all()

                            st.success(
                                "Jadwal berhasil dihapus."
                            )
                            st.rerun()

                        except Exception as e:
                            db.rollback()
                            st.error(
                                f"Gagal menghapus jadwal: {e}"
                            )

                        finally:
                            db.close()

    # HALAMAN DATA PELANGGAN
    elif menu == "Data Pelanggan":
        render_hero("Data pelanggan", "Lihat akun pelanggan yang terdaftar pada aplikasi.", "MANAJEMEN PELANGGAN")

        if not st.session_state.pelanggan:
            st.info("Belum ada data pelanggan.")

        else:
            for p in st.session_state.pelanggan:
                st.write(p.get_info())
                st.divider()

    # HALAMAN DATA PEMESANAN
    elif menu == "Pemesanan":
        render_hero("Data pemesanan", "Pantau detail perjalanan dan status pembayaran seluruh pelanggan.", "MONITOR TRANSAKSI")

        st.divider()

        if not st.session_state.pemesanan:
            st.info("Belum ada pemesanan tiket.")

        else:
            st.write(
                f"**Total Pemesanan: {len(st.session_state.pemesanan)}**"
            )

            for p in reversed(st.session_state.pemesanan):

                with st.expander(
                    f"{p.id_pemesanan} | {p.status}"
                ):

                    # Informasi pelanggan
                    st.subheader("Informasi Pelanggan")

                    if p.pelanggan:
                        st.write(
                            f"**Nama Pelanggan:** {p.pelanggan.nama}"
                        )
                        st.write(
                            f"**Email:** {p.pelanggan.email}"
                        )
                        st.write(
                            f"**Nomor HP:** {p.pelanggan.no_hp}"
                        )
                    else:
                        st.write(
                            "Data pelanggan tidak tersedia."
                        )

                    st.divider()

                    # Informasi perjalanan
                    st.subheader("Informasi Perjalanan")

                    if p.jadwal:
                        st.write(
                            f"**Rute:** {p.jadwal.asal} → "
                            f"{p.jadwal.tujuan}"
                        )

                        st.write(
                            f"**Jam Keberangkatan:** "
                            f"{p.jadwal.jam_berangkat}"
                        )

                        if p.jadwal.kendaraan:
                            kendaraan = p.jadwal.kendaraan

                            jenis_bus = (
                                "Bus Eksekutif"
                                if isinstance(kendaraan, BusEksekutif)
                                else "Bus Ekonomi"
                            )

                            st.write(f"**Jenis Bus:** {jenis_bus}")
                            st.write(
                                f"**Plat Nomor:** {kendaraan.plat_nomor}"
                            )

                    else:
                        st.write(
                            "Data jadwal tidak tersedia."
                        )

                    st.divider()

                    # Informasi pembayaran
                    st.subheader("Detail Pemesanan")

                    st.write(
                        f"**Tanggal Pesan:** {p.tanggal_pesan}"
                    )
                    st.write(
                        f"**Jumlah Tiket:** {p.jumlah_kursi}"
                    )
                    st.write(
                        f"**Total Harga:** Rp{p.total_harga:,.0f}"
                    )
                    st.write(f"**Status:** {p.status}")
                    if p.metode_pembayaran:
                        st.write(f"**Metode Pembayaran:** {p.metode_pembayaran}")
                    if p.referensi_pembayaran:
                        st.write(f"**Referensi Pembayaran:** {p.referensi_pembayaran}")
                    if p.waktu_verifikasi:
                        st.write(f"**Waktu Verifikasi:** {p.waktu_verifikasi}")
