# Panduan Penggunaan

[Kembali ke halaman utama](../README.md)

## Operasi

### 8. Jalankan dua node dan buka GUI
#### Terminal A
**Terminal A — Subscriber lebih dulu.** Biarkan terbuka.
```bash
cd ~/NurseCall/ros2_ws
source /opt/ros/jazzy/setup.bash
source install/setup.bash
ros2 run nurse_call monitor
```
Buka [monitor lokal](http://127.0.0.1:8765/) dalam browser Ubuntu. Status awal menunggu Publisher. Jika tiga tombol simulasi lokal muncul, browser membuka file HTML langsung. Gunakan alamat HTTP di atas.

#### Simulasi
**Terminal B — pilih satu Publisher.** Untuk pengujian awal tanpa board, jalankan
```bash
cd ~/NurseCall/ros2_ws
source /opt/ros/jazzy/setup.bash
source install/setup.bash
ros2 run nurse_call input_node --ros-args -p sim:=true
```
Sumber bertuliskan Simulasi ROS. Tiap 6 detik satu panggilan muncul bergantian dengan durasi 650, 3500 dan 6100 ms. Hentikan B dengan Ctrl+C. Untuk sesi bersih hentikan A juga, mulai lagi A dan muat ulang halaman.

#### Perangkat fisik
**Terminal B — demonstrasi ESP32.** Sesuaikan port dengan hasil langkah 4. Jangan jalankan Publisher simulasi bersamaan.
```bash
cd ~/NurseCall/ros2_ws
source /opt/ros/jazzy/setup.bash
source install/setup.bash
ros2 run nurse_call input_node --ros-args -p port:=/dev/ttyUSB0
```
Tunggu ESP32 terhubung. Tekan BOOT sekitar 1 detik lalu lepas. Ulangi 3 dan 6 detik tanpa menutup panggilan. Pilih Terima panggilan lalu Tandai selesai pada tiap nomor. Urutan seharusnya Darurat → Butuh bantuan → Panggilan biasa. Ambil screenshot GUI saat antrean masih terlihat. Simpan sebelum menutup terminal A.

### 9. Rekam komunikasi ROS 2
**Terminal C** saat A dan B aktif
```bash
source /opt/ros/jazzy/setup.bash
ros2 node list
ros2 topic list
ros2 topic info /nurse_call
ros2 topic echo /nurse_call
```
Tekan BOOT lalu lepas. Amati PING dan CALL. Hentikan echo dengan Ctrl+C agar node tambahan tidak muncul. Jalankan
```bash
ros2 run rqt_graph rqt_graph
```
Pilih Nodes/Topics (all), klik Refresh dan sesuaikan zoom. Cari **/nurse_input → /nurse_call → /nurse_monitor**. Pastikan nama topic terlihat. Ambil screenshot asli sebagai images/rqt_graph.png. Diagram rancangan tidak menggantikan screenshot. Setelah selesai ambil bukti, tutup RQT lalu tekan Ctrl+C di B dan A.
