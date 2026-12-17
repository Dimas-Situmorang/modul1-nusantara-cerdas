import 'package:material_ui/material_ui.dart';

class PanelLaporanWarga extends StatefulWidget {
  const PanelLaporanWarga({super.key});

  @override
  State<PanelLaporanWarga> createState() => _PanelLaporanWargaState();
}

class _PanelLaporanWargaState extends State<PanelLaporanWarga> {
  int _jumlahLaporan = 0;

  String get _statusPelayanan {
    if (_jumlahLaporan < 5) return 'Pelayanan Lancar';
    if (_jumlahLaporan <= 10) return 'Pelayanan Sibuk';
    return 'Perlu Penambahan Petugas';
  }

  String get _keteranganStatus {
    if (_jumlahLaporan < 5) {
      return 'Jumlah laporan masih terkendali. Petugas dapat menangani antrean.';
    }
    if (_jumlahLaporan <= 10) {
      return 'Antrean meningkat. Pantau laporan yang masuk secara berkala.';
    }
    return 'Antrean tinggi. Pertimbangkan penambahan petugas pelayanan.';
  }

  Color get _warnaStatus {
    if (_jumlahLaporan < 5) return const Color(0xFF16835D);
    if (_jumlahLaporan <= 10) return const Color(0xFFB7791F);
    return const Color(0xFFC2413A);
  }

  IconData get _ikonStatus {
    if (_jumlahLaporan < 5) return Icons.check_circle_rounded;
    if (_jumlahLaporan <= 10) return Icons.pending_actions_rounded;
    return Icons.warning_rounded;
  }

  void _tambahLaporan() {
    setState(() {
      _jumlahLaporan++;
    });
  }

  void _selesaikanLaporan() {
    if (_jumlahLaporan == 0) return;

    setState(() {
      _jumlahLaporan--;
    });
  }

  void _resetHarian() {
    setState(() {
      _jumlahLaporan = 0;
    });
  }

  @override
  Widget build(BuildContext context) {
    final colors = Theme.of(context).colorScheme;

    return Card(
      margin: EdgeInsets.zero,
      color: Colors.white,
      elevation: 0,
      shape: RoundedRectangleBorder(
        borderRadius: BorderRadius.circular(24),
        side: BorderSide(color: colors.outlineVariant.withValues(alpha: 0.65)),
      ),
      child: Padding(
        padding: const EdgeInsets.all(22),
        child: Column(
          crossAxisAlignment: CrossAxisAlignment.start,
          children: [
            Row(
              children: [
                Container(
                  width: 48,
                  height: 48,
                  decoration: BoxDecoration(
                    color: colors.primaryContainer,
                    borderRadius: BorderRadius.circular(16),
                  ),
                  child: Icon(
                    Icons.assignment_rounded,
                    color: colors.primary,
                    size: 25,
                  ),
                ),
                const SizedBox(width: 14),
                Expanded(
                  child: Column(
                    crossAxisAlignment: CrossAxisAlignment.start,
                    children: [
                      Text(
                        'Laporan Warga',
                        style:
                            Theme.of(context).textTheme.titleLarge?.copyWith(
                                  fontWeight: FontWeight.w800,
                                  color: const Color(0xFF172B4D),
                                ),
                      ),
                      const SizedBox(height: 3),
                      const Text(
                        'Ringkasan laporan yang masuk hari ini',
                        style: TextStyle(
                          color: Color(0xFF66758A),
                          fontSize: 13,
                        ),
                      ),
                    ],
                  ),
                ),
              ],
            ),
            const SizedBox(height: 22),
            Row(
              crossAxisAlignment: CrossAxisAlignment.end,
              children: [
                AnimatedSwitcher(
                  duration: const Duration(milliseconds: 180),
                  child: Text(
                    _jumlahLaporan.toString(),
                    key: ValueKey<int>(_jumlahLaporan),
                    style: Theme.of(context).textTheme.displayMedium?.copyWith(
                          fontWeight: FontWeight.w800,
                          color: const Color(0xFF172B4D),
                          height: 1,
                        ),
                  ),
                ),
                const SizedBox(width: 10),
                const Padding(
                  padding: EdgeInsets.only(bottom: 5),
                  child: Text(
                    'laporan',
                    style: TextStyle(
                      color: Color(0xFF66758A),
                      fontWeight: FontWeight.w600,
                    ),
                  ),
                ),
              ],
            ),
            const SizedBox(height: 16),
            Container(
              width: double.infinity,
              padding: const EdgeInsets.all(14),
              decoration: BoxDecoration(
                color: _warnaStatus.withValues(alpha: 0.08),
                borderRadius: BorderRadius.circular(16),
                border: Border.all(color: _warnaStatus.withValues(alpha: 0.2)),
              ),
              child: Row(
                crossAxisAlignment: CrossAxisAlignment.start,
                children: [
                  Icon(_ikonStatus, color: _warnaStatus, size: 21),
                  const SizedBox(width: 9),
                  Expanded(
                    child: Column(
                      crossAxisAlignment: CrossAxisAlignment.start,
                      children: [
                        Text(
                          _statusPelayanan,
                          style: TextStyle(
                            color: _warnaStatus,
                            fontWeight: FontWeight.w800,
                          ),
                        ),
                        const SizedBox(height: 3),
                        Text(
                          _keteranganStatus,
                          style: const TextStyle(
                            color: Color(0xFF66758A),
                            fontSize: 12.5,
                            height: 1.35,
                          ),
                        ),
                      ],
                    ),
                  ),
                ],
              ),
            ),
            const SizedBox(height: 18),
            Wrap(
              spacing: 8,
              runSpacing: 8,
              children: [
                FilledButton.icon(
                  onPressed: _tambahLaporan,
                  icon: const Icon(Icons.add_rounded),
                  label: const Text('Laporan Masuk'),
                ),
                OutlinedButton.icon(
                  onPressed: _jumlahLaporan == 0 ? null : _selesaikanLaporan,
                  icon: const Icon(Icons.done_rounded),
                  label: const Text('Laporan Selesai'),
                ),
                TextButton.icon(
                  onPressed: _jumlahLaporan == 0 ? null : _resetHarian,
                  icon: const Icon(Icons.refresh_rounded),
                  label: const Text('Reset Harian'),
                ),
              ],
            ),
          ],
        ),
      ),
    );
  }
}
