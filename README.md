# 🚌 Sistem Informasi Pemesanan Tiket Bus Online

Proyek ini merupakan pengembangan aplikasi **Sistem Informasi Pemesanan Tiket Bus Online** menggunakan bahasa pemrograman Python dan framework Streamlit. Proyek dibuat sebagai bagian dari tugas perkuliahan untuk menerapkan konsep Pemrograman Berorientasi Objek (PBO).

## 1. Deskripsi Proyek

Sistem Informasi Pemesanan Tiket Bus Online merupakan aplikasi yang dirancang untuk mempermudah pelanggan dalam mencari perjalanan bus, melakukan pemesanan tiket, melakukan simulasi pembayaran, serta melihat riwayat pemesanan.

Sistem memiliki dua aktor utama, yaitu **Pelanggan** dan **Admin**.

Pelanggan dapat melakukan registrasi, login, memperbarui profil dan password, mencari jadwal perjalanan berdasarkan kota dan tanggal, memesan tiket, melakukan simulasi pembayaran, melihat riwayat pemesanan, dan mengakses e-tiket.

Admin bertugas mengelola data kendaraan dan jadwal perjalanan, membuat contoh cepat trayek simulasi, serta memantau data pelanggan dan pemesanan tiket. Tanggal pada jadwal manual ditetapkan otomatis ke hari berikutnya; admin tidak perlu mengisi kolom tanggal.

Aplikasi menggunakan database SQLite dengan SQLAlchemy sebagai ORM (Object Relational Mapper) untuk mengelola penyimpanan data.

## 2. Tujuan Proyek

1. Membuat aplikasi pemesanan tiket bus secara online.
2. Menerapkan konsep Object-Oriented Programming (OOP) menggunakan Python.
3. Mempermudah pelanggan dalam mencari perjalanan dan memesan tiket.
4. Membantu admin mengelola data operasional bus.
5. Menerapkan database untuk menyimpan data aplikasi.
6. Mengembangkan sistem dengan struktur MVC agar lebih terorganisasi dan mudah dikembangkan.

## 3. Teknologi yang Digunakan

| Teknologi | Kegunaan |
|---|---|
| Python | Bahasa pemrograman utama |
| Streamlit | Framework antarmuka aplikasi |
| SQLAlchemy | ORM untuk mengelola database |
| SQLite | Database penyimpanan data |
| Git | Version control |
| GitHub | Penyimpanan repository |
| Unittest | Pengujian program |
| Mermaid | Dokumentasi diagram |

## 4. Aktor Sistem

### Pelanggan

- Melakukan registrasi akun.
- Melakukan login dan logout.
- Mengubah nama, email, nomor telepon, dan password.
- Mencari perjalanan bus berdasarkan kota asal, tujuan, dan tanggal.
- Melihat informasi rute dan jadwal keberangkatan.
- Melakukan pemesanan tiket.
- Melihat total biaya pemesanan.
- Melakukan simulasi pembayaran dengan status Menunggu Pembayaran.
- Memeriksa pembayaran dalam mode DEMO, lalu melakukan konfirmasi kedua sebelum status menjadi Dibayar.
- Melihat riwayat pemesanan dan bukti pembayaran/e-tiket.
- Melihat tiket setelah pembayaran berhasil.
- Membatalkan pemesanan.

### Admin

- Melakukan login sebagai admin.
- Melihat dashboard admin.
- Mengelola data kendaraan.
- Menambahkan dan menghapus kendaraan.
- Mengelola jadwal perjalanan.
- Menambahkan, mengubah, dan menghapus jadwal.
- Melihat data pelanggan.
- Memantau data pemesanan pelanggan.

## 5. Kebutuhan Fungsional

| Kode | Kebutuhan Fungsional |
|---|---|
| FR-01 | Sistem menyediakan fitur registrasi pelanggan. |
| FR-02 | Sistem menyediakan fitur login dan logout. |
| FR-03 | Pelanggan dapat mencari perjalanan bus. |
| FR-04 | Pelanggan dapat melihat informasi rute dan jadwal keberangkatan. |
| FR-05 | Pelanggan dapat melakukan pemesanan tiket. |
| FR-06 | Sistem dapat menghitung total biaya pemesanan berdasarkan tarif dan jarak perjalanan. |
| FR-07 | Sistem dapat menyimpan data pemesanan pelanggan. |
| FR-08 | Sistem menyediakan simulasi pembayaran. |
| FR-09 | Sistem dapat mengubah status pemesanan setelah pembayaran berhasil. |
| FR-10 | Sistem dapat menampilkan tiket berdasarkan pemesanan yang berhasil dibayar. |
| FR-11 | Pelanggan dapat melihat riwayat pemesanan. |
| FR-12 | Pelanggan dapat membatalkan pemesanan. |
| FR-13 | Admin dapat mengelola data kendaraan. |
| FR-14 | Admin dapat mengelola jadwal perjalanan. |
| FR-15 | Admin dapat melihat data pelanggan dan memantau pemesanan. |

## 6. Kebutuhan Nonfungsional

1. **Kemudahan Penggunaan:** Antarmuka aplikasi dibuat menggunakan Streamlit agar mudah dipahami dan digunakan.
2. **Keamanan:** Sistem menyediakan autentikasi untuk membedakan hak akses pelanggan dan admin.
3. **Keandalan:** Sistem menggunakan penanganan kesalahan agar proses pengelolaan data dan pemesanan dapat berjalan dengan baik.
4. **Pemeliharaan:** Struktur program menggunakan pendekatan MVC dan konsep OOP agar lebih mudah dikembangkan.
5. **Penyimpanan Data:** Sistem menggunakan SQLite dan SQLAlchemy untuk menyimpan serta mengelola data aplikasi.
6. **Kinerja:** Sistem dirancang agar dapat menampilkan informasi perjalanan dan pemesanan dengan baik.

## 7. Batasan Sistem

1. Sistem berfokus pada pemesanan tiket bus antarkota.
2. Sistem memiliki dua aktor utama, yaitu Pelanggan dan Admin.
3. Pembayaran hanya berupa simulasi dan bukan transaksi keuangan sungguhan. QRIS yang ditampilkan hanya berupa placeholder informasi DEMO, bukan kode QR pembayaran, sehingga tidak dapat dipindai atau menerima pembayaran.
4. Tiket ditampilkan berdasarkan pemesanan yang telah berhasil dibayar.
5. Data aplikasi disimpan menggunakan database SQLite.
6. Pengelolaan data dilakukan sesuai fungsi dan hak akses masing-masing aktor.
7. Sistem belum menyediakan integrasi dengan layanan pembayaran eksternal.

## 8. Class Diagram

Class diagram berikut menggambarkan struktur class, atribut, method, inheritance, dan hubungan antarclass pada sistem pemesanan tiket bus.

```mermaid
classDiagram
    Kendaraan "1" --> "0..*" Jadwal : digunakan oleh
    Pelanggan "1" --> "0..*" PemesananTiket : memiliki
    Jadwal "1" --> "0..*" PemesananTiket : dipesan melalui

    BusEkonomi --|> Kendaraan
    BusEksekutif --|> Kendaraan

    class Kendaraan {
        -id_kendaraan: str
        -plat_nomor: str
        -kapasitas: int
        -tarif_per_km: float
        -jenis: str
        +get_info(): str
        +hitung_tarif(jarak): float
        +cek_kapasitas(jumlah): bool
    }

    class BusEkonomi {
        +hitung_tarif(jarak): float
    }

    class BusEksekutif {
        +fasilitas: list
    }

    class Jadwal {
        -id_jadwal: str
        -asal: str
        -tujuan: str
        -jam_berangkat: str
        -jarak_km: float
        -kendaraan_id: str
        +get_info(): str
        +validasi_jadwal(): bool
    }

    class Pelanggan {
        -id_pelanggan: str
        -nama: str
        -email: str
        -no_hp: str
        -password: str
        +get_info(): str
    }

    class PemesananTiket {
        -id_pemesanan: str
        -tanggal_pesan: str
        -jumlah_kursi: int
        -daftar_kursi: list
        -total_harga: float
        -status: str
        -pelanggan_id: str
        -jadwal_id: str
        +pilih_kursi(nomor): void
        +hitung_total(): float
        +batalkan(): void
        +cetak_tiket(): str
    }
```

## 9. Struktur Repository

Struktur repository menggunakan pemisahan folder berdasarkan tanggung jawab masing-masing bagian aplikasi.

```text
aplikasi-manajement-transportasi-umum-bus/
│
├── app.py
├── requirements.txt
├── README.md
├── .gitignore
│
├── database/
│   ├── __init__.py
│   └── db.py
│
├── models/
│   ├── __init__.py
│   ├── jadwal.py
│   ├── kendaraan.py
│   ├── bus_ekonomi.py
│   ├── bus_eksekutif.py
│   ├── pelanggan.py
│   └── pemesanan_tiket.py
│
├── controllers/
│   └── auth_controller.py
│
├── views/
│   ├── auth_view.py
│   ├── admin_view.py
│   ├── pelanggan_view.py
│   └── ui_components.py
│
├── exceptions/
│   ├── __init__.py
│   └── exceptions.py
│
└── tests/
    ├── test_jadwal.py
    ├── test_kendaraan.py
    ├── test_bus_ekonomi.py
    ├── test_bus_eksekutif.py
    ├── test_pelanggan.py
    ├── test_pemesanan_tiket.py
    └── test_exceptions.py
```

**Keterangan struktur folder:**

- `app.py`: File utama untuk menjalankan aplikasi.
- `database/`: Mengatur koneksi database dan pembuatan tabel.
- `models/`: Menyimpan class dan model data aplikasi.
- `controllers/`: Mengelola proses autentikasi, profil, dan keamanan password.
- `views/`: Menampilkan antarmuka pelanggan, admin, autentikasi, serta komponen UI bersama.
- `exceptions/`: Menyimpan custom exception.
- `tests/`: Menyimpan file pengujian setiap class.

Database `bus.db` dibuat secara otomatis ketika aplikasi dijalankan pertama kali dan tidak disertakan dalam repository. Pada database lama, aplikasi menambahkan kolom tanggal keberangkatan dan metadata pembayaran secara additive tanpa menghapus tabel atau data lama. Password pelanggan lama yang masih berupa teks biasa akan di-hash otomatis setelah login berhasil; password baru disimpan menggunakan PBKDF2-HMAC-SHA256.

## 10. Cara Menjalankan Aplikasi

### 1. Clone Repository

```bash
git clone https://github.com/zeight28/aplikasi-manajement-transportasi-umum-bus.git
```

### 2. Masuk ke Folder Proyek

```bash
cd aplikasi-manajement-transportasi-umum-bus
```

### 3. Install Dependency

```bash
py -m pip install -r requirements.txt
```

### 4. Jalankan Aplikasi

```bash
py -m streamlit run app.py
```

Setelah berhasil dijalankan, buka alamat lokal yang ditampilkan oleh Streamlit pada terminal. Untuk membuat data contoh, login sebagai admin, tambahkan minimal satu kendaraan, lalu buka menu Kelola Jadwal dan tekan tombol **Tambahkan 5 trayek simulasi**. Trayek dengan ID `DMO` merupakan data demonstrasi, bukan jadwal operasional nyata.

## 11. Pengujian Program

Pengujian dilakukan menggunakan modul `unittest` untuk memastikan fungsi dan method pada setiap class berjalan sesuai harapan.

Jalankan seluruh pengujian menggunakan perintah:

```bash
py -m unittest discover -s tests -v
```

Pengujian mencakup:

- Class Jadwal.
- Class Kendaraan.
- Class BusEkonomi.
- Class BusEksekutif.
- Class Pelanggan.
- Class PemesananTiket.
- Custom Exception.

## 12. Status Pengembangan

| Komponen | Status |
|---|---|
| Class Jadwal | Selesai |
| Class Kendaraan | Selesai |
| Class BusEkonomi | Selesai |
| Class BusEksekutif | Selesai |
| Class Pelanggan | Selesai |
| Class PemesananTiket | Selesai |
| Exception Handling | Sudah dibuat |
| Unit Testing | Sudah dibuat |
| Database SQLite | Tersedia |
| Struktur MVC | Tersedia |
| Registrasi dan Login | Tersedia |
| Dashboard Admin | Tersedia |
| Pengelolaan Data Kendaraan | Tersedia |
| Pengelolaan Jadwal Bus | Tersedia |
| Pencarian Perjalanan | Tersedia |
| Pemesanan Tiket | Tersedia |
| Riwayat Pemesanan | Tersedia |
| Simulasi Pembayaran | Tersedia |
| Pembatalan Pemesanan | Tersedia |
| Tampilan E-Tiket | Tersedia |

## 13. Anggota Kelompok

| No. | Nama | NIM |
|---|---|---|
| 1 | Sausan Aliyah Syarifah | 60225061 |
| 2 | Melani Nafisa | 60225077 |
| 3 | Bagus Widagdo | 60225119 |
| 4 | Mohammad Amartana Nibras | 60225147 |

## 14. Penutup

Proyek Sistem Informasi Pemesanan Tiket Bus Online dikembangkan sebagai penerapan konsep Pemrograman Berorientasi Objek menggunakan Python.

Melalui proyek ini, diharapkan mahasiswa dapat memahami penerapan class, object, inheritance, polymorphism, encapsulation, exception handling, database, serta pemisahan struktur program menggunakan pendekatan MVC dalam pengembangan aplikasi.

---

**Repository GitHub:**

[aplikasi-manajement-transportasi-umum-bus](https://github.com/zeight28/aplikasi-manajement-transportasi-umum-bus)

**Aplikasi:**

[aplikasi-manajement-transportasi-umum-bus](https://aplikasi-manajement-transportasi-umum-bus.streamlit.app/)
