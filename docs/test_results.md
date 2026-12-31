# Arsitektur Sistem

[Kembali ke halaman utama](../README.md)

## 1. Lapisan perangkat
### 1.1 ESP32
Firmware menggunakan BOOT pada GPIO0 dan serial 115200 baud.
### 1.2 Laptop
Laptop menjalankan kedua node ROS 2 dan browser.

## 2. Komunikasi ROS 2
### 2.1 Konfigurasi package
| Parameter | Nilai |
|---|---|
| Package | nurse_call |
| Publisher | /nurse_input |
| Subscriber | /nurse_monitor |
| Topic | /nurse_call |
| Tipe | std_msgs/msg/String |
| Kedalaman antrean ROS | 20 |

### 2.2 Format pesan
PING menandakan koneksi ESP32. CALL:3500 melaporkan durasi 3500 ms. SIM dan SIM:3500 digunakan pada simulasi ROS.

## 3. Perangkat lunak
### 3.1 Modul Python
sensor.py membaca serial, model.py menyimpan dan mengklasifikasikan panggilan, monitor.py menjalankan Subscriber serta server lokal.

### 3.2 Dashboard
Browser membaca /state tiap 500 ms dan mengirim tindakan melalui /act. Server mendengarkan pada 127.0.0.1 port 8765. Demo publik GitHub Pages memakai data simulasi terpisah.

### 3.3 Deteksi gangguan
Jika selama 3,5 detik tidak ada pesan valid, status sumber menjadi terputus. Antrean tetap tersimpan selama Subscriber hidup.

## 4. Dokumentasi dan Analisis Hasil Pengujian

### 4.1 Struktur Package ROS 2

![Struktur Package ROS 2](../images/tree.png)

Berdasarkan hasil pemeriksaan struktur direktori menggunakan
perintah tree, workspace ROS 2 terdiri dari 4 direktori
dan 9 file yang mendukung pengoperasian Smart Nurse Call System.

| Nama File | Fungsi |
|---|---|
| __init__.py | Inisialisasi modul Python |
| sensor.py | Node Publisher |
| monitor.py | Node Subscriber dan server dashboard |
| model.py | Algoritma klasifikasi prioritas panggilan |
| index.html | Antarmuka dashboard monitoring |
| package.xml | Informasi dan dependensi package |
| setup.py | Registrasi executable node |
| setup.cfg | Konfigurasi instalasi package |
| resource/nurse_call | Registrasi package ROS 2 |

### 4.2 Pengujian Otomatis Perangkat Lunak

Berdasarkan hasil pengujian menggunakan framework unittest
yang ditampilkan pada screenshot terminal, diperoleh
hasil sebagai berikut.

| No. | Pengujian | Parameter Pengujian | Hasil |
|---|---|---|---|
| 1 | test_action | Penerimaan dan penyelesaian panggilan | ✅ Berhasil |
| 2 | test_bounds | Batas klasifikasi durasi penekanan | ✅ Berhasil |
| 3 | test_connection | Deteksi status koneksi | ✅ Berhasil |
| 4 | test_http | Komunikasi HTTP lokal | ✅ Berhasil |
| 5 | test_noise | Penyaringan data tidak valid | ✅ Berhasil |

Seluruh pengujian otomatis berhasil dijalankan dalam
waktu 0,533 detik dengan tingkat keberhasilan sebesar
100% pada lima skenario pengujian perangkat lunak.

### 4.3 Visualisasi RQT Graph

![RQT Graph](../images/rqt_graph.png)

RQT Graph digunakan untuk memvisualisasikan hubungan
komunikasi antara Publisher dan Subscriber pada ROS 2.

| Parameter | Keterangan |
|---|---|
| Nama Package | nurse_call |
| Publisher Node | /nurse_input |
| Subscriber Node | /nurse_monitor |
| Topic | /nurse_call |
| Message Type | std_msgs/msg/String |
| Metode Komunikasi | Publish-Subscribe |
| Jumlah Node Utama | 2 |
| Jumlah Topic Utama | 1 |

#### 4.3.1 Analisis Komunikasi Antar-Node

Berdasarkan visualisasi RQT Graph, terdapat dua node
utama yang terhubung melalui satu topic komunikasi.

Node /nurse_input berfungsi sebagai Publisher yang
mengirimkan data melalui topic /nurse_call.

Node /nurse_monitor berfungsi sebagai Subscriber yang
menerima data untuk diproses dan ditampilkan pada
dashboard monitoring.

Hubungan tersebut menunjukkan bahwa struktur komunikasi
antar-node telah sesuai dengan arsitektur sistem
yang dirancang.

### 4.4 Pengujian Dashboard Monitoring

![Dashboard Monitoring](../images/04-darurat.png)

Pengujian simulasi dashboard dilakukan menggunakan tiga
variasi durasi penekanan tombol BOOT.

| Durasi | Kategori Panggilan | Prioritas | Hasil |
|---|---|---|---|
| 1 detik | Panggilan biasa | Rendah | ✅ Berhasil |
| 3 detik | Butuh bantuan | Sedang | ✅ Berhasil |
| 6 detik | Darurat | Tinggi | ✅ Berhasil |

Dashboard mampu menampilkan kategori panggilan sesuai
dengan durasi masukan simulasi, membedakan indikator
warna, serta mengurutkan panggilan berdasarkan
tingkat prioritas.

### 4.5 Kesimpulan Pengujian

Berdasarkan hasil pengujian perangkat lunak dan
visualisasi RQT Graph, sistem memiliki struktur
komunikasi Publisher dan Subscriber yang sesuai
dengan rancangan.

Pengujian simulasi menunjukkan bahwa algoritma
klasifikasi mampu membedakan tiga tingkat prioritas
panggilan serta mengelola antrean dan riwayat
panggilan sesuai dengan aturan yang ditentukan.

Validasi komunikasi perangkat keras dilakukan
secara terpisah dari pengujian simulasi dashboard.
