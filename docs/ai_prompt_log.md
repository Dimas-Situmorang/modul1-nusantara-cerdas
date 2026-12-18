# Catatan prompt dan penggunaan AI

Modul 1 meminta prompt AI yang digunakan dilampirkan serta kode yang tidak dapat dijelaskan tidak dimasukkan ke laporan. Aplikasi dan laporan pada repositori ini dikerjakan dengan bantuan Codex (asisten AI OpenAI) dalam sesi pengerjaan ini.

## Cakupan bantuan

Codex membantu membaca instruksi modul, menyusun dan mengubah kode Flutter, meninjau hasil build dan analisis, serta menyiapkan laporan dan dokumentasi. Pengguna menyediakan modul dan memberi arahan ruang lingkup serta format. Catatan ini bukan bukti bahwa mahasiswa telah memahami seluruh kode; setiap bagian tetap perlu dipelajari dan diverifikasi oleh mahasiswa.

## Prompt kerja

Prompt implementasi utama yang tersimpan verbatim pada sesi ini:

> Please implement the plan.

Arahan lain dalam percakapan juga mengatur urutan modul, format laporan, bukti CodeSnap, tautan GitHub, dan audit. Ringkasan soal di bawah berasal dari Soal Praktikum Modul I, halaman 48–50; ringkasan tersebut bukan transkrip prompt verbatim.

Catatan ini merangkum prompt implementasi utama yang dapat diidentifikasi dari sesi, bukan ekspor verbatim lengkap seluruh percakapan Codex. Jika dosen meminta seluruh prompt, lampirkan ekspor percakapan lengkap dari akun yang digunakan.

## Ringkasan acuan implementasi

Ringkasan prompt tugas yang menjadi acuan implementasi:

> Buat aplikasi Flutter Nusantara Cerdas dengan identitas kota, enam kartu pilar Smart City, dan panel laporan warga. Gunakan KepalaKota dan KartuPilar sebagai widget stateless, PanelLaporanWarga sebagai widget stateful dengan setState(), serta tata letak Scaffold, AppBar, dan SingleChildScrollView. Jumlah laporan tidak boleh negatif; status berubah pada batas kurang dari 5, 5 sampai 10, dan lebih dari 10.

Selain permintaan implementasi di atas, tidak ada prompt yang dikirim ke layanan AI eksternal. Kode dan laporan disusun di sesi Codex ini.

## Bagian yang perlu dipelajari dan dapat dijelaskan

- Data pilar berada pada model PilarKota dan diberikan ke KartuPilar.
- KartuPilar dan KepalaKota tidak menyimpan state yang berubah, sehingga menjadi StatelessWidget.
- PanelLaporanWarga menyimpan _jumlahLaporan; setiap perubahan memanggil setState() agar jumlah dan status dibangun ulang.
- Tombol selesai dinonaktifkan ketika jumlah nol dan method-nya juga melindungi batas bawah.
- LayoutBuilder memilih jumlah kolom, sementara SingleChildScrollView mengizinkan halaman bergerak pada layar sempit.
