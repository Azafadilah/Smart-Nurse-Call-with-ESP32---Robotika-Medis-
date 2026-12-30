# Panduan Instalasi dan Pembuatan

[Kembali ke halaman utama](../README.md)

## Instalasi

### 1. Coba GUI dahulu di Windows atau Ubuntu
Ekstrak ZIP. Buka dashboard/index.html di browser modern. Klik Biasa, Bantuan, lalu Darurat. Klik Terima panggilan, kemudian Tandai selesai. Ulangi sampai antrean kosong. Muat ulang untuk menghapus sesi demo. Mode file lokal ini hanya menguji antarmuka. Untuk bukti UAS gunakan mode ROS di langkah 8.

### 2. Siapkan Ubuntu
Panduan ini memakai Ubuntu Desktop 24.04 LTS amd64, terminal Bash dan ROS 2 Jazzy. Jika sudah terpasang, periksa dengan `cat /etc/os-release`. Jika laptop Windows, opsi praktis adalah VM Ubuntu Desktop. Unduh [ISO Ubuntu 24.04](https://releases.ubuntu.com/24.04/) dan [VirtualBox](https://www.virtualbox.org/). Buat VM Linux Ubuntu 64-bit dengan ISO tersebut dan disk virtual baru. Contoh alokasi bila laptop mencukupi adalah 4 inti, RAM 6 GB dan disk virtual 40 GB. Instal Ubuntu ke **disk virtual**. Jalankan semua terminal ROS dan browser monitor dalam Ubuntu yang sama. Saat memakai ESP32, pilih Devices → USB → perangkat serial ESP32 di VM. Satu sistem saja yang dapat menguasai port pada satu waktu.

Ekstrak arsip ke Home Ubuntu sehingga `~/NurseCall/README.md` dan `~/NurseCall/ros2_ws/src` ada. Bila ada dua folder NurseCall bertingkat, gunakan folder yang langsung memuat ros2_ws. Periksa dengan `ls ~/NurseCall`.

### 3. Pasang ROS 2 Jazzy
Lewati konfigurasi repositori jika ROS 2 Jazzy sudah terpasang. Gunakan [panduan resmi ROS 2](https://docs.ros.org/en/jazzy/Installation/Ubuntu-Install-Debs.html) jika paket berubah. Jalankan blok berikut berurutan. Hentikan jika ada galat.

```bash
. /etc/os-release
echo "$VERSION_CODENAME"
# Lanjutkan untuk noble (Ubuntu 24.04)
sudo apt update
sudo apt install -y locales software-properties-common curl python3
sudo locale-gen en_US.UTF-8
export LANG=en_US.UTF-8
sudo add-apt-repository -y universe
sudo apt update
```

Tambahkan repositori resmi ROS.
```bash
V=$(curl -fsSL https://api.github.com/repos/ros-infrastructure/ros-apt-source/releases/latest | python3 -c 'import json,sys; print(json.load(sys.stdin)["tag_name"])')
echo "$V"
curl -fL -o /tmp/ros2-apt-source.deb "https://github.com/ros-infrastructure/ros-apt-source/releases/download/$V/ros2-apt-source_${V}.noble_all.deb"
sudo dpkg -i /tmp/ros2-apt-source.deb
sudo apt update
```

Instal desktop, alat build, driver komunikasi Python dan utilitas dokumentasi.
```bash
sudo apt install -y ros-jazzy-desktop ros-jazzy-rqt-graph python3-colcon-common-extensions python3-serial tree
source /opt/ros/jazzy/setup.bash
ros2 --help
python3 -c "import serial, rclpy; print('Siap')"
```

## Hardware

### 4. Siapkan ESP32
Gunakan ESP32 DevKit klasik dengan modul ESP32-WROOM-32, tombol BOOT pada GPIO0, kabel USB **data** dan laptop. Tidak ada jumper. Sambungkan board ke USB. Jangan tekan EN untuk memanggil karena EN me-reset board. Jika memakai C3, S3 atau varian lain, periksa skema board sebelum memilih pin dan profil board. [Penjelasan GPIO0 dan bootloader](https://docs.espressif.com/projects/esptool/en/latest/esp32/advanced-topics/boot-mode-selection.html).

Di Ubuntu jalankan
```bash
sudo usermod -aG dialout "$USER"
```
Keluar dari akun Ubuntu dan masuk lagi. Bandingkan daftar port sebelum dan setelah USB dipasang.
```bash
groups
ls /dev/ttyUSB* /dev/ttyACM* 2>/dev/null
```

### 5. Unggah firmware
1. Pasang [Arduino IDE](https://www.arduino.cc/en/software/) di Windows atau Ubuntu. Jika mengunggah di Windows, lepaskan perangkat dari VM dahulu.
2. File → Preferences → Additional Boards Manager URLs. Tambahkan `https://espressif.github.io/arduino-esp32/package_esp32_index.json`. Ikuti [panduan Espressif](https://docs.espressif.com/projects/arduino-esp32/en/latest/installing.html).
3. Boards Manager → cari esp32 by Espressif Systems → Install. Pilih ESP32 Dev Module untuk DevKit klasik dan port yang baru muncul.
4. Buka hardware/NurseCall/NurseCall.ino. Tekan Verify lalu Upload. Bila tertahan pada Connecting, tahan BOOT sampai proses penulisan dimulai lalu lepas. Setelah unggah, biarkan BOOT lepas dan tekan EN sekali bila perlu.
5. Buka Serial Monitor 115200 baud. Harapkan PING tiap detik. Tekan BOOT sekitar 3 detik dan lepaskan. Harapkan CALL: dengan angka sekitar 3000. Firmware menunggu sinyal stabil 30 ms untuk mengurangi pantulan kontak.
6. Tutup Serial Monitor. Jika memakai VM, hubungkan kembali USB ke Ubuntu, cek port lagi. Jangan menahan BOOT saat reset atau membuka port karena board bisa masuk bootloader.

## Package

### 6. Kenali dan siapkan dua node
Kode lengkap ada di ZIP. Jalur tercepat adalah menggunakan folder ros2_ws/src yang disertakan. Untuk belajar membuat kerangka sendiri, gunakan folder latihan terpisah. Blok opsional ini hanya membuat kerangka, jangan jalankan di src proyek yang sudah ada.

```bash
source /opt/ros/jazzy/setup.bash
mkdir -p ~/kerangka_uas/src
cd ~/kerangka_uas/src
ros2 pkg create --build-type ament_python nurse_call --dependencies rclpy std_msgs
```

Untuk mengisi kerangka, ikuti urutan ini dengan menyalin berkas bernama sama dari ros2_ws/src/nurse_call dalam ZIP.
1. Letakkan model.py di dalam subfolder modul nurse_call, sejajar dengan __init__.py. Fungsi parse memvalidasi CALL, PING dan simulasi. Fungsi level menguji ambang, Desk menyimpan riwayat dan perubahan status.
2. Tambahkan sensor.py. Buat node nurse_input dan Publisher std_msgs/msg/String pada /nurse_call dengan kedalaman antrean 20. Timer membaca serial 115200 atau menghasilkan pesan simulasi. Jika port gagal dibuka, node mencoba lagi setiap dua detik.
3. Tambahkan monitor.py dan index.html di subfolder modul yang sama. Buat node nurse_monitor dengan Subscription pada nama topic dan tipe yang sama. Callback memasukkan pesan ke Desk. Server lokal melayani GUI pada port 8765. Browser meminta status setiap 500 ms.
4. Di akar package salin setup.py, setup.cfg dan package.xml. setup.py memasukkan HTML dan mendaftarkan input_node serta monitor. Pastikan resource/nurse_call dan nurse_call/__init__.py ada. Kedua berkas penanda tersebut boleh kosong.
5. Gunakan workspace utama ~/NurseCall/ros2_ws pada langkah berikut.

### 7. Uji dan build
```bash
cd ~/NurseCall/ros2_ws
source /opt/ros/jazzy/setup.bash
python3 ../tests/test_nurse_call.py
colcon build --packages-select nurse_call
source install/setup.bash
ros2 pkg executables nurse_call
tree src/nurse_call -I '__pycache__|*.egg-info'
```

Harapkan lima uji lulus dan executable nurse_call input_node serta nurse_call monitor. Simpan screenshot perintah tree dan seluruh hasil sebagai images/tree.png. Setelah mengubah kode, ulangi build, source dan jalankan ulang node.


[Lanjut ke cara menjalankan](user_guide.md)
