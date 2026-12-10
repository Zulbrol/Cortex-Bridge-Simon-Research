[English / original](../../../docs/architecture.md) · [Bahasa Indonesia](../README.md) · [Bahasa](../../README.md)

# Arsitektur dan batas data

## Baseline historis

```mermaid
flowchart LR
    S[Simon historis] -. Cadangan teks lokal .-> G[Cortex Gateway]
    S -. Suara jarak jauh .-> R[Penyedia cloud]
    C[Cortex desktop] --> G
    B[Pilot Bridge loopback] --> G
    G --> L[Runtime lokal]
    G -. Rute terkonfigurasi .-> R
```

Ini desain terdokumentasi sebelumnya, bukan bukti rilis terintegrasi terbaru.

## Bangku uji Desember

```mermaid
flowchart LR
    S[Kandidat Simon / Chromium] --> B[Listener Bridge]
    B --> G[Gateway lokal]
    C[Klien uji Cortex] --> G
    M[Alat MCP] --> G
    G --> T[Fixture inferensi terkontrol]
    S -. Bangku terpisah .-> P[Piper PCM / sink uji]
```

Uji isolasi klien, pemulihan, dan alat yang tercatat dilakukan pada kandidat bangku, belum tentu revisi yang sama. Pengujian ulang MCP tidak melibatkan inferensi. Sintesis ucapan lokal diuji terpisah. Lihat [bukti](evidence.md).

## Perangkat yang diusulkan

```mermaid
flowchart LR
    D[Klien LAN berizin] --> A[Akses terautentikasi]
    subgraph Host[Host ringkas usulan]
    A --> S[Simon]
    S --> B[Bridge]
    B --> C[Cortex dan Gateway]
    C --> L[Inferensi lokal]
    C --> M[Penyimpanan lokal]
    end
    C -. Permintaan jarak jauh yang disetujui eksplisit .-> R[Layanan cloud opsional]
```

Perangkat tidak perlu menggantikan router. OS, perangkat keras, dan protokol akses belum dipilih. Jaga endpoint manajemen tetap privat; jaringan lokal bukan batas tepercaya dengan sendirinya.

| Data | Kebijakan yang dituju | Validasi |
|---|---|---|
| Prompt dan lampiran | Lokal jika dipilih; tidak ada fallback jarak jauh diam-diam | Bangku terkontrol; uji keluaran data dengan model nyata tertunda |
| Memori | Pemilihan eksplisit, persistensi lokal, penghapusan | Bangku 05D; Obsidian tertunda |
| Kredensial | Penyimpanan lokal terlindungi; tidak pernah masuk log | Token sintetis; tinjauan akhir tertunda |
| Hasil tugas | Isolasi sesi dan percobaan ulang eksplisit | Bangku lulus; integrasi native tertunda |
| Panggilan eksternal | Otorisasi tujuan dan biaya eksplisit | Integrasi penyedia tertunda |

Lihat [keamanan](privacy-security.md) dan [validasi](validation-plan.md).
