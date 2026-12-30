# Smart Nurse Call • ROS 2 Jazzy

**Mulai di Windows 10/11 x64 (Intel atau AMD)**

1. Ekstrak seluruh ZIP ke folder lokal yang bisa ditulis, misalnya C:\NurseCall. Pilih jalur pendek tanpa spasi atau karakter khusus. Jalankan dari folder hasil ekstraksi.
2. Klik dua kali **MULAI.bat**. Saat pertama kali, sambungkan internet. Skrip mengunduh Pixi, Python 3.12 dan paket ROS 2 Jazzy melalui RoboStack. Total unduhan awal sekitar 320 MB. Siapkan sekitar 3 GB ruang kosong untuk instalasi dan cache.
3. Tunggu browser membuka [dashboard lokal](http://127.0.0.1:8765/). Jika browser tidak terbuka, buka tautannya secara manual setelah alamat muncul di terminal. Indikator yang diharapkan adalah **Simulasi ROS terhubung**.
4. Biarkan jendela terminal terbuka. Tekan **Enter di terminal** untuk menghentikan kedua node. Riwayat akan hilang saat monitor berhenti.

Bagikan ZIP asli ke laptop lain dan ulangi langkah tersebut. Folder .pixi yang sudah terpasang bergantung pada lokasi instalasi. Untuk penggunaan berikutnya di laptop yang sama, klik MULAI.bat lagi. Simulasi tidak memerlukan ESP32, instalasi Python global, Ubuntu, atau Docker.

## Menjalankan demonstrasi

| Berkas | Fungsi |
|---|---|
| **MULAI.bat** | Menyiapkan lingkungan lokal dan memulai simulasi dengan dua node ROS 2. |
| **UJI.bat** | Menjalankan simulasi tanpa browser, mengecek tiga prioritas dan dua perubahan status melalui HTTP, lalu menghentikan kedua node. Tunggu sekitar 20 detik setelah instalasi hingga muncul LULUS atau pesan galat. |
| **ESP32.bat** | Menampilkan port serial yang terdeteksi. Masukkan nomor urut port ESP32 lalu tekan Enter. |

Jalankan satu mode saja dalam satu waktu. Saat simulasi, panggilan baru datang setiap enam detik. Durasi di tabel adalah lama tombol ditekan dalam simulasi.

| Waktu sejak node input aktif | Durasi tombol | Prioritas |
|---|---|---|
| Sekitar 6 detik | 1 detik | Panggilan biasa |
| Sekitar 12 detik | 3 detik | Butuh bantuan |
| Sekitar 18 detik | 6 detik | Darurat |

Biarkan tiga panggilan masuk. Darurat akan muncul paling atas. Klik **Terima panggilan**, lalu **Tandai selesai**. Setelah itu, panggilan dengan prioritas tertinggi berikutnya tampil. Pada prioritas yang sama, panggilan lebih awal didahulukan. Membuka index.html langsung akan memulai demo antarmuka tanpa komunikasi ROS.

## Jika ingin memperlihatkan ROS 2 saat presentasi

Sambil MULAI.bat berjalan, buka **Command Prompt (cmd.exe)** di folder yang memuat MULAI.bat. Jalankan perintah berikut satu per satu.

~~~bat
set ROS_DOMAIN_ID=42
set ROS_AUTOMATIC_DISCOVERY_RANGE=LOCALHOST
set RMW_IMPLEMENTATION=rmw_fastrtps_cpp
.tools\pixi-0.87.0.exe run --locked ros2 node list
.tools\pixi-0.87.0.exe run --locked ros2 topic info /nurse_call
.tools\pixi-0.87.0.exe run --locked ros2 topic echo /nurse_call
~~~

Cari /nurse_input dan /nurse_monitor. Topik /nurse_call bertipe std_msgs/msg/String. Pesan SIM menandakan koneksi aktif. Pesan SIM:1000, SIM:3000 dan SIM:6000 membawa durasi dalam milidetik. Tekan Ctrl+C untuk menghentikan echo. Peluncur membatasi pencarian node ke laptop sendiri agar demonstrasi di beberapa laptop tidak saling mengirim panggilan.

Di Windows, jalankan.py memanggil fungsi utama sensor dan monitor langsung dari kode sumber dalam proses terpisah. Keduanya memakai rclpy dan Fast DDS. Instalasi lokal ini hanya memuat komponen yang diperlukan untuk proyek dan alat CLI. Untuk menunjukkan proses pembuatan paket ament_python dengan colcon dan ros2 run, lihat [pengujian dan cara build di Ubuntu](docs/verifikasi.md).

## Menggunakan ESP32

1. Gunakan ESP32 DevKit klasik dengan tombol BOOT di GPIO0 dan kabel data. Unggah [firmware](Hardware/NurseCall/NurseCall.ino) dengan Arduino IDE. Pilih board dan port yang sesuai. Unggah firmware secara terpisah dari launcher.
2. Pastikan Serial Monitor pada 115200 baud menerima PING setiap detik dan CALL diikuti durasi saat BOOT dilepas. Tutup Serial Monitor agar port bisa dipakai node.
3. Hentikan simulasi. Jalankan ESP32.bat, pilih port dan tunggu **ESP32 terhubung**. Lepaskan BOOT saat board dinyalakan atau direset.
4. Tekan BOOT selama sekitar 1, 3 atau 6 detik, lalu lepaskan. Durasi 2 hingga 5 detik termasuk bantuan. Durasi lebih dari 5 detik termasuk darurat.

## Pemecahan masalah

- **Unduhan gagal** — Pastikan PowerShell tersedia dan jaringan mengizinkan GitHub Releases serta conda.anaconda.org. Coba ulang dari folder lokal yang dapat ditulis. Skrip mengecek SHA-256 Pixi sebelum menjalankannya.
- **Port 8765 dipakai** — Hentikan sesi sebelumnya dengan Enter. Jangan membuka MULAI.bat dan UJI.bat bersamaan.
- **Pemasangan bermasalah setelah folder dipindahkan** — Ekstrak ulang ZIP ke folder pendek yang baru dan jalankan UJI.bat. Jika gagal, simpan pesan galat lengkap.
- **Daftar COM kosong** — Cek Device Manager, kabel data, dan driver USB sesuai board. Untuk simulasi cukup gunakan MULAI.bat.

[Hasil verifikasi dan batas pengujian](docs/verifikasi.md) · [Panduan tim untuk Ubuntu](docs/installation_guide.md)

Prototipe pendidikan. Gunakan data simulasi. Sistem ini belum divalidasi untuk pelayanan pasien.
