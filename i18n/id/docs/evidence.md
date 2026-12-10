[English / original](../../../docs/evidence.md) · [Bahasa Indonesia](../README.md) · [Bahasa](../../README.md)

# Register bukti teknis

Status: tinjauan dokumen pendahuluan, Desember 2026. Angka berikut adalah hasil historis yang dilaporkan dokumentasi teknis proyek, bukan reproduksi independen untuk repositori publik ini. Repositori sumber tetap terpisah. Berkas JSON benchmark mentah yang dirujuk README Cortex tidak terdapat dalam pohon yang dapat diakses saat tinjauan ini.

| ID | Dokumen sumber (internal) | Pengamatan terdokumentasi | Lingkup / keterbatasan |
|---|---|---|---|
| C-01 | README Cortex, 18 Okt 2026 | Suite antarmuka: 943 lulus, 18 dilewati, 6 timeout; uji ulang serial berkas terkait: 80/80 lulus | Laporan historis; bukan pengujian baru rilis sekarang |
| C-02 | README Cortex, 25–26 Okt 2026 | 57 uji Python lulus; 135/135 uji Rust terfokus; 3/3 MCP; 15/15 UI terfokus | Pemeriksaan komponen historis; bukan keamanan ujung-ke-ujung atau sertifikasi |
| C-03 | README Cortex, 26 Okt 2026 | Rangkaian pemrograman lokal MiniCPM-o 4.5 9B: 13/19 pemeriksaan, 2/5 tugas, 51,21 menit, 14 panggilan, 1.421 token keluaran; tidak ada panggilan API jarak jauh dilaporkan | Tugas sintetis kecil di mesin pengembangan; keterbatasan akurasi dan latensi signifikan |
| C-04 | README Cortex, baseline historis Qwen 3.5 4B | 17/19 pemeriksaan dan 4/5 tugas sebelum kasus gagal diungkap; 19/19 setelah umpan balik; 21,4 menit dilaporkan untuk lima tugas | Hasil terkoreksi bukan hasil buta; tidak sebanding dengan kemampuan umum model cloud |
| B-01 | README Bridge, pilot lokal 0.1 | API lokal, akses berbasis token, perutean lokal khusus melalui Cortex, dan alur kerja pembuatan gambar lokal dideskripsikan | Pilot hanya loopback; ketersediaan gambar bersyarat; tidak ada uji integrasi independen dalam tinjauan |
| S-01 | README historis Simon dan ARCHITECTURE.md | Antarmuka suara desktop, kendali tugas, fallback teks Cortex lokal didokumentasikan; jalur suara historis menggunakan penyedia jarak jauh | Arsitektur sebelumnya dengan identitas JARVIS, bukan bukti rilis terbaru |

## 10 Desember 2026 — tinjauan paket bukti

Arsip privat yang diberikan berisi 120 entri termasuk manifes SHA-256. Semua 119 entri manifes cocok dengan hash yang disediakan. SHA-256 arsip juga cocok dengan metadata penyedia penyimpanan. Verifikasi integritas membuktikan konsistensi berkas, bukan validasi independen kesimpulan uji. Pengujian berikut dicatat selama pengembangan; tidak dijalankan ulang dalam tinjauan ini. [Catatan sumber publik terpilih dan hash](../evidence/README.md) tersedia.

| ID | Berkas bukti | Hasil tercatat | Lingkup dan keterbatasan |
|---|---|---|---|
| S-02 | [Regresi](../../../evidence/simon/regression.log), [UI](../../../evidence/simon/ui-check.log) | Enam eksekusi regresi lulus dalam 24,0 dtk; 33 kasus rendering (11 permukaan × tiga lebar) diperiksa | Kandidat Linux/Chromium dan respons model terkontrol; tidak ada penerimaan native Windows |
| S-03 | [Kutipan Faber](../evidence/simon/faber-excerpt.md) | Empat uji lulus; Piper Faber lokal menghasilkan PCM 4,1 dtk, penulisan pertama 326,3 ms | Sink audio uji; bukan pengukuran speaker fisik atau penilaian kualitas persepsi |
| C-05 | [Log MCP](../../../evidence/cortex/mcp-retest.log) | Tujuh alat MCP diuji terhadap Gateway lokal nyata; pulih setelah checkpoint hilang | Workspace sekali pakai, nol inferensi model; bukan verifikasi UI native |
| C-06 | [Log teks/PNG](../../../evidence/cortex/text-png.log) | Permintaan teks terkontrol, integritas PNG, percobaan ulang eksplisit setelah kegagalan | Kontrak pengiriman berkas, bukan pembuatan gambar AI terverifikasi |
| B-02 | [Kutipan pytest](../evidence/bridge/pytest-excerpt.md), [Pemulihan](../../../evidence/bridge/recovery.log) | Sepuluh uji pilot lulus; proses Gateway dihentikan/dimulai ulang, Bridge mengembalikan 503 dan pulih tanpa replay | Listener lokal nyata; inferensi terkontrol; bukan penerimaan akhir Windows |
| I-01 | [Log isolasi](../../../evidence/integration/isolation.log) | Empat kelompok PASS untuk identitas klien, permintaan bertumpang tindih, percobaan ulang eksplisit, dan pemisahan UI | Layanan lokal nyata dan UI browser; keluaran model terkontrol |
| S-04 | [Log 05C](../../../evidence/simon/05c.log) | Penjadwalan, pembatalan, pemulihan, dan hasil persisten | Bangku HTTP; nol POST model |
| S-05 | [Log 05D](../../../evidence/simon/05d.log) | Memori opt-in, persistensi, penghapusan dan pemeriksaan kegagalan penyimpanan | Bangku; Obsidian dan penerimaan native tertunda |

Log identitas terintegrasi sebelumnya mencatat assertion gagal. Uji ulang Desember mencatat kelulusan dalam lingkup bangkunya; ini tidak membuktikan semua build terpasang sudah diperbaiki. Tonggak historis Bridge 21/26 bukan hitungan penerimaan baru. Inferensi offline nyata pada stack beku, audio fisik, penerimaan native Windows, integrasi penyedia eksternal, dan penerapan LAN aman tetap terbuka. Pembuatan gambar dan video AI lokal dikecualikan dari penerimaan pada perangkat keras pengembangan saat ini.

Bukti mencakup rekaman antarmuka kandidat Simon berdurasi 16,32 detik dan tangkapan layar, kini [dipublikasikan](../media/README.md). PNG Cortex dan Bridge mereproduksi log, bukan UI native. Arsip mentah tetap privat. Laporan Simon terdahulu mencatat assertion Agenda lama gagal; enam eksekusi regresi berikutnya lulus dalam lingkupnya sendiri, bukan sebagai bukti semua versi.

## Yang belum dibuktikan di sini

- Integrasi lengkap Cortex–Bridge–Simon saat ini di komputer pengguna.
- Instalasi executable Windows saat ini, penerapan Linux atau operasi LAN multiperangkat aman.
- Penghematan energi/air terukur, penghematan biaya total atau jaminan keamanan independen.
- Rekaman UI native Cortex/Bridge terkini dan demonstrasi ujung-ke-ujung berkelanjutan dengan model nyata. Tangkapan kandidat, video, dan log bangku Simon terpilih sudah dipublikasikan.

## Persyaratan bukti berikutnya

Untuk setiap pengujian, simpan versi/commit, tanggal, deskripsi perangkat keras dan OS, model serta mode perutean, masukan tugas (data sintetis), perilaku yang diharapkan, hasil teramati, waktu, dan log pendukung tersunting. Catat kegagalan dan uji yang dilewati selain yang lulus. Hindari publikasi kredensial, data pribadi, jalur berkas privat atau rincian jaringan internal.

Hasil hanya boleh disebut direproduksi secara independen ketika eksekusi lain dengan prosedur tercatat benar-benar memverifikasinya. Bukti baru dapat menggantikan baseline historis di atas.
