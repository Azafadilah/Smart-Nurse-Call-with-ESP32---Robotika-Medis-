# Verifikasi Smart Nurse Call

[Petunjuk Windows](../README.md)

## Apa yang diperiksa

- [GitHub, commit 122e72e](https://github.com/Azafadilah/SmartNurseCall_RobotikaMedis/tree/122e72e982721fb0fde212d21697269e415b1ae3) gagal pada tahap build Python dengan galat “package directory 'nurse_call' does not exist”. Folder modul bernama “nurse call”. Berkas nurse_call/__init__.py dan resource/nurse_call tidak ada di checkout itu. Skrip test.py juga mencari modul dari jalur yang keliru.
- Lampiran ros2_ws.zip sudah memiliki struktur ros2_ws/src/nurse_call, modul Python, berkas penanda, package.xml, setup.py dan setup.cfg yang sesuai dengan [panduan paket ROS 2](https://docs.ros.org/en/lyrical/ROS-Framework/client-libraries/Working-with-Client-Libraries/Creating-Your-First-ROS2-Package.html). Paket dari lampiran berhasil dibangun dan dijalankan sebelum penambahan launcher.
- Versi ini menggunakan sumber dari ZIP termasuk dashboard dan durasi simulasi 1000, 3000, 6000 ms. GitHub memakai 650, 3500, 6100 ms. Firmware dan lima tes berasal dari GitHub. Jalur tes dan firmware disesuaikan dengan petunjuk tim. Kedua node mendukung penghentian melalui Enter dan tetap bisa dijalankan terpisah dengan ros2 run.

## Hasil pengujian ulang

| Pemeriksaan | Hasil |
|---|---|
| ROS 2 Jazzy di Linux, image resmi ros:jazzy-ros-base, pySerial 3.5 | colcon berhasil membangun satu paket. ros2 pkg executables menemukan input_node dan monitor. |
| Dua proses ros2 run pada ZIP asli | ros2 node list menemukan /nurse_input dan /nurse_monitor. ros2 topic info /nurse_call menunjukkan std_msgs/msg/String, 1 publisher dan 1 subscription. ros2 topic echo menerima SIM. |
| HTTP pada ZIP asli | /state mengembalikan online=true dan tiga baris 1000, 3000, 6000 ms dengan prioritas 0, 1, 2. |
| Versi dengan launcher di Linux | Build ulang berhasil. Kelima tes logika dan HTTP lulus. Simulasi dapat dihentikan dengan Enter. Uji integrasi melewati tiga prioritas, penerimaan dan penyelesaian panggilan darurat. |
| Port serial virtual Linux | PING mengaktifkan koneksi. Pesan rusak, SIM dari serial dan CALL:49 diabaikan. Durasi 1999, 2000, 5000, 5001 ms menghasilkan prioritas 0, 1, 1, 2. Tanpa pesan lebih dari 3,5 detik, status menjadi terputus. |
| Persiapan Windows x64 | Pixi 0.87.0 berhasil mengunduh dan mengekstrak lingkungan win-64 dari pixi.lock di Linux. Perintah unduhan dan validasi SHA-256 diuji melalui PowerShell 7 di Linux, termasuk pemakaian ulang file yang sudah ada. |

Lingkungan pengujian menggunakan Linux. Eksekusi .bat di cmd.exe, pembukaan browser Windows, driver USB dan ESP32 fisik belum diuji. Gunakan UJI.bat di masing-masing laptop untuk memeriksa komunikasi sebelum presentasi. Catatan pengujian dan gambar lain dari tim di repositori merupakan dokumentasi terpisah.

## Mengulangi build di Ubuntu 24.04 dengan ROS 2 Jazzy

Gunakan [panduan instalasi Ubuntu](installation_guide.md) jika belum memiliki ROS 2 Jazzy, colcon, dan python3-serial. Buka terminal di folder utama proyek.

~~~bash
source /opt/ros/jazzy/setup.bash
python3 tests/test_nurse_call.py
cd ros2_ws
colcon build --packages-select nurse_call
source install/setup.bash
ros2 pkg executables nurse_call
ros2 run nurse_call monitor
~~~

Buka terminal kedua di folder utama.

~~~bash
source /opt/ros/jazzy/setup.bash
source ros2_ws/install/setup.bash
ros2 run nurse_call input_node --ros-args -p sim:=true
~~~

Buka [monitor](http://127.0.0.1:8765/). Di terminal ketiga, gunakan perintah berikut untuk mengamati topik.

~~~bash
source /opt/ros/jazzy/setup.bash
ros2 node list
ros2 topic info /nurse_call
ros2 topic echo --once /nurse_call
~~~

Hentikan kedua node dengan Ctrl+C. Untuk mengulang uji integrasi launcher di Linux, jalankan perintah berikut dari folder utama setelah menghentikan monitor sebelumnya.

~~~bash
source /opt/ros/jazzy/setup.bash
python3 jalankan.py uji
~~~
