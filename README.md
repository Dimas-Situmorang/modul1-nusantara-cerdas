# Nusantara Cerdas — Modul 1

Purwarupa dasbor enam pilar Smart City untuk tugas Modul 1 PPBL.

## Fitur

- Identitas Kota Nusantara dengan semboyan dan ikon kota.
- Enam kartu pilar Smart City.
- Panel laporan warga dengan tombol Laporan Masuk, Laporan Selesai, dan Reset Harian.
- Status layanan: Pelayanan Lancar (<5), Pelayanan Sibuk (5–10), dan Perlu Penambahan Petugas (>10).
- Tampilan responsif yang dapat digulir pada layar sempit.

## Menjalankan aplikasi

Prasyarat yang tercatat saat pengerjaan: Flutter 3.50.2 dan Dart 3.14.2.

Perintah: flutter pub get, flutter analyze, flutter run.

Nama proyek Flutter: nusantara_cerdas_707012400086.

Repositori GitHub publik: https://github.com/Dimas-Situmorang/modul1-nusantara-cerdas

## Struktur kode

- lib/models/pilar_kota.dart menyimpan data satu pilar.
- lib/widgets/kartu_pilar.dart menampilkan satu kartu pilar sebagai StatelessWidget.
- lib/widgets/kepala_kota.dart menampilkan identitas kota sebagai StatelessWidget.
- lib/widgets/panel_laporan.dart mengelola jumlah laporan dengan StatefulWidget dan setState().
- lib/pages/halaman_utama.dart menyusun dasbor.
- lib/main.dart menyiapkan tema dan menjalankan aplikasi.

## Laporan

Laporan PDF dan bukti tangkapan layar berada di output/pdf dan docs/screenshots.
