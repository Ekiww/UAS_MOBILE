# Expense Tracker

Expense Tracker adalah aplikasi mobile berbasis Flutter untuk mencatat, mengelola, dan memantau pengeluaran harian pengguna. Aplikasi ini menggunakan SQLite lokal untuk menyimpan data transaksi secara permanen, serta menampilkan ringkasan dan grafik pengeluaran per kategori.

## Fitur utama

- Dashboard dengan total pengeluaran dan ringkasan bulan ini
- Form tambah pengeluaran dengan validasi input
- Riwayat transaksi yang tersusun dari terbaru ke terlama
- Filter tanggal: hari ini, 7 hari terakhir, bulan ini, dan rentang kustom
- Hapus transaksi dengan dialog konfirmasi
- Grafik pengeluaran per kategori menggunakan `fl_chart`
- Data disimpan di SQLite dan tetap tersedia setelah aplikasi ditutup
- UI dark mode dengan konsep modern dan minimalis

## Teknologi

- Flutter
- Dart
- SQLite (`sqflite`)
- `fl_chart`
- `intl`

## Struktur proyek

- `lib/main.dart` — entry point aplikasi dan navigasi utama
- `lib/models/expense.dart` — model data transaksi dan kategori
- `lib/database/database_helper.dart` — pengelolaan database SQLite
- `lib/services/expense_service.dart` — logika bisnis dan state aplikasi
- `lib/screens/` — halaman Home, Riwayat, dan Statistik
- `lib/widgets/` — komponen reusable seperti form tambah pengeluaran dan chart

## Cara menjalankan

1. Pastikan Flutter sudah terinstal di komputer.
2. Buka terminal di folder project.
3. Jalankan perintah:

```bash
flutter pub get
flutter run
```

Untuk perangkat desktop Windows, bisa juga dijalankan dengan:

```bash
flutter run -d windows
```

## Pengujian fitur utama

- Tambah transaksi: buka tombol + Tambah di dashboard, isi form, lalu simpan.
- Dashboard otomatis memperbarui total dan daftar transaksi terbaru.
- Riwayat: buka tab Riwayat dan pilih filter tanggal yang diinginkan.
- Hapus transaksi: tekan ikon delete pada transaksi, lalu konfirmasi.
- Statistik: buka tab Statistik untuk melihat grafik dan total per kategori.
- Data persistensi: tutup aplikasi lalu buka kembali untuk memastikan data masih ada.

## Catatan

Aplikasi sudah dilengkapi dengan data contoh awal untuk demonstrasi selama database masih kosong. Pengguna dapat menambahkan transaksi baru secara mandiri sesuai kebutuhan.
