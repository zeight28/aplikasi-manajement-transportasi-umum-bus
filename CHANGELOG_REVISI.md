# Catatan Revisi NusaBus

## Perubahan antarmuka
- Menambahkan tema navy, biru muda, putih, dan soft teal.
- Menambahkan hero banner, ilustrasi bus SVG, ilustrasi terminal/loket, ikon navigasi, dan animasi bus ringan.
- Merapikan halaman login/registrasi, dashboard pelanggan, dashboard admin, kartu jadwal, dan kartu pesanan.
- Menambahkan tombol pintasan Cari Tiket dan Lihat Jadwal di dashboard pelanggan.
- Menyelaraskan tema Streamlit bawaan dengan palet navy, biru muda, putih, dan abu-biru.
- Menata ulang hero banner dengan grid dua kolom agar ilustrasi bus tidak menimpa judul atau keterangan; animasi otomatis dinonaktifkan jika perangkat meminta reduced motion.
- Menambahkan layout responsif melalui CSS dan perilaku kolom Streamlit.

## Fitur pelanggan
- Menambahkan menu Profil untuk mengubah nama, email, dan nomor telepon.
- Menambahkan ubah password dengan pemeriksaan password lama, panjang minimal, dan konfirmasi.
- Password pelanggan baru disimpan menggunakan PBKDF2-HMAC-SHA256 dengan salt acak.
- Password lama yang masih berupa teks biasa tetap dapat digunakan; setelah login berhasil, password tersebut otomatis di-hash.
- Menambahkan filter pencarian berdasarkan kota asal, tujuan, dan tanggal keberangkatan.

## Jadwal dan armada
- Menambahkan kolom opsional `tanggal_berangkat` pada jadwal.
- Form dan detail daftar jadwal pada panel admin tidak lagi menampilkan input/informasi tanggal keberangkatan. Tanggal untuk jadwal manual diatur otomatis ke hari berikutnya agar fitur filter tanggal pelanggan tetap dapat digunakan.
- Menambahkan tombol pembuatan lima trayek simulasi: Pekalongan–Semarang, Pekalongan–Jakarta, Pekalongan–Yogyakarta, Semarang–Solo, dan Tegal–Bandung.
- ID jadwal simulasi menggunakan awalan `DMO` dan ditandai sebagai data simulasi di antarmuka.
- Menampilkan ilustrasi bus, kelas, ID armada, plat nomor, harga, fasilitas, jarak, dan ketersediaan kursi.

## Pembayaran
- Tombol memulai pembayaran tidak lagi langsung mengubah status menjadi `Dibayar`.
- Status baru menjadi `Menunggu Pembayaran` setelah pelanggan memilih metode pembayaran.
- Menambahkan metadata metode, referensi, waktu mulai, dan waktu verifikasi pembayaran.
- QRIS diberi label DEMO dan tidak menampilkan QR palsu yang bisa disangka dapat menerima uang sungguhan; tampilan QRIS hanya placeholder informasi.
- Tombol `Periksa Pembayaran` membuka tahap konfirmasi kedua; status hanya berubah setelah pengguna menekan `Konfirmasi Berhasil · DEMO`.
- Setelah konfirmasi, aplikasi langsung menampilkan halaman Pesanan agar e-tiket dan bukti simulasi dapat dilihat.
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
- `views/ui_components.py`
- `README.md`
