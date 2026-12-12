[English](../../README.md) · [Português (Brasil)](../pt-BR/README.md) · [Español](../es/README.md) · [Français](../fr/README.md) · [简体中文](../zh-Hans/README.md) · [हिन्दी](../hi/README.md) · [العربية](../ar/README.md) · [Bahasa Indonesia](../id/README.md) · [বাংলা](../bn/README.md) · [اردو](../ur/README.md) · [All languages](../README.md)

<p align="center"><img src="../../media/branding/research-banner.svg" alt="Cortex Bridge Simon — riset AI yang mengutamakan eksekusi lokal" width="100%"></p>

# Cortex · Bridge · Simon
**Infrastruktur AI yang mengutamakan eksekusi lokal untuk rumah dan usaha kecil.**  
Riset teknologi independen · Brasil · Desember 2026

[Portofolio teknis (PDF berbahasa Inggris)](../../presentation/Research-Portfolio-v0.3.pdf) · [Bukti](docs/evidence.md) · [Demonstrasi](media/README.md) · [Peta jalan](docs/roadmap.md)

> Prototipe tahap penelitian. Uji bangku dan pengukuran perangkat lunak historis tersedia. Perangkat khusus, LAN aman, penerimaan ujung-ke-ujung dengan model nyata, dan manfaat lingkungan belum diverifikasi.

## Ekosistem

Host ringkas yang dikendalikan pengguna dapat menjalankan beban kerja AI yang didukung secara lokal dan melayani perangkat berizin. Rute jarak jauh opsional dipilih secara eksplisit. Kami meneliti akses, privasi, dan kinerja lingkungan pada kualitas tugas yang sebanding.

| Komponen | Peran | Bukti |
|---|---|---|
| Simon | Asisten, percakapan, agenda, dan kendali tugas | [Antarmuka kandidat dan pemeriksaan bangku](media/README.md) |
| Bridge | Layanan lokal terautentikasi dan perutean klien | [Pilot dan log pemulihan](evidence/README.md) |
| Cortex | Alur kerja agen, perutean, dan Gateway | [MCP dan pengiriman berkas](evidence/README.md) |
| Perangkat | Host komersial ringkas | [Riset yang diusulkan](docs/roadmap.md); belum dibangun |

## Demonstrasi

[![Pusat kendali Simon](../../media/screenshots/Simon-01-Central.png)](media/README.md)

*Kandidat Simon, Linux/Chromium, 10 Desember 2026. Koneksi tidak tersedia dan belum diverifikasi terlihat. Ini bukan hasil penerimaan executable Windows.*

[**Tonton/unduh video asli 16,32 detik**](../../media/demonstrations/Simon-interface-em-uso.mp4) · [Percakapan](../../media/screenshots/Simon-02-Conversa.png) · [Panel cepat](../../media/screenshots/Simon-03-Painel.png)

Video menggunakan respons model terkontrol. Video tidak membuktikan inferensi langsung atau pemutaran audio fisik.

## Hasil tercatat

- Simon: 33 kasus rendering (11 permukaan × tiga lebar); enam eksekusi regresi lulus.
- Cortex: tujuh alat MCP diuji terhadap Gateway lokal nyata; nol inferensi dalam pengujian ulang itu.
- Bridge: sepuluh pengujian pilot lulus; pemulihan dari HTTP 503 tercatat tanpa pemutaran ulang permintaan.
- Integrasi: empat kelompok PASS tercatat untuk identitas, permintaan bertumpang tindih, percobaan ulang, dan pemisahan UI dengan keluaran terkontrol.

[Log terpilih dan asal-usul](evidence/README.md) · [Register bukti lengkap](docs/evidence.md). Pengujian tidak dijalankan ulang selama tinjauan dokumen ini.

## Pertanyaan riset

**Akses:** biaya total lebih rendah dengan kualitas sebanding? **Privasi:** alur sensitif yang didukung tetap lokal dengan otorisasi perutean eksplisit? **Lingkungan:** dalam kondisi apa dampak terkait listrik dan air lebih rendah per tugas berhasil? Ini hipotesis riset, bukan penghematan terverifikasi.

## Dokumentasi

| Dokumen | Tujuan |
|---|---|
| [Arsitektur](docs/architecture.md) | Topologi historis, bangku uji, dan usulan |
| [Status](docs/status.md) · [Validasi](docs/validation-plan.md) | Matriks kemampuan dan protokol penerimaan |
| [Keamanan](docs/privacy-security.md) · [Keberlanjutan](docs/sustainability.md) | Model ancaman dan metodologi pengukuran |
| [Peta jalan](docs/roadmap.md) · [Anggaran](docs/budget.md) | Rencana riset enam bulan dan estimasi biaya |
| [Karya terkait](docs/related-work.md) · [Risiko](docs/risks.md) | Posisi dan keterbatasan |
| [Atribusi](docs/attribution.md) · [Referensi](docs/references.md) | Fondasi pihak ketiga dan sumber eksternal |
| [Portofolio](presentation/README.md) · [Riwayat](CHANGELOG.md) | PDF tetap dan sejarah dokumentasi |

## Asal-usul

Dipelihara atas nama Zulbrol. Pengembangan individu berbantuan AI; sekitar enam bulan dan sepuluh jam per minggu merupakan estimasi yang dilaporkan pengembang. Perangkat lunak dan model yang ada mempertahankan lisensinya. Repositori berisi dokumen publik dan bukti terpilih, bukan kode sumber privat, kredensial, atau arsip bukti lengkap.

Portofolio teknis berbantuan AI ini bukan proposal pendanaan yang ditulis pemohon. Konfirmasi aturan lembaga sebelum mengirim atau menautkan materi pendukung.

[Checkpoint 12/12/2026](docs/checkpoint-2026-12-12.md)
