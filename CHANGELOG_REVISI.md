# Catatan Revisi NusaBus

## Perubahan antarmuka
- Menambahkan tema navy, biru muda, putih, dan soft teal.
- Menambahkan hero banner, ilustrasi bus SVG, ilustrasi terminal/loket, ikon navigasi, dan animasi bus ringan.
- Merapikan halaman login/registrasi, dashboard pelanggan, dashboard admin, kartu jadwal, dan kartu pesanan.
- Menambahkan layout responsif melalui CSS dan perilaku kolom Streamlit.

## Fitur pelanggan
- Menambahkan menu Profil untuk mengubah nama, email, dan nomor telepon.
- Menambahkan ubah password dengan pemeriksaan password lama, panjang minimal, dan konfirmasi.
- Password pelanggan baru disimpan menggunakan PBKDF2-HMAC-SHA256 dengan salt acak.
- Password lama yang masih berupa teks biasa tetap dapat digunakan; setelah login berhasil, password tersebut otomatis di-hash.
- Menambahkan filter pencarian berdasarkan kota asal, tujuan, dan tanggal keberangkatan.

## Jadwal dan armada
- Menambahkan kolom opsional `tanggal_berangkat` pada jadwal.
- Admin dapat menambahkan tanggal pada jadwal baru.
- Menambahkan tombol pembuatan lima trayek simulasi: Pekalongan–Semarang, Pekalongan–Jakarta, Pekalongan–Yogyakarta, Semarang–Solo, dan Tegal–Bandung.
- ID jadwal simulasi menggunakan awalan `DMO` dan ditandai sebagai data simulasi di antarmuka.
- Menampilkan ilustrasi bus, kelas, ID armada, plat nomor, harga, fasilitas, jarak, dan ketersediaan kursi.

## Pembayaran
- Tombol memulai pembayaran tidak lagi langsung mengubah status menjadi `Dibayar`.
- Status baru menjadi `Menunggu Pembayaran` setelah pelanggan memilih metode pembayaran.
- Menambahkan metadata metode, referensi, waktu mulai, dan waktu verifikasi pembayaran.
- QRIS diberi label DEMO dan tidak menampilkan QR palsu yang bisa disangka dapat menerima uang sungguhan.
- Tombol `Periksa Pembayaran · SIMULASI DEMO` hanya melakukan konfirmasi simulasi lokal.
- Status berubah menjadi `Dibayar` setelah konfirmasi simulasi, kemudian e-tiket/bukti pembayaran ditampilkan.

## Database dan kompatibilitas
- Tabel dan data lama tidak dihapus.
- `create_tables()` menambahkan kolom baru secara additive jika belum tersedia.
- Database `bus.db` lokal tidak disertakan dalam paket revisi. Pertahankan file database lama saat menyalin kode.

## File utama yang berubah
- `app.py`
- `controllers/auth_controller.py`
- `database/db.py`
- `models/jadwal.py`
- `models/pemesanan_tiket.py`
- `views/auth_view.py`
- `views/admin_view.py`
- `views/pelanggan_view.py`
- `views/ui_components.py` (baru)
- `README.md`
