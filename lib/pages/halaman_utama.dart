import 'package:material_ui/material_ui.dart';

import '../models/pilar_kota.dart';
import '../widgets/kartu_pilar.dart';
import '../widgets/kepala_kota.dart';
import '../widgets/panel_laporan.dart';

class HalamanUtama extends StatelessWidget {
  const HalamanUtama({super.key});

  static const List<PilarKota> _pilarPilar = [
    PilarKota(
      nama: 'Smart Governance',
      deskripsi: 'Layanan publik yang transparan, cepat, dan mudah diakses.',
      ikon: Icons.account_balance_rounded,
      warna: Color(0xFF1769AA),
    ),
    PilarKota(
      nama: 'Smart Economy',
      deskripsi: 'Mendorong usaha lokal dan pertumbuhan ekonomi digital.',
      ikon: Icons.trending_up_rounded,
      warna: Color(0xFF0F766E),
    ),
    PilarKota(
      nama: 'Smart Living',
      deskripsi: 'Mendukung kesehatan, pendidikan, dan kenyamanan warga.',
      ikon: Icons.favorite_rounded,
      warna: Color(0xFFBC4D83),
    ),
    PilarKota(
      nama: 'Smart Mobility',
      deskripsi: 'Membantu perjalanan kota menjadi aman dan efisien.',
      ikon: Icons.directions_transit_rounded,
      warna: Color(0xFF7356C7),
    ),
    PilarKota(
      nama: 'Smart Environment',
      deskripsi: 'Menjaga lingkungan melalui pemantauan dan aksi bersama.',
      ikon: Icons.eco_rounded,
      warna: Color(0xFF388E57),
    ),
    PilarKota(
      nama: 'Smart People',
      deskripsi: 'Menguatkan literasi, kreativitas, dan partisipasi warga.',
      ikon: Icons.groups_rounded,
      warna: Color(0xFFCF7A25),
    ),
  ];

  @override
  Widget build(BuildContext context) {
    final colors = Theme.of(context).colorScheme;

    return Scaffold(
      appBar: AppBar(
        titleSpacing: 20,
        title: Row(
          children: [
            Icon(Icons.location_city_rounded, color: colors.primary),
            const SizedBox(width: 9),
            const Text(
              'Nusantara Cerdas',
              style: TextStyle(fontWeight: FontWeight.w800),
            ),
          ],
        ),
        actions: [
          Padding(
            padding: const EdgeInsets.only(right: 16),
            child: Icon(
              Icons.notifications_none_rounded,
              color: colors.onSurfaceVariant,
            ),
          ),
        ],
      ),
      body: SafeArea(
        top: false,
        child: SingleChildScrollView(
          padding: const EdgeInsets.fromLTRB(20, 12, 20, 32),
          child: Center(
            child: ConstrainedBox(
              constraints: const BoxConstraints(maxWidth: 1120),
              child: Column(
                crossAxisAlignment: CrossAxisAlignment.start,
                children: [
                  const KepalaKota(
                    namaKota: 'Kota Nusantara',
                    semboyan: 'Cerdas kotanya, nyaman warganya.',
                    logoKota: Icons.location_city_rounded,
                  ),
                  const SizedBox(height: 28),
                  Text(
                    'Enam Pilar Smart City',
                    style: Theme.of(context).textTheme.headlineSmall?.copyWith(
                          fontWeight: FontWeight.w800,
                          color: const Color(0xFF172B4D),
                        ),
                  ),
                  const SizedBox(height: 6),
                  const Text(
                    'Pantau layanan dan inisiatif yang membangun kota.',
                    style: TextStyle(
                      color: Color(0xFF66758A),
                      fontSize: 14,
                    ),
                  ),
                  const SizedBox(height: 16),
                  LayoutBuilder(
                    builder: (context, constraints) {
                      final columns = constraints.maxWidth >= 900
                          ? 3
                          : constraints.maxWidth >= 560
                              ? 2
                              : 1;
                      final cardHeight =
                          constraints.maxWidth < 560 ? 126.0 : 144.0;

                      return GridView.builder(
                        shrinkWrap: true,
                        physics: const NeverScrollableScrollPhysics(),
                        itemCount: _pilarPilar.length,
                        gridDelegate: SliverGridDelegateWithFixedCrossAxisCount(
                          crossAxisCount: columns,
                          crossAxisSpacing: 12,
                          mainAxisSpacing: 12,
                          mainAxisExtent: cardHeight,
                        ),
                        itemBuilder: (context, index) {
                          final pilar = _pilarPilar[index];
                          return KartuPilar(
                            namaPilar: pilar.nama,
                            ikon: pilar.ikon,
                            deskripsi: pilar.deskripsi,
                            warna: pilar.warna,
                          );
                        },
                      );
                    },
                  ),
                  const SizedBox(height: 28),
                  const PanelLaporanWarga(),
                  const SizedBox(height: 18),
                  Center(
                    child: Text(
                      'Data ringkasan diperbarui melalui interaksi petugas.',
                      style: Theme.of(context).textTheme.bodySmall?.copyWith(
                            color: colors.onSurfaceVariant,
                          ),
                      textAlign: TextAlign.center,
                    ),
                  ),
                ],
              ),
            ),
          ),
        ),
      ),
    );
  }
}
