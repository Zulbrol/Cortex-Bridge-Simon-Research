[English / original](../../../docs/validation-plan.md) · [Bahasa Indonesia](../README.md) · [Bahasa](../../README.md)

# Protokol validasi prototipe

Target penerimaan rekayasa usulan; tidak ada klaim eksekusi baru. Bekukan versi, hash paket, OS, perangkat keras, model/runtime, data uji, perintah, dan hasil yang diharapkan. Gunakan profil sekali pakai dan input sintetis. Pertahankan kegagalan/skip dan rollback.

| ID | Eksperimen | Target penerimaan awal |
|---|---|---|
| A1 | Peluncuran/restart native | Versi tepat dan rollback dikonfirmasi |
| A2 | Inferensi lokal nyata | Minimal sepuluh permintaan tetap; keluaran model nyata; nol permintaan keluar tanpa izin |
| A3 | Isolasi klien dan pemulihan | Tidak ada konten lintas sesi atau replay otomatis permintaan tak pasti |
| A4 | Audio/HUD | Sepuluh uji mikrofon/speaker fisik berulang; catat clipping, interupsi, latensi, skala |
| A5 | Memori persisten | CRUD opt-in, restart, isolasi, tanpa memori tak dipilih dalam payload |
| A6 | Obsidian | Vault sekali pakai: catatan/tautan nyata, edit dan hapus; dokumentasikan arah sinkronisasi |
| A7 | Rute jarak jauh | Kelayakan dan otorisasi biaya eksplisit; tanpa fallback berbayar diam-diam |
| A8 | Bridge V1 | Petakan semua persyaratan yang berlaku ke bukti versi beku |

## Perangkat

Pilih host kompatibel setelah verifikasi runtime, OS, RAM, driver, harga. Uji minimal dua klien LAN berizin simultan, transport terenkripsi terautentikasi, penolakan klien tak dikenal/dicabut, dan interupsi layanan. Tidak ada eksposur API manajemen tak terkendali.

## Eksperimen komparatif

Gunakan minimal 20 tugas berbeda dan tiga pengulangan per kondisi jika memungkinkan. Bandingkan kriteria kebenaran yang setara, bukan sekadar jumlah token sama. Catat hasil, konteks, latensi, cold/warm start, token, daya idle, Wh terukur pada stopkontak per tugas berhasil dan percobaan gagal. Lacak biaya termasuk amortisasi dan listrik. Jangan mengarang nilai energi/air cloud yang tidak tersedia.

Setiap entri bukti mencakup tanggal, versi, lingkungan, prosedur, hasil diharapkan dan teramati, waktu, hash sumber, keterbatasan. Reproduksi independen memerlukan eksekusi nyata baru.
