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
## 2.1 Skenario dan hasil pengujian dashboard

Pengujian dilakukan melalui Microsoft Edge dan server HTTP lokal Smart Nurse Call. Pesan SIM dimasukkan langsung ke modul pengelola panggilan (Desk) menggunakan durasi pada tabel kelompok. Label “Simulasi ROS” muncul karena aplikasi mengenali format SIM. Pengujian ini tidak menjalankan node ROS 2 atau membaca tombol ESP32 secara fisik.

| Skenario | Hasil yang diamati | Bukti |
|---|---|---|
| Diam 5 detik | Pesan tanda aktif SIM tidak menambah panggilan. Tampilan tetap 0 dari 0. | [01](../images/01-diam.png) |
| Input 1 detik | Panggilan #1 masuk kategori biasa. | [02](../images/02-biasa.png) |
| Input 3 detik | Panggilan #2 masuk kategori butuh bantuan. | [03](../images/03-bantuan.png) |
| Input 6 detik | Panggilan #3 masuk kategori darurat. | [04](../images/04-darurat.png) |
| Tiga panggilan menunggu | Nomor 3 ditampilkan lebih dahulu meskipun masuk terakhir. | [04](../images/04-darurat.png) |
| Dua panggilan setara | Nomor 2 dan 4 sama-sama berdurasi 3,7 detik. Nomor 2 didahulukan. | [07](../images/07-setara.png) |
| Terima lalu selesaikan | Nomor 3 berstatus Diterima, kemudian Selesai. Jumlah aktif turun dari 3 ke 2 dan ketiga baris riwayat tetap ada. | [05](../images/05-terima.png) dan [06](../images/06-selesai.png) |
| Hentikan pesan sementara | Jeda pesan 5,599 detik. Indikator berubah menjadi terputus setelah 3,941 detik. | [08](../images/08-putus.png) |
| Kirim pesan kembali | Indikator kembali terhubung setelah 0,347 detik. Jumlah aktif tetap 3 dari 4. | [09](../images/09-pulih.png) |

[Log status dan waktu pengujian](log-dashboard.txt)

## 2.2 Analisis hasil pengujian

### Klasifikasi durasi
Ketiga input simulasi menghasilkan kategori sesuai aturan. Nilai 1,2 detik berada di bawah 2 detik, 3,7 detik berada dalam rentang 2–5 detik, dan 6,4 detik melebihi 5 detik. Ketiga hasil ini menunjukkan kesesuaian klasifikasi pada nilai yang diuji. Ketelitian pengukuran tombol BOOT masih perlu diperiksa dengan ESP32.

![Tiga panggilan dengan prioritas berbeda](../images/04-darurat.png)

### Prioritas dan riwayat
Panggilan darurat nomor 3 mengungguli dua panggilan sebelumnya. Setelah nomor 3 selesai, sistem kembali menampilkan nomor 2. Ketika nomor 4 masuk dengan kategori yang sama, nomor 2 tetap di depan. Ini menunjukkan bahwa kategori menentukan urutan utama dan nomor masuk menentukan urutan pada prioritas yang sama.

![Dua panggilan setara](../images/07-setara.png)

Penerimaan mengubah status tanpa mengurangi jumlah panggilan aktif. Jumlah aktif baru berkurang setelah operator memilih Tandai selesai. Operator masih dapat melihat riwayat panggilan yang sudah ditangani selama sesi berlangsung.

![Riwayat setelah panggilan selesai](../images/06-selesai.png)

### Deteksi putus dan pemulihan
Waktu deteksi dihitung sejak pesan terakhir dikirim sampai browser menampilkan status terputus. Hasil 3,941 detik berada dalam rentang target 3,5–4 detik. Aplikasi memakai ambang 3,5 detik dan browser meminta status setiap 0,5 detik. Selisih antara ambang dan tampilan dapat dipengaruhi waktu pembaruan tersebut.

Jeda pengiriman 5,599 detik mencakup waktu sebelum dan sesudah indikator berubah. Setelah pengiriman dilanjutkan, indikator pulih dalam 0,347 detik dan antrean tetap tersimpan. Angka ini berasal dari satu percobaan lokal. Pengujian hanya menghentikan pesan simulasi, sehingga hasilnya tidak mengukur gangguan internet atau pemutusan USB.

![Status terputus](../images/08-putus.png)
![Status kembali terhubung](../images/09-pulih.png)

### Kesimpulan
Pada skenario simulasi yang diuji, dashboard mengelompokkan panggilan, mendahulukan prioritas tertinggi, mempertahankan riwayat, serta menampilkan perubahan koneksi sesuai harapan. Pengujian lanjutan perlu menggunakan tombol BOOT dan kedua node ROS 2 untuk memverifikasi alur dari perangkat hingga layar.

### 3.3 Dashboard Monitoring

![Dashboard Smart Nurse Call System](../images/04-darurat.png)

Dashboard Smart Nurse Call System digunakan untuk menampilkan
informasi panggilan, durasi penekanan tombol, tingkat prioritas,
status penanganan, dan riwayat panggilan secara real-time.

Berdasarkan hasil pengujian simulasi, dashboard mampu
menampilkan tiga kategori panggilan sebagai berikut.

| Durasi Penekanan | Kategori | Indikator Warna |
|---|---|---|
| 1 detik | Panggilan biasa | 🔵 Biru |
| 3 detik | Butuh bantuan | 🟠 Oranye |
| 6 detik | Darurat | 🔴 Merah |

Dashboard juga dilengkapi dengan beberapa fitur utama:

- Monitoring status koneksi.
- Klasifikasi prioritas panggilan otomatis.
- Pencatatan waktu dan durasi panggilan.
- Pengelolaan antrean berdasarkan prioritas.
- Penerimaan dan penyelesaian panggilan.
- Penyimpanan riwayat panggilan selama sesi berlangsung.

Hasil pengujian simulasi menunjukkan bahwa dashboard
mampu memberikan informasi secara terstruktur dan
mempermudah pengguna dalam mengidentifikasi tingkat
prioritas setiap panggilan.
