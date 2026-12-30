# Mulai di sini
[Halaman utama](README.md) · [Instalasi](docs/installation_guide.md) · [Penggunaan](docs/user_guide.md)

## 1. Coba simulasi
Ekstrak ZIP dan buka dashboard/index.html. Klik Biasa, Bantuan dan Darurat. Terima lalu selesaikan tiap panggilan. Untuk GitHub Pages gunakan main dan /(root). Halaman utama mengarahkan pengunjung ke demo. Demo tidak membaca ESP32.

## 2. Jalankan proyek
Simpan folder sebagai ~/NurseCall di Ubuntu. Ikuti panduan instalasi di atas. Firmware ada di [NurseCall.ino](hardware/NurseCall/NurseCall.ino). Dari direktori utama proyek, jalankan perintah ini setelah instalasi dependensi.

```bash
python3 tests/test_nurse_call.py
cd ros2_ws
source /opt/ros/jazzy/setup.bash
colcon build --packages-select nurse_call
source install/setup.bash
ros2 run nurse_call monitor
```

Buka terminal kedua untuk Publisher sesuai [panduan penggunaan](docs/user_guide.md). Buka http://127.0.0.1:8765/ pada laptop ROS 2 untuk data langsung.
