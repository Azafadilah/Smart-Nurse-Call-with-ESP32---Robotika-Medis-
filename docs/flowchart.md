# Flowchart Sistem

[Kembali ke halaman utama](../README.md)

## 1. Pembacaan tombol
### 1.1 Inisialisasi dan pengukuran
```mermaid
flowchart TD
 A["Aktifkan GPIO0 dan serial"] --> B{"BOOT ditekan stabil?"}
 B -->|Tidak| B
 B -->|Ya| C["Catat waktu tekan"]
 C --> D{"Sudah dilepas stabil?"}
 D -->|Tidak| D
 D -->|Ya| E["Hitung durasi"]
 E --> F{"Minimal 50 ms?"}
 F -->|Tidak| B
 F -->|Ya| G["Kirim CALL dan durasi"]
 G --> B
```

### 1.2 Pemeriksaan koneksi
Firmware juga mengirim PING setiap detik, termasuk saat tombol ditahan.

## 2. Klasifikasi dan antrean
### 2.1 Pengambilan keputusan
```mermaid
flowchart TD
 A["Pesan CALL valid"] --> B{"Lebih dari 5000 ms?"}
 B -->|Ya| C["Darurat"]
 B -->|Tidak| D{"Minimal 2000 ms?"}
 D -->|Ya| E["Butuh bantuan"]
 D -->|Tidak| F["Panggilan biasa"]
 C --> G["Urutkan prioritas lalu nomor"]
 E --> G
 F --> G
 G --> H["Tampilkan panggilan teratas"]
```

### 2.2 Perubahan status
Menunggu → Diterima → Selesai. Panggilan baru dapat masuk selama operator menangani panggilan sebelumnya.
