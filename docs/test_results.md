# Hasil Pengujian

[Kembali ke halaman utama](../README.md)

## 1. Kondisi pengujian
### 1.1 Perangkat dan lingkungan
[Tanggal, tipe board, port, versi Ubuntu dan ROS 2]
### 1.2 Uji otomatis
Dari akar proyek, jalankan `python3 tests/test_nurse_call.py`. Catat hasil dan versi Python. Uji ini memeriksa logika serta HTTP lokal, tanpa perangkat fisik.

## 2. Pengujian sistem
### 2.1 Skenario dan hasil aktual

| Percobaan | Harapan | Durasi aktual dan hasil |
|---|---|---|
| Diam 5 detik | PING tanpa panggilan | [isi] |
| BOOT sekitar 1 detik | Biasa setelah dilepas | [isi] |
| BOOT sekitar 3 detik | Butuh bantuan | [isi] |
| BOOT sekitar 6 detik | Darurat | [isi] |
| Tiga panggilan belum diterima | Prioritas tertinggi tampil dahulu | [isi] |
| Dua panggilan setara | Nomor lebih awal tampil dahulu | [isi] |
| Terima lalu selesai | Riwayat tetap ada, jumlah aktif turun satu | [isi] |
| Hentikan B selama 5 detik | Status terputus setelah sekitar 3,5–4 detik | [isi] |
| Mulai kembali B | Status pulih saat pesan diterima | [isi] |

### 2.2 Analisis
Isi jumlah percobaan benar dibanding total, selisih antara waktu tekan perkiraan dan aktual, batasan alat serta usulan perbaikan. Bahas risiko menunggu pelepasan tombol pada tekan lama.


## 3. Bukti pengujian
### 3.1 Struktur package
[Tempel tangkapan layar tree.]
### 3.2 Komunikasi dua node
[Tempel RQT Graph dan jelaskan arah pesan.]
### 3.3 Dashboard
[Tempel hasil uji perangkat dan pisahkan dari hasil simulasi.]
