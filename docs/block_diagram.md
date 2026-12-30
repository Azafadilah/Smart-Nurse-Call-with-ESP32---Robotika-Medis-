# Diagram Blok Smart Nurse Call System

[Kembali ke halaman utama](../README.md)

## 1. Tujuan diagram
Diagram memperlihatkan jalur data dari tombol sampai layar perawat.

## 2. Diagram blok
```mermaid
flowchart LR
 A["Tombol BOOT"] -->|GPIO0| B["ESP32"]
 B -->|USB 115200 baud| C["Publisher /nurse_input"]
 C -->|/nurse_call| D["Subscriber /nurse_monitor"]
 D -->|HTTP lokal| E["Dashboard"]
```

## 3. Fungsi setiap blok
### 3.1 Input
BOOT pada ESP32 klasik dibaca sebagai LOW ketika ditekan dan HIGH ketika dilepas.

### 3.2 Pengukuran
Firmware menghitung selisih waktu lepas dan tekan dalam milidetik. Perubahan harus stabil selama 30 ms.

### 3.3 Komunikasi
Publisher memeriksa format pesan serial dan meneruskannya melalui topic /nurse_call.

### 3.4 Pemrosesan dan output
Subscriber mengklasifikasikan panggilan. Browser menampilkan antrean, waktu penerimaan, status dan riwayat.

## 4. Contoh aliran data
### 4.1 Tombol ditekan selama 3,5 detik
ESP32 mengirim CALL:3500 setelah tombol dilepas. Subscriber memilih kategori Butuh bantuan.

### 4.2 Perawat menerima panggilan
Tombol Terima panggilan mengubah status menjadi Diterima. Tandai selesai mengeluarkannya dari antrean aktif dan mempertahankan catatan di tabel.
