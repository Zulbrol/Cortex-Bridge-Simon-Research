[Original EN](../../../../../evidence/simon/memory-r02/README.md) · [PT-BR](../../../../../evidence/simon/memory-r02/LEIA-ME.pt-BR.md)

# Simon R02 — memori percakapan dan Obsidian

Uji bangku direproduksi 11 Desember 2026 (UTC). Host Python dan SQLite nyata memeriksa persistensi setelah restart, pemilihan fakta relevan, koreksi, pelupaan, penonaktifan dan batas penyimpanan. UI nyata mengaktifkan memori dan mengirim konteks relevan pada permintaan berikutnya setelah restart, menggunakan pengganti uji Bridge tanpa inferensi Qwen. Vault sintetis menghasilkan dua catatan Markdown dan satu tautan nyata; penggantian nama, pelupaan, pencegahan penimpaan dan pemeliharaan catatan lain diperiksa. Pencarian p95 1,85 ms (80 fakta, 300 kueri), tanpa generasi jawaban.

Windows: operator melaporkan R02 dipasang berdampingan dengan versi lama. Setelah restart, fakta identitas dan sensor hujan dikenali dengan nama yang tercatat. Salah eja memicu klarifikasi; setelah proyek dilupakan, fakta tidak dikembalikan. Operator mengonfirmasi graf dua catatan di Obsidian. Tidak ada log Windows yang dapat direproduksi secara independen.

Tertunda: toleransi salah eja, suara fisik alami (kualitas ditolak), latensi model nyata, penerimaan Windows penuh, audit perutean offline dan benchmark pembuatan gambar.

## Log asli dan cakupan

- [HTTP](../../../../../evidence/simon/memory-r02/memoria_http.log)
- [UI → Bridge](../../../../../evidence/simon/memory-r02/memoria_conversa.log)
- [Obsidian](../../../../../evidence/simon/memory-r02/obsidian_memory.log)
- [Scope](../../../../../evidence/simon/memory-r02/scope.txt)

Windows build SHA-256: `998ed07e305549e23c9d35b32b37d04be7ab09a22f15c61cbf2cdcba630c3ac8`.
