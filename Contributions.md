# Kontribusi Anggota Kelompok

[Kembali ke Halaman Utama](README.md)

## 1. Pembagian Tugas Kelompok

Pengembangan proyek Smart Nurse Call System dilakukan melalui pembagian tugas berdasarkan bidang perangkat keras, integrasi ROS 2, pengembangan antarmuka pengguna, dan dokumentasi sistem.

| No. | Bagian | Nama Anggota | Tanggung Jawab |
|---|---|---|---|
| 1 | Hardware | Jordi Dwi Setiawan | Pemrograman firmware ESP32 dan pengujian tombol BOOT |
| 2 | ROS 2 | Sultan Rayyanir Yursyadul Rizq | Integrasi dan pengujian komunikasi Publisher dan Subscriber |
| 3 | GUI | Azaria Fadilah | Pengembangan dashboard monitoring, pengujian tampilan dan sistem antrean |
| 4 | Dokumentasi | Azaria Fadilah dan Sultan Rayyanir Yursyadul Rizq | Dokumentasi pengujian, analisis hasil, troubleshooting dan pengelolaan GitHub |

---

## 2. Rincian Kontribusi Anggota

### 2.1 Jordi Dwi Setiawan — Hardware

Bertanggung jawab dalam pengembangan dan pengujian perangkat keras berbasis ESP32 sebagai perangkat masukan pada Smart Nurse Call System.

#### Tanggung Jawab

- Menyiapkan perangkat keras ESP32.
- Melakukan konfigurasi board ESP32 pada Arduino IDE.
- Membuat dan mengunggah firmware ESP32.
- Mengimplementasikan pembacaan tombol BOOT menggunakan GPIO 0.
- Mengimplementasikan pengukuran durasi penekanan tombol.
- Mengimplementasikan mekanisme debouncing tombol.
- Menguji komunikasi USB Serial.
- Melakukan pengujian fungsional perangkat keras.
- Mendukung proses integrasi ESP32 dengan ROS 2.

---

### 2.2 Sultan Rayyanir Yursyadul Rizq — ROS 2 dan Dokumentasi

Bertanggung jawab dalam pengembangan sistem komunikasi berbasis Robot Operating System 2 (ROS 2), integrasi perangkat keras dengan perangkat lunak, serta penyusunan dokumentasi teknis sistem.

#### A. Pengembangan ROS 2

- Menyiapkan lingkungan pengembangan ROS 2.
- Membuat workspace dan package ROS 2.
- Mengimplementasikan node Publisher dan Subscriber.
- Mengimplementasikan komunikasi melalui topic `/nurse_call`.
- Mengintegrasikan komunikasi ESP32 dengan ROS 2.
- Mengimplementasikan algoritma klasifikasi prioritas panggilan.
- Menguji komunikasi antar-node.
- Melakukan visualisasi komunikasi menggunakan RQT Graph.
- Melakukan pengujian fungsional sistem ROS 2.

#### B. Dokumentasi Sistem

- Menyusun dokumentasi instalasi dan konfigurasi ROS 2.
- Mendokumentasikan struktur workspace dan package ROS 2.
- Mendokumentasikan hasil visualisasi RQT Graph.
- Menyusun dokumentasi komunikasi Publisher dan Subscriber.
- Melakukan analisis hasil pengujian sistem.
- Mendokumentasikan kendala teknis dan langkah troubleshooting.
- Berkontribusi dalam penyusunan dokumentasi GitHub.

---

### 2.3 Azaria Fadilah — GUI dan Dokumentasi

Bertanggung jawab dalam perancangan dan pengembangan antarmuka pengguna, visualisasi informasi panggilan, serta penyusunan dan pengelolaan dokumentasi proyek.

#### A. Pengembangan Graphical User Interface (GUI)

- Merancang tampilan dashboard monitoring.
- Mengembangkan antarmuka menggunakan HTML, CSS, dan JavaScript.
- Mengimplementasikan visualisasi tingkat prioritas panggilan.
- Mengimplementasikan indikator warna berdasarkan kategori panggilan.
- Mengimplementasikan tampilan status koneksi.
- Mengimplementasikan fitur penerimaan dan penyelesaian panggilan.
- Mengimplementasikan tampilan riwayat panggilan.
- Menguji sistem antrean berdasarkan tingkat prioritas.
- Melakukan pengujian fungsional dashboard melalui mode simulasi.

#### B. Dokumentasi dan Pengelolaan GitHub

- Menyusun dokumentasi utama proyek melalui README.md.
- Menyusun dokumentasi instalasi dan penggunaan sistem.
- Menyusun diagram blok dan flowchart sistem.
- Mendokumentasikan hasil pengujian dashboard.
- Menyusun tabel dan analisis hasil pengujian.
- Mendokumentasikan kendala dan penyelesaian masalah.
- Mengelola struktur folder dan file repository GitHub.
- Mengatur tampilan dan estetika dokumentasi GitHub.
- Mengelola publikasi dashboard simulasi melalui GitHub Pages.

---

## 3. Kolaborasi Tim

Pengembangan Smart Nurse Call System dilakukan secara kolaboratif melalui koordinasi antaranggota kelompok, mulai dari tahap perencanaan, perancangan, implementasi, integrasi, hingga pengujian dan dokumentasi sistem.

Setiap anggota memiliki tanggung jawab sesuai dengan pembagian tugas masing-masing serta berkontribusi dalam proses pengembangan sistem secara keseluruhan.

### 3.1 Tahapan Kolaborasi

| No. | Tahapan | Anggota yang Terlibat |
|---|---|---|
| 1 | Penentuan ide dan konsep proyek | Seluruh anggota |
| 2 | Perancangan arsitektur sistem | Seluruh anggota |
| 3 | Pengembangan hardware ESP32 | Jordi Dwi Setiawan |
| 4 | Pengembangan dan konfigurasi ROS 2 | Sultan Rayyanir Yursyadul Rizq |
| 5 | Pengembangan GUI dan dashboard | Azaria Fadilah |
| 6 | Integrasi hardware dan software | Seluruh anggota |
| 7 | Pengujian dan evaluasi sistem | Seluruh anggota |
| 8 | Penyusunan dokumentasi teknis | Azaria Fadilah dan Sultan Rayyanir Yursyadul Rizq |
| 9 | Pengelolaan repository GitHub | Azaria Fadilah dan Sultan Rayyanir Yursyadul Rizq |
| 10 | Persiapan demonstrasi proyek | Seluruh anggota |

### 3.2 Evaluasi dan Integrasi Sistem

Proses integrasi dilakukan untuk memastikan setiap komponen dapat bekerja sesuai dengan fungsi yang telah dirancang, meliputi pembacaan input ESP32, komunikasi antar-node ROS 2, klasifikasi prioritas panggilan, serta visualisasi informasi melalui dashboard monitoring.

Evaluasi sistem dilakukan bersama untuk mengidentifikasi kendala, memeriksa kesesuaian fungsi, dan memastikan dokumentasi proyek dapat dipahami serta dipraktikkan kembali oleh pengguna.

---

[⬅️ Kembali ke Halaman Utama](README.md)
