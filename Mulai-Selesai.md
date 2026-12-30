# Mulai di sini

**Windows x64** — Ikuti [panduan launcher Windows](README.md) untuk menjalankan dua node ROS 2 lewat MULAI.bat. Petunjuk manual di bawah untuk demo antarmuka dan Ubuntu.
[Halaman utama](README.md) · [Instalasi](docs/installation_guide.md) · [Penggunaan](docs/user_guide.md)

## 1. Coba simulasi
Ekstrak ZIP dan buka dashboard/index.html. Klik Biasa, Bantuan dan Darurat. Terima lalu selesaikan tiap panggilan. Untuk GitHub Pages gunakan main dan /(root). Halaman utama mengarahkan pengunjung ke demo. Demo tidak membaca ESP32.

## 2. Jalankan proyek
Simpan folder sebagai ~/NurseCall di Ubuntu. Ikuti panduan instalasi di atas. Firmware ada di [NurseCall.ino](Hardware/NurseCall/NurseCall.ino). Dari direktori utama proyek, jalankan perintah ini setelah instalasi dependensi.

```bash
python3 tests/test_nurse_call.py
cd ros2_ws
source /opt/ros/jazzy/setup.bash
colcon build --packages-select nurse_call
source install/setup.bash
ros2 run nurse_call monitor
```

## 3. Akses Dashboard Monitoring

### Dashboard Simulasi Online

Dashboard simulasi dapat diakses melalui GitHub Pages
tanpa memerlukan instalasi ROS 2 maupun ESP32.

[🌐 Buka Dashboard Smart Nurse Call](https://azafadilah.github.io/Robotika-Medis---Smart-Nurse-Call-System/Demo-NurseCall.html)

### Dashboard ROS 2

Dashboard monitoring berbasis ROS 2 dapat diakses setelah
menjalankan node Subscriber pada terminal Ubuntu.

[🖥️ Buka Dashboard ROS 2](http://127.0.0.1:8765/)

Pastikan node Subscriber tetap berjalan selama proses
monitoring berlangsung.
