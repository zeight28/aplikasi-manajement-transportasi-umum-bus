import streamlit as st
from datetime import datetime

from models.bus_ekonomi import BusEkonomi
from models.bus_eksekutif import BusEksekutif
from models.pemesanan_tiket import PemesananTiket
from sqlalchemy.orm import joinedload
from models.jadwal import Jadwal
from database import SessionLocal

def muat_pemesanan():
    db = SessionLocal()

    try:
        return db.query(PemesananTiket).options(
            joinedload(PemesananTiket.pelanggan),
            joinedload(PemesananTiket.jadwal).joinedload(Jadwal.kendaraan)
        ).all()

    finally:
        db.close()


def ubah_status_pemesanan(id_pemesanan, status):
    db = SessionLocal()

    try:
        pemesanan = db.query(PemesananTiket).filter_by(
            id_pemesanan=id_pemesanan
        ).first()

        if not pemesanan:
            return False

        pemesanan.status = status
        db.commit()

        return True

    except Exception:
        db.rollback()
        raise

    finally:
        db.close()

def tampilkan_pelanggan():

    st.sidebar.title("🚌 Menu")
    st.sidebar.write(
        f"Login sebagai: **{st.session_state.role}**"
    )

    menu = st.sidebar.radio(
        "Navigasi Pelanggan",
        [
            "Beranda",
            "Cari Perjalanan",
            "Jadwal Bus",
            "Pemesanan Tiket",
            "Riwayat Pemesanan"
        ]
    )

    pelanggan_login = next(
        (
            p for p in st.session_state.pelanggan
            if p.id_pelanggan == st.session_state.id_pelanggan
        ),
        None
    )
    
    if menu == "Beranda":
        st.title("Beranda Pelanggan")
        st.write(f"Selamat datang, {pelanggan_login.nama}!")


    elif menu == "Cari Perjalanan":
        st.title("Cari Perjalanan")
        st.write("Temukan perjalanan bus berdasarkan kota asal dan tujuan.")

        st.divider()

        with st.form("form_cari_perjalanan"):
            col1, col2 = st.columns(2)

            with col1:
                asal = st.text_input(
                    "Kota Asal",
                    placeholder="Contoh: Pekalongan"
                )

            with col2:
                tujuan = st.text_input(
                    "Kota Tujuan",
                    placeholder="Contoh: Semarang"
                )

            tombol_cari = st.form_submit_button(
                "Cari Perjalanan",
                use_container_width=True
            )

        if tombol_cari:
            if not asal.strip() and not tujuan.strip():
                st.warning("Masukkan minimal kota asal atau kota tujuan.")

            else:
                hasil = [
                    j for j in st.session_state.jadwal
                    if (
                        not asal.strip()
                        or asal.strip().lower() in j.asal.lower()
                    )
                    and (
                        not tujuan.strip()
                        or tujuan.strip().lower() in j.tujuan.lower()
                    )
                ]

                if not hasil:
                    st.warning("Jadwal perjalanan tidak ditemukan.")

                else:
                    st.success(
                        f"Ditemukan {len(hasil)} jadwal perjalanan."
                    )

                    for j in hasil:
                        kendaraan = j.kendaraan

                        pemesanan_aktif = [
                            p for p in st.session_state.pemesanan
                            if p.jadwal
                            and p.jadwal.id_jadwal == j.id_jadwal
                            and p.status != "Dibatalkan"
                        ]

                        jumlah_terpesan = sum(
                            p.jumlah_kursi for p in pemesanan_aktif
                        )

                        sisa_kursi = (
                            kendaraan.kapasitas - jumlah_terpesan
                        )

                        harga = kendaraan.hitung_tarif(j.jarak_km)

                        jenis_bus = (
                            "Bus Eksekutif"
                            if isinstance(kendaraan, BusEksekutif)
                            else "Bus Ekonomi"
                        )

                        with st.container(border=True):
                            st.subheader(f"{j.asal} → {j.tujuan}")

                            col1, col2 = st.columns(2)

                            with col1:
                                st.write(f"**ID Jadwal:** {j.id_jadwal}")
                                st.write(f"**Jam Berangkat:** {j.jam_berangkat}")
                                st.write(f"**Jenis Bus:** {jenis_bus}")

                            with col2:
                                st.write(f"**Jarak:** {j.jarak_km:,.1f} KM")
                                st.write(f"**Sisa Kursi:** {sisa_kursi} kursi")
                                st.write(f"**Harga Tiket:** Rp{harga:,.0f}")

                            if sisa_kursi > 0:
                                st.success("Jadwal tersedia.")
                            else:
                                st.warning("Bus sudah penuh.")

                    st.info(
                        "Untuk memesan tiket, buka menu Pemesanan Tiket."
                    )

    elif menu == "Jadwal Bus":
        st.title("Jadwal Bus")
        st.write("Daftar jadwal perjalanan bus yang tersedia.")

        st.divider()

        if not st.session_state.jadwal:
            st.info("Belum ada jadwal perjalanan tersedia.")

        else:
            st.write(
                f"**Total Jadwal: {len(st.session_state.jadwal)}**"
            )

            for j in st.session_state.jadwal:

                kendaraan = j.kendaraan

                # Menghitung tiket yang sudah dipesan
                pemesanan_aktif = [
                    p for p in st.session_state.pemesanan
                    if p.jadwal
                    and p.jadwal.id_jadwal == j.id_jadwal
                    and p.status != "Dibatalkan"
                ]

                jumlah_terpesan = sum(
                    p.jumlah_kursi for p in pemesanan_aktif
                )

                kapasitas = kendaraan.kapasitas
                sisa_kursi = kapasitas - jumlah_terpesan

                harga = kendaraan.hitung_tarif(j.jarak_km)

                jenis_bus = (
                    "Bus Eksekutif"
                    if isinstance(kendaraan, BusEksekutif)
                    else "Bus Ekonomi"
                )

                with st.expander(
                    f"{j.asal} → {j.tujuan} | {j.jam_berangkat}"
                ):

                    st.subheader("Informasi Perjalanan")

                    st.write(f"**ID Jadwal:** {j.id_jadwal}")
                    st.write(f"**Kota Asal:** {j.asal}")
                    st.write(f"**Kota Tujuan:** {j.tujuan}")
                    st.write(f"**Jam Berangkat:** {j.jam_berangkat}")
                    st.write(f"**Jarak:** {j.jarak_km} KM")

                    st.divider()

                    st.subheader("Informasi Bus")

                    st.write(f"**Jenis Bus:** {jenis_bus}")
                    st.write(f"**Plat Nomor:** {kendaraan.plat_nomor}")
                    st.write(f"**Kapasitas:** {kapasitas} kursi")
                    st.write(f"**Sisa Kursi:** {sisa_kursi} kursi")

                    if isinstance(kendaraan, BusEksekutif):
                        st.write("**Fasilitas:**")

                        for fasilitas in kendaraan.fasilitas:
                            st.write(f"✓ {fasilitas}")

                    st.divider()

                    st.write(f"**Harga per Tiket:** Rp{harga:,.0f}")

                    if sisa_kursi > 0:
                        st.success("Jadwal tersedia untuk dipesan.")
                    else:
                        st.warning("Kapasitas bus sudah penuh.")

    elif menu == "Pemesanan Tiket":
        st.title("Pemesanan Tiket")

        if not st.session_state.jadwal:
            st.info("Belum ada jadwal perjalanan.")
        else:
            jadwal_dipilih = st.selectbox(
                "Pilih Jadwal Perjalanan",
                st.session_state.jadwal,
                format_func=lambda j: (
                    f"{j.id_jadwal} | {j.asal} → {j.tujuan} "
                    f"| {j.jam_berangkat}"
                )
            )

            kendaraan = jadwal_dipilih.kendaraan
            kapasitas = kendaraan.kapasitas

            # Menghitung jumlah tiket yang sudah dipesan
            pemesanan_aktif = [
                p for p in st.session_state.pemesanan
                if p.jadwal
                and p.jadwal.id_jadwal == jadwal_dipilih.id_jadwal
                and p.status != "Dibatalkan"
            ]

            jumlah_terpesan = sum(
                p.jumlah_kursi for p in pemesanan_aktif
            )

            sisa_kursi = kapasitas - jumlah_terpesan

            st.divider()
            st.subheader("Informasi Perjalanan")

            st.write(
                f"**Rute:** {jadwal_dipilih.asal} → "
                f"{jadwal_dipilih.tujuan}"
            )
            st.write(f"**Jam:** {jadwal_dipilih.jam_berangkat}")

            jenis_bus = (
                "Bus Eksekutif"
                if isinstance(kendaraan, BusEksekutif)
                else "Bus Ekonomi"
            )

            st.write(f"**Jenis Bus:** {jenis_bus}")
            st.write(f"**Kapasitas:** {kapasitas} kursi")
            st.write(f"**Sisa Kursi:** {sisa_kursi} kursi")

            st.divider()
            st.subheader("Jumlah Tiket")

            jumlah_pesan = 0

            if sisa_kursi > 0:
                jumlah_pesan = st.number_input(
                    "Jumlah Tiket",
                    min_value=1,
                    max_value=sisa_kursi,
                    value=1,
                    step=1,
                    key=f"jumlah_tiket_{jadwal_dipilih.id_jadwal}"
                )
            else:
                st.warning(
                    "Semua kursi pada jadwal ini sudah dipesan."
                )

            # Menghitung harga
            harga_satuan = kendaraan.hitung_tarif(
                jadwal_dipilih.jarak_km
            )

            total_harga = harga_satuan * jumlah_pesan

            st.divider()
            st.subheader("Ringkasan Pemesanan")

            st.write(f"**Harga per Tiket:** Rp{harga_satuan:,.0f}")
            st.write(f"**Jumlah Tiket:** {jumlah_pesan}")
            st.write(f"**Total Harga:** Rp{total_harga:,.0f}")

            # Proses pemesanan
            if st.button("Pesan Tiket", use_container_width=True):

                if jumlah_pesan <= 0:
                    st.warning("Silakan pilih jumlah tiket.")

                elif jumlah_terpesan + jumlah_pesan > kapasitas:
                    st.error("Kapasitas bus tidak mencukupi.")

                else:

                    pemesanan_baru = PemesananTiket(
                        id_pemesanan=(
                            f"PSN{max(
                                (
                                    int(p.id_pemesanan[3:])
                                    for p in st.session_state.pemesanan
                                    if p.id_pemesanan.startswith("PSN")
                                    and p.id_pemesanan[3:].isdigit()
                                ),
                                default=0
                            ) + 1:03d}"
                        ),
                        tanggal_pesan=datetime.now().strftime(
                            "%Y-%m-%d %H:%M"
                        ),
                        jumlah_kursi=jumlah_pesan,
                        daftar_kursi=[],
                        total_harga=total_harga,
                        status="Dipesan",
                        pelanggan=pelanggan_login,
                        jadwal=jadwal_dipilih
                    )

                    db = SessionLocal()

                    try:
                        db.add(pemesanan_baru)
                        db.commit()

                        st.session_state.pemesanan = muat_pemesanan()

                        st.success("Pemesanan tiket berhasil!")
                        st.rerun()

                    except Exception as e:
                        db.rollback()
                        st.error(f"Gagal menyimpan pemesanan: {e}")

                    finally:
                        db.close()

    elif menu == "Riwayat Pemesanan":
        st.title("Riwayat Pemesanan")
        st.write("Daftar tiket yang pernah kamu pesan.")

        # Mengambil pemesanan milik pelanggan yang sedang login
        riwayat = [
            p for p in st.session_state.pemesanan
            if p.pelanggan is not None
            and p.pelanggan.id_pelanggan == st.session_state.id_pelanggan
        ]

        if not riwayat:
            st.info("Kamu belum memiliki riwayat pemesanan.")

        else:
            st.write(f"Total pemesanan: {len(riwayat)}")

            for p in reversed(riwayat):
                with st.expander(
                    f"{p.id_pemesanan} | {p.status}"
                ):
                    st.write(f"**Tanggal Pemesanan:** {p.tanggal_pesan}")

                    if p.jadwal:
                        st.write(
                            f"**Rute:** {p.jadwal.asal} → "
                            f"{p.jadwal.tujuan}"
                        )
                        st.write(
                            f"**Jam Keberangkatan:** "
                            f"{p.jadwal.jam_berangkat}"
                        )

                        kendaraan = p.jadwal.kendaraan

                        jenis_bus = (
                            "Bus Eksekutif"
                            if isinstance(kendaraan, BusEksekutif)
                            else "Bus Ekonomi"
                        )

                        st.write(f"**Jenis Bus:** {jenis_bus}")

                    st.write(f"**Jumlah Tiket:** {p.jumlah_kursi}")
                    st.write(f"**Total Harga:** Rp{p.total_harga:,.0f}")
                    st.write(f"**Status:** {p.status}")
                    
                    if p.status == "Dipesan":
                        st.divider()
                        st.subheader("Pembayaran")

                        metode = st.selectbox(
                            "Pilih Metode Pembayaran",
                            [
                                "Transfer Bank",
                                "QRIS",
                                "Tunai"
                            ],
                            key=f"metode_{p.id_pemesanan}"
                        )

                        if st.button(
                            "Bayar Sekarang",
                            key=f"bayar_{p.id_pemesanan}",
                            use_container_width=True
                        ):
                            try:
                                berhasil = ubah_status_pemesanan(
                                    p.id_pemesanan,
                                    "Dibayar"
                                )

                                if berhasil:
                                    st.session_state.pemesanan = muat_pemesanan()
                                    st.success(
                                        f"Pembayaran melalui {metode} berhasil!"
                                    )
                                    st.rerun()
                                else:
                                    st.error("Data pemesanan tidak ditemukan.")

                            except Exception as e:
                                st.error(f"Gagal memperbarui pembayaran: {e}")

                        st.divider()

                        if st.button(
                            "Batalkan Pemesanan",
                            key=f"batal_{p.id_pemesanan}",
                            type="secondary",
                            use_container_width=True
                        ):
                            try:
                                berhasil = ubah_status_pemesanan(
                                    p.id_pemesanan,
                                    "Dibatalkan"
                                )

                                if berhasil:
                                    st.session_state.pemesanan = muat_pemesanan()
                                    st.success("Pemesanan berhasil dibatalkan.")
                                    st.rerun()
                                else:
                                    st.error("Data pemesanan tidak ditemukan.")

                            except Exception as e:
                                st.error(f"Gagal membatalkan pemesanan: {e}")


                    elif p.status == "Dibayar":
                        st.success("Pembayaran telah berhasil.")

                        st.divider()
                        st.subheader("🎫 E-Tiket Digital")

                        with st.container(border=True):
                            st.markdown(
                                f"## {p.id_pemesanan}"
                            )

                            st.caption("KODE PEMESANAN")

                            st.divider()

                            col1, col2 = st.columns(2)

                            with col1:
                                st.caption("NAMA PENUMPANG")
                                st.write(
                                    f"**{p.pelanggan.nama}**"
                                )

                                st.caption("KOTA ASAL")
                                st.write(
                                    f"**{p.jadwal.asal}**"
                                )

                                st.caption("JAM KEBERANGKATAN")
                                st.write(
                                    f"**{p.jadwal.jam_berangkat}**"
                                )

                            with col2:
                                st.caption("KOTA TUJUAN")
                                st.write(
                                    f"**{p.jadwal.tujuan}**"
                                )

                                st.caption("JUMLAH TIKET")
                                st.write(
                                    f"**{p.jumlah_kursi} Tiket**"
                                )

                                st.caption("TANGGAL PEMESANAN")
                                st.write(
                                    f"**{p.tanggal_pesan}**"
                                )

                            st.divider()

                            st.write(
                                f"**Total Pembayaran:** "
                                f"Rp{p.total_harga:,.0f}"
                            )

                            st.success("STATUS: LUNAS")

                            if p.jadwal.kendaraan:
                                st.write(
                                    f"**Plat Nomor Bus:** "
                                    f"{p.jadwal.kendaraan.plat_nomor}"
                                )

                            st.caption(
                                "Tunjukkan kode pemesanan ini "
                                "kepada petugas saat keberangkatan."
                            )

                    elif p.status == "Dibatalkan":
                        st.error("Pemesanan ini telah dibatalkan.")