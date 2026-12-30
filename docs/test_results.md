# Hasil Pengujian

[Kembali ke halaman utama](../README.md)

## 1. Kondisi Pengujian
### 1.1 Perangkat dan Lingkungan Pengujian
Pengujian Smart Nurse Call System dilakukan menggunakan
perangkat keras dan perangkat lunak dengan spesifikasi
sebagai berikut.

| Parameter | Spesifikasi |
|---|---|
| Tanggal Pengujian | 29 Desember 2026 |
| Mikrokontroler | ESP32 DevKit V1 |
| Input Device | Tombol BOOT (GPIO 0) |
| Output Device | Dashboard Monitoring |
| Sistem Operasi | Ubuntu 24.04 LTS |
| Framework | ROS 2 Jazzy |
| Bahasa Pemrograman | Python dan C++ |
| Software Pemrograman | Arduino IDE |
| Komunikasi Data | USB Serial |
| Serial Port | /dev/ttyUSB0 |
| Baud Rate | 115200 bps |
| Antarmuka Dashboard | HTML, CSS, JavaScript |
| Browser | Google Chrome |
| Metode Pengujian | Functional Testing |
### 1.2 Uji otomatis
Dari akar proyek, jalankan `python3 tests/test_nurse_call.py`. Catat hasil dan versi Python. Uji ini memeriksa logika serta HTTP lokal, tanpa perangkat fisik.

## 2. Pengujian sistem
### 2.1 Skenario dan hasil aktual

| Percobaan | Harapan | Hasil dan Durasi Akrual |
|---|---|---|
| Diam 5 detik | PING tanpa panggilan | Berhasil. Durasi: 5 detik |
| BOOT sekitar 1 detik | Biasa setelah dilepas | Berhasil. Durasi: 1,2 detik |
| BOOT sekitar 3 detik | Butuh bantuan | Berhasil. Durasi: 3.7 detik |
| BOOT sekitar 6 detik | Darurat | Berhasil. Durasi: 6.4 detik |
| Tiga panggilan belum diterima | Prioritas tertinggi tampil dahulu | Berhasil |
| Dua panggilan setara | Nomor lebih awal tampil dahulu | Berhasil |
| Terima lalu selesai | Riwayat tetap ada, jumlah aktif turun satu | Berhasil |
| Hentikan B selama 5 detik | Status terputus setelah sekitar 3,5–4 detik | Berhasil. Durasi: 5.6 detik |
| Mulai kembali B | Status pulih saat pesan diterima | Berhasil |

### 2.2 Analisis
Isi jumlah percobaan benar dibanding total, selisih antara waktu tekan perkiraan dan aktual, batasan alat serta usulan perbaikan. Bahas risiko menunggu pelepasan tombol pada tekan lama.


## 3. Bukti pengujian
### 3.1 Struktur package
[Tempel tangkapan layar tree.]
### 3.2 Komunikasi dua node
[Tempel RQT Graph dan jelaskan arah pesan.]
### 3.3 Dashboard
[Tempel hasil uji perangkat dan pisahkan dari hasil simulasi.]
