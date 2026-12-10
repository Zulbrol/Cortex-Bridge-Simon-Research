[English / original](../../../docs/privacy-security.md) · [Bahasa Indonesia](../README.md) · [Bahasa](../../README.md)

# Privasi dan keamanan

Ancaman mencakup perangkat LAN tidak tepercaya, penyedia yang disusupi, dokumen berbahaya, perutean tak disengaja, kredensial dicuri, replay permintaan, dan kompromi host. Panduan zero trust NIST [4](references.md) tidak memberi kepercayaan hanya berdasarkan lokasi jaringan.

| Area | Kontrol dan validasi usulan |
|---|---|
| Identitas | Klien terautentikasi, hak minimum, kredensial dapat dicabut dan isolasi |
| Transport | Enkripsi terautentikasi untuk LAN; endpoint manajemen privat |
| Perutean | Kebijakan lokal-saja yang menutup saat gagal; tujuan data jarak jauh dan persetujuan eksplisit |
| Alat | Batas workspace dan hak terpisah; konfirmasi operasi sensitif |
| Penyimpanan | Kontrol retensi/penghapusan, rahasia dan cadangan terlindungi |
| Memori | Opt-in eksplisit; tanpa memori tak dipilih atau perekaman percakapan tersembunyi |
| Pemulihan | Timeout terbatas, percobaan ulang eksplisit, tanpa replay otomatis efek samping yang tidak pasti |
| Audit | Catatan rute dan hasil tanpa muatan pribadi atau rahasia |

Pemeriksaan bangku bukan sertifikasi keamanan atau uji penetrasi. Shell Cortex historis bukan sandbox OS. Desain LAN akhir masih usulan. Jangan memublikasikan detail yang dapat dieksploitasi, kredensial, atau catatan pribadi di issue publik.
