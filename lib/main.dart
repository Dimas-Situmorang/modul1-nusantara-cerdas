import 'package:material_ui/material_ui.dart';

import 'pages/halaman_utama.dart';

void main() {
  runApp(const NusantaraCerdasApp());
}

class NusantaraCerdasApp extends StatelessWidget {
  const NusantaraCerdasApp({super.key});

  static const Color _primary = Color(0xFF1769AA);
  static const Color _secondary = Color(0xFF0F766E);
  static const Color _canvas = Color(0xFFF4F7FB);

  @override
  Widget build(BuildContext context) {
    final colorScheme = ColorScheme.fromSeed(
      seedColor: _primary,
      secondary: _secondary,
      brightness: Brightness.light,
    );

    return MaterialApp(
      title: 'Nusantara Cerdas',
      debugShowCheckedModeBanner: false,
      theme: ThemeData(
        useMaterial3: true,
        colorScheme: colorScheme,
        scaffoldBackgroundColor: _canvas,
        appBarTheme: const AppBarTheme(
          backgroundColor: _canvas,
          foregroundColor: Color(0xFF172B4D),
          elevation: 0,
          centerTitle: false,
        ),
        textTheme: ThemeData.light().textTheme.apply(
              bodyColor: const Color(0xFF26354D),
              displayColor: const Color(0xFF172B4D),
            ),
      ),
      home: const HalamanUtama(),
    );
  }
}
