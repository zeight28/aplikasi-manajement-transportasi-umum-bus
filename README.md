# 🚌 Sistem Informasi Pemesanan Tiket Bus Online

Proyek ini merupakan pengembangan aplikasi **Sistem Informasi Pemesanan Tiket Bus Online** menggunakan bahasa pemrograman Python dan framework Streamlit. Proyek dibuat sebagai bagian dari tugas perkuliahan untuk menerapkan konsep Pemrograman Berorientasi Objek (PBO).

## 1. Deskripsi Proyek

Sistem Informasi Pemesanan Tiket Bus Online merupakan aplikasi yang dirancang untuk mempermudah proses pencarian perjalanan bus, pemilihan kursi, pemesanan tiket, dan pengelolaan jadwal perjalanan.

Sistem ini memiliki dua aktor utama, yaitu Pelanggan dan Admin. Pelanggan dapat mencari perjalanan, memilih kursi, melakukan pemesanan, serta melihat riwayat pemesanan. Admin bertugas mengelola data bus, rute, jadwal, dan memantau pemesanan.

## 2. Tujuan Proyek

1. Membuat aplikasi pemesanan tiket bus secara online.
2. Menerapkan konsep Object-Oriented Programming (OOP) menggunakan Python.
3. Mempermudah pelanggan dalam mencari perjalanan dan memesan tiket.
4. Membantu admin mengelola data operasional bus.
5. Mengembangkan sistem yang terstruktur dan mudah dikembangkan.

## 3. Teknologi yang Digunakan

| Teknologi | Kegunaan |
|---|---|
| Python | Bahasa pemrograman |
| Streamlit | Framework antarmuka aplikasi |
| Git | Version control |
| GitHub | Penyimpanan repository |
| Unittest | Pengujian program |
| Mermaid | Dokumentasi diagram |

## 4. Aktor Sistem

### Pelanggan
- Melakukan registrasi dan login.
- Mencari perjalanan bus.
- Memilih kursi.
- Melakukan pemesanan tiket.
- Melihat riwayat pemesanan.

### Admin
- Mengelola data bus.
- Mengelola rute perjalanan.
- Mengelola jadwal keberangkatan.
- Memantau pemesanan pelanggan.

## 5. Kebutuhan Fungsional

| Kode | Kebutuhan Fungsional |
|---|---|
| FR-01 | Sistem menyediakan registrasi pelanggan. |
| FR-02 | Sistem menyediakan fitur login dan logout. |
| FR-03 | Pelanggan dapat mencari perjalanan bus. |
| FR-04 | Pelanggan dapat melihat informasi jadwal dan rute. |
| FR-05 | Pelanggan dapat memilih kursi yang tersedia. |
| FR-06 | Pelanggan dapat melakukan pemesanan tiket. |
| FR-07 | Pelanggan dapat mengisi data penumpang. |
| FR-08 | Sistem dapat menghitung total biaya pemesanan. |
| FR-09 | Sistem dapat memproses simulasi pembayaran. |
| FR-10 | Sistem dapat menerbitkan tiket. |
| FR-11 | Pelanggan dapat melihat riwayat pemesanan. |
| FR-12 | Admin dapat mengelola data bus, rute, dan jadwal. |
| FR-13 | Admin dapat memantau pemesanan pelanggan. |

## 6. Kebutuhan Nonfungsional

1. **Kemudahan Penggunaan:** Antarmuka aplikasi mudah dipahami dan digunakan.
2. **Keamanan:** Password pengguna disimpan dalam bentuk hash.
3. **Keandalan:** Sistem dapat menangani kesalahan ketika proses pemesanan berlangsung.
4. **Pemeliharaan:** Struktur program dibuat menggunakan konsep OOP agar mudah dikembangkan.
5. **Kinerja:** Sistem dapat menampilkan informasi perjalanan dan pemesanan dengan baik.

## 7. Batasan Sistem

1. Sistem berfokus pada pemesanan tiket bus antarkota.
2. Sistem memiliki dua aktor utama, yaitu Pelanggan dan Admin.
3. Pembayaran menggunakan simulasi dan bukan transaksi keuangan sungguhan.
4. Tiket diterbitkan berdasarkan pemesanan yang berhasil.
5. Pengelolaan data dilakukan sesuai fungsi dan hak akses masing-masing aktor.

## 8. Class Diagram

Class diagram berikut menggambarkan struktur class dan hubungan antarclass dalam sistem.

```mermaid
classDiagram
    User <|-- Pelanggan
    User <|-- Admin
    Bus "1" --> "0..*" Jadwal
    Rute "1" --> "0..*" Jadwal
    Pelanggan "1" --> "0..*" Pemesanan
    Jadwal "1" --> "0..*" Pemesanan
    Jadwal "1" --> "1..*" Kursi
    Pemesanan "1" --> "1..*" Penumpang
    Pemesanan "1" --> "0..1" Pembayaran
    Pemesanan "1" --> "0..1" Tiket
    Kursi "1" --> "0..1" Tiket
 
    class User {
        +int idUser
        +string nama
        +string email
        +string passwordHash
        +string role
        +login()
        +logout()
    }
    class Pelanggan {
        +int idPelanggan
        +registrasi()
        +cariPerjalanan()
        +pilihKursi()
        +buatPemesanan()
        +lihatRiwayat()
    }
    class Admin {
        +int idAdmin
        +kelolaBus()
        +kelolaRute()
        +kelolaJadwal()
        +pantauPemesanan()
    }
    class Bus {
        +int idBus
        +string namaBus
        +string nomorKendaraan
        +string kelas
        +int kapasitas
    }
    class Rute {
        +int idRute
        +string kotaAsal
        +string kotaTujuan
    }
    class Jadwal {
        +int idJadwal
        +date tanggalBerangkat
        +time jamBerangkat
        +time estimasiTiba
        +decimal harga
        +cekKetersediaanKursi()
    }
    class Kursi {
        +int idKursi
        +string nomorKursi
        +string status
        +cekStatus()
        +ubahStatus()
    }
    class Pemesanan {
        +int idPemesanan
        +datetime tanggalPemesanan
        +decimal totalBiaya
        +string statusPemesanan
        +buatPesanan()
        +hitungTotal()
        +batalkan()
    }
    class Penumpang {
        +int idPenumpang
        +string nama
        +string kontak
        +perbaruiData()
    }
    class Pembayaran {
        +int idPembayaran
        +string metode
        +decimal jumlah
        +datetime tanggalPembayaran
        +string statusPembayaran
        +prosesSimulasi()
        +perbaruiStatus()
    }
    class Tiket {
        +int idTiket
        +string kodeBooking
        +string kodeTiket
        +string nomorKursi
        +string statusTiket
        +terbitkan()
        +tampilkan()
    }
```

## 9. Struktur Repository

```text
aplikasi-manajement-transportasi-umum-bus/
│
├── app.py
├── requirements.txt
├── README.md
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

Setelah berhasil dijalankan, buka alamat lokal yang ditampilkan oleh Streamlit pada terminal.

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
- Exception Handling.

## 12. Status Pengembangan

| Komponen | Status |
|---|---|
| Class Jadwal | Selesai |
| Class Kendaraan | Selesai |
| Class BusEkonomi | Selesai |
| Class BusEksekutif | Selesai |
| Class Pelanggan | Selesai |
| Class PemesananTiket | Selesai |
| Exception Handling | Selesai |
| Unit Testing | Sudah dibuat |
| Halaman Beranda | Tersedia |
| Pengelolaan Jadwal Bus | Tersedia |
| Pengelolaan Data Kendaraan | Tersedia |
| Integrasi Pemesanan Tiket | Dalam pengembangan |
| Integrasi Riwayat Pemesanan | Dalam pengembangan |

## 13. Anggota Kelompok

| No. | Nama | NIM |
|---|---|---|
| 1 | Mohammad Amartana Nibras | 60225147 |
| 2 | Abhirama Randhu Pattra | 60225129 |
| 3 | Bagus Widagdo | 60225119 |
| 4 | Zaki Rahul Fawas | 60225135 |

## 14. Penutup

Proyek Sistem Informasi Pemesanan Tiket Bus Online dikembangkan sebagai penerapan konsep Pemrograman Berorientasi Objek menggunakan Python. Melalui proyek ini, diharapkan mahasiswa dapat memahami penerapan class, object, inheritance, polymorphism, encapsulation, dan exception handling dalam pengembangan aplikasi.

---

**Repository GitHub:** [aplikasi-manajement-transportasi-umum-bus](https://github.com/zeight28/aplikasi-manajement-transportasi-umum-bus)
