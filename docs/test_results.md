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
