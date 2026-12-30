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

## 2. Log pengerjaan kelompok
### 2.1 Kendala aktual dan hasil uji ulang
| Tanggal | Gejala nyata | Penyebab | Tindakan | Bukti uji ulang |
|---|---|---|---|---|
| [isi] | [isi] | [isi] | [isi] | [isi] |
