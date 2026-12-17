# Catatan prompt dan penggunaan AI

Modul 1 meminta prompt AI yang digunakan dilampirkan serta kode yang tidak dapat dijelaskan tidak dimasukkan ke laporan.

## Prompt kerja

Permintaan implementasi yang memicu pengerjaan kode pada sesi ini:

> Please implement the plan.

Rincian fungsional yang dikerjakan berasal dari Soal Praktikum Modul I, halaman 48–50, serta arahan pengguna untuk mulai dari Modul 1 agar hasilnya dapat diaudit. Ringkasan soal di bawah adalah acuan kerja, bukan transkrip verbatim prompt.

## Ringkasan acuan implementasi

Ringkasan prompt tugas yang menjadi acuan implementasi:

> Buat aplikasi Flutter Nusantara Cerdas dengan identitas kota, enam kartu pilar Smart City, dan panel laporan warga. Gunakan KepalaKota dan KartuPilar sebagai widget stateless, PanelLaporanWarga sebagai widget stateful dengan setState(), serta tata letak Scaffold, AppBar, dan SingleChildScrollView. Jumlah laporan tidak boleh negatif; status berubah pada batas kurang dari 5, 5 sampai 10, dan lebih dari 10.

Selain permintaan implementasi di atas, tidak ada prompt yang dikirim ke layanan AI eksternal. Kode dan laporan disusun di sesi Codex ini.

## Bagian yang perlu dapat dijelaskan

- Data pilar berada pada model PilarKota dan diberikan ke KartuPilar.
- KartuPilar dan KepalaKota tidak menyimpan state yang berubah, sehingga menjadi StatelessWidget.
- PanelLaporanWarga menyimpan _jumlahLaporan; setiap perubahan memanggil setState() agar jumlah dan status dibangun ulang.
- Tombol selesai dinonaktifkan ketika jumlah nol dan method-nya juga melindungi batas bawah.
- LayoutBuilder memilih jumlah kolom, sementara SingleChildScrollView mengizinkan halaman bergerak pada layar sempit.
