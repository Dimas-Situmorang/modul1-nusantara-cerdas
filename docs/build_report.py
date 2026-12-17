from pathlib import Path

from reportlab.lib import colors
from reportlab.lib.enums import TA_CENTER, TA_JUSTIFY, TA_LEFT
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import ParagraphStyle, getSampleStyleSheet
from reportlab.lib.units import mm
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.platypus import (
    Image,
    PageBreak,
    Paragraph,
    Preformatted,
    SimpleDocTemplate,
    Spacer,
    Table,
    TableStyle,
)


ROOT = Path(__file__).resolve().parents[1]
OUTPUT = ROOT / "output" / "pdf" / "Modul1_707012400086_Dimas_Setiawan_Situmorang.pdf"
LOGO = ROOT / "assets" / "telkom-university-logo.png"
SCREENSHOTS = ROOT / "docs" / "screenshots"
REPO_URL = "https://github.com/Dimas-Situmorang/modul1-nusantara-cerdas"

FONT_DIR = Path(r"C:\Windows\Fonts")
pdfmetrics.registerFont(TTFont("Arial", str(FONT_DIR / "arial.ttf")))
pdfmetrics.registerFont(TTFont("Arial-Bold", str(FONT_DIR / "arialbd.ttf")))
pdfmetrics.registerFont(TTFont("Arial-Italic", str(FONT_DIR / "ariali.ttf")))
pdfmetrics.registerFontFamily(
    "Arial", normal="Arial", bold="Arial-Bold", italic="Arial-Italic", boldItalic="Arial-Bold"
)

NAVY = colors.HexColor("#172B4D")
BLUE = colors.HexColor("#1769AA")
TEAL = colors.HexColor("#0F766E")
INK = colors.HexColor("#29384D")
MUTED = colors.HexColor("#61728A")
PALE = colors.HexColor("#F2F6FA")
LINE = colors.HexColor("#D8E0E9")

styles = getSampleStyleSheet()
styles.add(ParagraphStyle(
    name="BodyID", fontName="Arial", fontSize=10.2, leading=15.2,
    textColor=INK, alignment=TA_JUSTIFY, spaceAfter=7,
))
styles.add(ParagraphStyle(
    name="BodyLeft", parent=styles["BodyID"], alignment=TA_LEFT,
))
styles.add(ParagraphStyle(
    name="SmallID", fontName="Arial", fontSize=8.4, leading=12,
    textColor=MUTED, alignment=TA_LEFT,
))
styles.add(ParagraphStyle(
    name="SectionID", fontName="Arial-Bold", fontSize=16, leading=20,
    textColor=NAVY, spaceBefore=9, spaceAfter=9, keepWithNext=True,
))
styles.add(ParagraphStyle(
    name="SubsectionID", fontName="Arial-Bold", fontSize=11.4, leading=15,
    textColor=BLUE, spaceBefore=6, spaceAfter=5, keepWithNext=True,
))
styles.add(ParagraphStyle(
    name="CaptionID", fontName="Arial", fontSize=9, leading=12.2,
    textColor=MUTED, alignment=TA_CENTER, spaceBefore=5,
))
styles.add(ParagraphStyle(
    name="CoverSmall", fontName="Arial-Bold", fontSize=10, leading=15,
    textColor=BLUE, alignment=TA_CENTER, tracking=1.1,
))
styles.add(ParagraphStyle(
    name="CoverTitle", fontName="Arial-Bold", fontSize=20, leading=26,
    textColor=NAVY, alignment=TA_CENTER,
))
styles.add(ParagraphStyle(
    name="CoverProject", fontName="Arial-Bold", fontSize=30, leading=35,
    textColor=BLUE, alignment=TA_CENTER,
))
styles.add(ParagraphStyle(
    name="CoverSubtitle", fontName="Arial", fontSize=13, leading=18,
    textColor=MUTED, alignment=TA_CENTER,
))
styles.add(ParagraphStyle(
    name="CoverLabel", fontName="Arial", fontSize=8.5, leading=12,
    textColor=MUTED, alignment=TA_LEFT,
))
styles.add(ParagraphStyle(
    name="CoverValue", fontName="Arial-Bold", fontSize=10.5, leading=14,
    textColor=NAVY, alignment=TA_LEFT,
))
styles.add(ParagraphStyle(
    name="CodeID", fontName="Courier", fontSize=7.35, leading=9.7,
    textColor=colors.HexColor("#E6EDF7"), leftIndent=0, rightIndent=0,
))
styles.add(ParagraphStyle(
    name="TableHead", fontName="Arial-Bold", fontSize=8.5, leading=11,
    textColor=colors.white, alignment=TA_LEFT,
))
styles.add(ParagraphStyle(
    name="TableBody", fontName="Arial", fontSize=8.2, leading=11.2,
    textColor=INK, alignment=TA_LEFT,
))


def p(text, style="BodyID"):
    return Paragraph(text, styles[style])


def section(title):
    return p(title, "SectionID")


def subsection(title):
    return p(title, "SubsectionID")


def code(text):
    block = Preformatted(text.strip("\n"), styles["CodeID"], maxLineLength=88)
    table = Table([[block]], colWidths=[483])
    table.setStyle(TableStyle([
        ("BACKGROUND", (0, 0), (-1, -1), colors.HexColor("#172B4D")),
        ("BOX", (0, 0), (-1, -1), 0.4, colors.HexColor("#263E62")),
        ("LEFTPADDING", (0, 0), (-1, -1), 11),
        ("RIGHTPADDING", (0, 0), (-1, -1), 11),
        ("TOPPADDING", (0, 0), (-1, -1), 9),
        ("BOTTOMPADDING", (0, 0), (-1, -1), 9),
    ]))
    return table


def bullet(text):
    return p(f"<font color='{BLUE.hexval()}'><b>•</b></font>&nbsp;&nbsp;{text}", "BodyLeft")


def draw_cover(canvas, doc):
    width, height = A4
    canvas.saveState()
    canvas.setFillColor(PALE)
    canvas.rect(0, 0, width, height, stroke=0, fill=1)
    canvas.setFillColor(NAVY)
    canvas.rect(0, height - 18 * mm, width, 18 * mm, stroke=0, fill=1)
    canvas.setFillColor(BLUE)
    canvas.rect(0, 0, width, 8 * mm, stroke=0, fill=1)
    canvas.setFillColor(TEAL)
    canvas.circle(width - 10 * mm, height - 28 * mm, 22 * mm, stroke=0, fill=1)
    canvas.setFillColor(colors.HexColor("#D9EAF5"))
    canvas.circle(8 * mm, 28 * mm, 30 * mm, stroke=0, fill=1)
    canvas.restoreState()


def draw_page(canvas, doc):
    width, height = A4
    canvas.saveState()
    canvas.setFillColor(NAVY)
    canvas.setFont("Arial-Bold", 8)
    canvas.drawString(19 * mm, height - 14 * mm, "PPBL  /  MODUL 1")
    canvas.setFillColor(MUTED)
    canvas.setFont("Arial", 8)
    canvas.drawRightString(width - 19 * mm, height - 14 * mm, "NUSANTARA CERDAS")
    canvas.setStrokeColor(LINE)
    canvas.setLineWidth(0.6)
    canvas.line(19 * mm, height - 17 * mm, width - 19 * mm, height - 17 * mm)
    canvas.line(19 * mm, 13 * mm, width - 19 * mm, 13 * mm)
    canvas.setFont("Arial", 8)
    canvas.setFillColor(MUTED)
    canvas.drawString(19 * mm, 8 * mm, "Dimas Setiawan Situmorang  •  707012400086")
    canvas.drawRightString(width - 19 * mm, 8 * mm, f"{doc.page - 1}")
    canvas.restoreState()


def add_screenshot(story, filename, number, title, explanation):
    story.append(PageBreak())
    story.append(section("5. Hasil dan Dokumentasi Program" if number == 1 else f"Bukti {number}"))
    story.append(p(title, "SubsectionID"))
    img = Image(str(SCREENSHOTS / filename))
    img._restrictSize(350, 617)
    img.hAlign = "CENTER"
    story.append(img)
    story.append(p(f"Gambar {number}. {explanation}", "CaptionID"))


def make_report():
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    doc = SimpleDocTemplate(
        str(OUTPUT), pagesize=A4,
        rightMargin=19 * mm, leftMargin=19 * mm,
        topMargin=23 * mm, bottomMargin=20 * mm,
        title="Laporan Praktikum Modul 1 - Nusantara Cerdas",
        author="Dimas Setiawan Situmorang",
        subject="Dasbor Pilar Smart City Kota Nusantara",
    )
    story = []

    # Sampul
    story += [Spacer(1, 19 * mm), Image(str(LOGO), width=34 * mm, height=34 * mm), Spacer(1, 6 * mm)]
    story += [p("TELKOM UNIVERSITY", "CoverSmall"), Spacer(1, 1 * mm)]
    story += [p("SISTEM INFORMASI KOTA CERDAS  •  SIKC 48-03", "SmallID"), Spacer(1, 15 * mm)]
    story += [p("LAPORAN PRAKTIKUM MODUL 1", "CoverTitle"), Spacer(1, 3 * mm)]
    story += [p("DASHBOARD PILAR SMART CITY", "CoverProject"), Spacer(1, 3 * mm)]
    story += [p("NUSANTARA CERDAS", "CoverSubtitle"), Spacer(1, 13 * mm)]
    identity = Table([
        [p("NAMA", "CoverLabel"), p("Dimas Setiawan Situmorang", "CoverValue")],
        [p("NIM", "CoverLabel"), p("707012400086", "CoverValue")],
        [p("KELAS", "CoverLabel"), p("SIKC 48-03", "CoverValue")],
        [p("MATA KULIAH", "CoverLabel"), p("Pemrograman Perangkat Bergerak Lanjut", "CoverValue")],
        [p("DOSEN PENGAMPU", "CoverLabel"), p("Mohammad As'ad Rosyadi, S. Pd., M.T.", "CoverValue")],
    ], colWidths=[39 * mm, 110 * mm], hAlign="CENTER")
    identity.setStyle(TableStyle([
        ("BACKGROUND", (0, 0), (-1, -1), colors.white),
        ("BOX", (0, 0), (-1, -1), 0.8, LINE),
        ("INNERGRID", (0, 0), (-1, -1), 0.35, LINE),
        ("VALIGN", (0, 0), (-1, -1), "MIDDLE"),
        ("LEFTPADDING", (0, 0), (-1, -1), 11),
        ("RIGHTPADDING", (0, 0), (-1, -1), 11),
        ("TOPPADDING", (0, 0), (-1, -1), 8),
        ("BOTTOMPADDING", (0, 0), (-1, -1), 8),
    ]))
    story += [identity, Spacer(1, 14 * mm), p("TAHUN AKADEMIK 2026–2027", "CoverSmall"), PageBreak()]

    # 2. Tujuan
    story += [section("2. Tujuan Praktikum"),
              p("Praktikum ini bertujuan membangun antarmuka Flutter yang menyajikan enam pilar Smart City secara jelas dan nyaman dibaca. Melalui aplikasi ini, saya menerapkan widget stateless untuk informasi tetap, widget stateful untuk jumlah laporan warga yang berubah, serta menyusun halaman yang dapat digulir pada layar ponsel."),
              p("Tujuan lainnya adalah memahami cara setState() memperbarui tampilan berdasarkan data, menjaga penghitung laporan agar tidak bernilai negatif, dan menerapkan tema warna serta jarak yang konsisten.")]

    # 3. Alat dan bahan
    story += [section("3. Alat dan Bahan"), subsection("Perangkat keras"),
              bullet("Laptop ASUS TUF Gaming A15 FA507UV, AMD Ryzen 9 8945H (8 core/16 thread), RAM terdeteksi 15,3 GB."),
              bullet("Emulator Android API 36 (Android 16) dengan profil perangkat 1080 × 1920 piksel."),
              subsection("Perangkat lunak"),
              bullet("Windows 11 25H2."),
              bullet("Flutter SDK 3.50.2 stable dan Dart SDK 3.14.2."),
              bullet("Android SDK Platform 36.0.0, Android Emulator 37.3.10.0, dan JDK 25.0.4 dari Android Studio."),
              bullet("Git 2.56.1.windows.2 untuk pengelolaan repositori."),
              p("Versi di atas dicatat dari perangkat saat aplikasi dibuat dan dijalankan.", "SmallID")]

    # 4. Langkah praktikum
    story += [section("4. Langkah-Langkah Praktikum"),
              subsection("4.1 Membuat proyek Flutter"),
              p("Proyek dibuat dengan nama sesuai format modul, yaitu nusantara_cerdas_707012400086. Struktur kode kemudian dibagi menjadi model pilar, widget, dan halaman utama agar masing-masing bagian mudah dibaca."),
              code("flutter create --org id.ac.telkomuniversity --project-name nusantara_cerdas_707012400086 nusantara_cerdas_707012400086"),
              subsection("4.2 Membuat data enam pilar dan KartuPilar"),
              p("Setiap data pilar berisi nama, ikon, deskripsi singkat, dan warna. KartuPilar menerima nilai tersebut melalui parameter konstruktor. Karena isi kartu tidak berubah selama aplikasi berjalan, widget ini menggunakan StatelessWidget."),
              code("""
class KartuPilar extends StatelessWidget {
  const KartuPilar({
    super.key,
    required this.namaPilar,
    required this.ikon,
    required this.deskripsi,
    required this.warna,
  });

  final String namaPilar;
  final IconData ikon;
  final String deskripsi;
  final Color warna;
}
"""),
              p("Enam pilar yang ditampilkan adalah Smart Governance, Smart Economy, Smart Living, Smart Mobility, Smart Environment, dan Smart People.")]

    story += [subsection("4.3 Membuat KepalaKota"),
              p("KepalaKota juga menggunakan StatelessWidget karena nama kota, semboyan, dan ikon identitas bersifat tetap. Bagian ini ditampilkan sebagai kartu gradasi di atas daftar pilar."),
              code("""
class KepalaKota extends StatelessWidget {
  const KepalaKota({
    super.key,
    required this.namaKota,
    required this.semboyan,
    required this.logoKota,
  });
}
""")]

    story += [subsection("4.4 Mengelola laporan warga dengan state"),
              p("PanelLaporanWarga menyimpan penghitung sebagai state. Tombol masuk menambah satu laporan, tombol selesai mengurangi satu laporan setelah memeriksa batas nol, dan reset mengembalikan hitungan ke nol. Perubahan state dijalankan di dalam setState()."),
              code("""
void _tambahLaporan() {
  setState(() { _jumlahLaporan++; });
}

void _selesaikanLaporan() {
  if (_jumlahLaporan == 0) return;
  setState(() { _jumlahLaporan--; });
}

String get _statusPelayanan {
  if (_jumlahLaporan < 5) return 'Pelayanan Lancar';
  if (_jumlahLaporan <= 10) return 'Pelayanan Sibuk';
  return 'Perlu Penambahan Petugas';
}
"""),
              p("Tombol Laporan Selesai dan Reset Harian juga dinonaktifkan pada nilai nol. Pemeriksaan pada method penyelesaian tetap menjadi pengaman tambahan apabila method dipanggil dari tempat lain.")]

    story += [subsection("4.5 Menyusun halaman dan tema"),
              p("Halaman utama menggunakan Scaffold dan AppBar berjudul Nusantara Cerdas. SingleChildScrollView membungkus konten agar tetap dapat digulir pada layar kecil. Column menyusun bagian dari atas ke bawah, Row menyusun ikon dan teks secara mendatar, dan GridView dengan LayoutBuilder menampilkan kartu dalam satu sampai tiga kolom sesuai lebar layar."),
              code("""
return MaterialApp(
  title: 'Nusantara Cerdas',
  theme: ThemeData(
    useMaterial3: true,
    colorScheme: colorScheme,
    scaffoldBackgroundColor: const Color(0xFFF4F7FB),
  ),
  home: const HalamanUtama(),
);
"""),
              p("Warna utama biru dan teal ditetapkan di main.dart melalui ThemeData dan ColorScheme. Padding serta SizedBox mengatur ruang antarelemen, sementara Card dan Container menggunakan sudut membulat agar informasi mudah dipindai.")]

    story += [subsection("4.6 Menjalankan aplikasi"),
              p("Aplikasi dijalankan pada emulator Android 16 (API 36). Pengujian manual dilakukan dengan menaikkan penghitung ke 5 dan 11, mengurangi 11 menjadi 10, lalu menjalankan reset dan mencoba tombol selesai saat hitungan nol.")]

    # 5. Dokumentasi
    story += [section("5. Hasil dan Dokumentasi Program"),
              p("Aplikasi berhasil dijalankan di emulator. Tangkapan layar berikut menunjukkan halaman awal, panel laporan, serta perubahan status pada batas yang ditentukan di modul.")]
    add_screenshot(story, "01-tampilan-awal.png", 1, "Tampilan awal dasbor", "Nama program, identitas Kota Nusantara, dan tiga kartu pilar pertama.")
    add_screenshot(story, "02-panel-laporan-awal.png", 2, "Panel laporan pada nilai awal", "Panel menunjukkan 0 laporan, status Pelayanan Lancar, dan tombol penyelesaian yang nonaktif.")
    add_screenshot(story, "03-status-5-laporan.png", 3, "Status saat jumlah mencapai lima", "Pada 5 laporan, status berubah menjadi Pelayanan Sibuk.")
    add_screenshot(story, "04-status-11-laporan.png", 4, "Status saat jumlah melebihi sepuluh", "Pada 11 laporan, status berubah menjadi Perlu Penambahan Petugas.")
    add_screenshot(story, "05-status-10-laporan.png", 5, "Satu laporan selesai ditangani", "Jumlah turun dari 11 menjadi 10 dan status kembali ke Pelayanan Sibuk.")
    add_screenshot(story, "06-reset-tetap-nol.png", 6, "Reset dan perlindungan batas bawah", "Reset mengembalikan hitungan ke 0; menekan tombol selesai yang nonaktif tidak membuat nilai menjadi negatif.")

    # 6. Analisis
    story += [PageBreak(), section("6. Analisis dan Pembahasan"),
              subsection("Pemilihan jenis widget"),
              p("KepalaKota dan KartuPilar menampilkan data yang tetap, sehingga tidak membutuhkan penyimpanan state lokal. StatelessWidget membuat tujuan keduanya jelas: menerima data lalu menggambarkannya. PanelLaporanWarga memerlukan StatefulWidget karena jumlah laporan berubah setiap kali tombol ditekan."),
              p("setState() memberi tahu Flutter bahwa nilai pada state telah berubah dan bagian widget yang bergantung pada nilai tersebut perlu dibangun ulang. Getter status membaca jumlah terbaru, sehingga teks, warna, dan ikon status selalu sejalan dengan hitungan.") ,
              subsection("Susunan layar dan styling"),
              p("Column menyusun identitas kota, judul pilar, kisi kartu, dan panel laporan secara vertikal. Row dipakai di dalam kartu untuk menempatkan ikon di samping informasi. Wrap membantu tombol berpindah baris ketika lebar layar terbatas. SingleChildScrollView menjaga isi halaman tetap dapat dijangkau pada layar ponsel."),
              p("Tema biru dan teal menjadi pengikat visual. Jarak diterapkan dengan Padding dan SizedBox, sedangkan Card, Container, dan BorderRadius membedakan kelompok informasi. Status juga memakai warna hijau, jingga, dan merah agar perbedaan tingkat layanan dapat dikenali dengan cepat.") ,
              subsection("Galat dan perbaikannya"),
              bullet("Saat analisis awal, berkas uji contoh bawaan Flutter masih merujuk ke MyApp dan pustaka yang tidak dipakai proyek ini. Berkas scaffold tersebut dihapus agar tidak menyisakan uji yang rusak dan tidak relevan."),
              bullet("Flutter 3.50.2 menandai impor package:flutter/material.dart sebagai deprecated. Impor diganti ke package:material_ui/material_ui.dart dan dependensi SDK ditambahkan; flutter analyze kemudian selesai tanpa masalah."),
              p("Pemeriksaan akhir: flutter analyze melaporkan 'No issues found'. Build debug Android berhasil, aplikasi terpasang di emulator, dan alur tombol diamati langsung. Pengujian batas dilakukan secara manual melalui emulator, bukan melalui automated test.") ,
              subsection("Keterkaitan dengan Smart City"),
              p("Dasbor merangkum enam pilar Smart City dengan deskripsi satu kalimat per pilar. Panel laporan memberi contoh pemantauan antrean layanan publik: hitungan masuk, penyelesaian, dan reset harian dapat diamati bersama indikator status. Dengan demikian, purwarupa menghubungkan konsep Smart Governance dengan informasi lintas pilar yang mudah dilihat warga.")]

    # 7. Kesimpulan
    story += [section("7. Kesimpulan"),
              p("Praktikum Modul 1 menghasilkan aplikasi Flutter Nusantara Cerdas yang menampilkan identitas kota, enam kartu pilar Smart City, dan panel laporan warga. Informasi tetap dibangun dengan StatelessWidget, sedangkan penghitung laporan memakai StatefulWidget dan setState()."),
              p("Status berubah sesuai ambang kurang dari lima, lima sampai sepuluh, dan lebih dari sepuluh laporan. Tombol selesai tidak menurunkan hitungan di bawah nol, reset kembali ke nol, dan halaman dapat digulir pada emulator ponsel. Analisis Flutter serta build Android berhasil.")]

    # 8. Repo and 9. presentation
    story += [section("8. Lampiran: Repositori GitHub"),
              p(f"Kode program dan dokumentasi praktikum tersedia di repositori publik berikut:<br/><link href='{REPO_URL}' color='#1769AA'>{REPO_URL}</link>", "BodyLeft"),
              p("Repositori berisi proyek Flutter, laporan PDF, tangkapan layar, dan catatan prompt AI.", "BodyLeft"),
              section("9. Presentasi Hasil Praktikum"),
              p("Presentasi di kelas belum dilakukan saat laporan ini disusun. Untuk demonstrasi, jalankan aplikasi lalu tunjukkan halaman awal, tekan Laporan Masuk hingga jumlah 5 dan 11, tekan Laporan Selesai untuk kembali ke 10, lalu tekan Reset Harian. Jelaskan mengapa identitas dan kartu pilar stateless, bagaimana setState() memperbarui panel, dan bagian mana yang mencegah nilai negatif.")]

    # Prompt log sebagai lampiran tambahan
    story += [section("Lampiran Tambahan: Catatan Prompt AI"),
              p("Permintaan implementasi yang tercatat dalam percakapan: <i>“Please implement the plan.”</i> Rincian soal dan batas fungsional diambil dari Soal Praktikum Modul I, terutama halaman 48–50; laporan tidak mengklaim kalimat rekonstruksi sebagai transkrip verbatim prompt. Catatan lengkap dan ringkasan acuan implementasi disertakan pada docs/ai_prompt_log.md.")]

    doc.build(story, onFirstPage=draw_cover, onLaterPages=draw_page)
    print(OUTPUT)


if __name__ == "__main__":
    make_report()
