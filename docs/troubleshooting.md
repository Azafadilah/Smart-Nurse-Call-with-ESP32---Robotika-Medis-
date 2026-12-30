# Kendala dan Penyelesaian

[Kembali ke halaman utama](../README.md)

## 1. Panduan diagnosis
### 1.1 Gejala dan langkah pemeriksaan

Tabel ini hanya referensi diagnosis. Isi log terpisah berdasarkan kejadian nyata.

| Gejala | Pemeriksaan dan tindakan |
|---|---|
| Tidak ada port | Ganti kabel data, cek menu USB VM, bandingkan hasil ls saat dicabut dan dipasang |
| Permission denied | Cek groups, tambahkan dialout lalu logout dan login |
| Port sibuk atau data tidak stabil | Tutup Serial Monitor dan Publisher kedua |
| Tidak ada PING | Cek 115200 baud, lepas BOOT, tekan EN lalu tunggu board menyala |
| Package not found | Jalankan build di ~/NurseCall/ros2_ws dan source install/setup.bash di setiap terminal |
| Import serial gagal | Instal python3-serial dan gunakan Python bawaan Ubuntu tanpa virtualenv |
| Address already in use | Periksa apakah monitor sebelumnya masih berjalan di port 8765 |
| GUI tidak terhubung | Gunakan browser di Ubuntu yang menjalankan monitor, cek terminal A dan alamat HTTP |
| Grafik kosong | Pastikan kedua node aktif, ROS_DOMAIN_ID sama, pilih Nodes/Topics dan Refresh |

## 2. Log Pengerjaan Kelompok

### 2.1 Kendala Aktual dan Hasil Uji Ulang

Selama proses pengerjaan proyek Smart Nurse Call System,
kelompok tidak mengalami kendala teknis yang signifikan.
Kendala utama yang ditemukan adalah ketidakstabilan
koneksi jaringan internet selama proses pengerjaan.

| No. | Kendala | Penyebab | Solusi | Status |
|---|---|---|---|---|
| 1 | Koneksi internet terputus secara berkala | Jaringan internet kurang stabil | Menghubungkan kembali jaringan internet dan melanjutkan pekerjaan setelah koneksi stabil | Teratasi |

### 2.2 Upaya Penanganan

Upaya yang dapat dilakukan untuk mengatasi kendala jaringan
internet meliputi:

- Memastikan koneksi internet dalam kondisi stabil.
- Menghubungkan kembali jaringan ketika koneksi terputus.
- Menggunakan jaringan alternatif apabila diperlukan.
- Melanjutkan pengerjaan secara lokal ketika jaringan
  internet tidak tersedia.

### 2.3 Evaluasi Kendala

Secara keseluruhan, proses pengerjaan proyek berjalan
dengan baik. Kendala yang ditemukan bersifat minor dan
berkaitan dengan konektivitas jaringan internet.

Sistem dirancang menggunakan komunikasi USB Serial dan
ROS 2 secara lokal, sehingga pengoperasian utama sistem
tidak bergantung pada koneksi internet setelah seluruh
perangkat lunak dan dependensi terpasang.
