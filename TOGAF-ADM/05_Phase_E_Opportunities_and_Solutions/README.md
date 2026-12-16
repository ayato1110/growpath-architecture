# Phase E — Opportunities and Solutions — Artefak

**Tujuan fase:** mengonsolidasikan gap, menetapkan paket kerja, merancang arsitektur transisi, dan menentukan solusi yang layak dibangun.

## Jawaban 30 detik

“Fase E mengonsolidasikan gap G-01 sampai G-06 dan paket kerja WP-01 sampai WP-08, lalu merancang arsitektur transisi dari proses manual ke target B2G. Artefak utamanya gap analysis, diagram transisi ArchiMate, dan roadmap implementasi yang dirinci di Fase F.”

## Artefak di folder ini

| Artefak | File | Kegunaan saat ditanya |
|---|---|---|
| Gap analysis | [`GAP-ANALYSIS.md`](GAP-ANALYSIS.md) | Daftar gap (G-01–G-06), prioritas, dan tindak lanjut. |
| Arsitektur transisi | [`diagrams/fig6-1-transition-archimate.png`](diagrams/fig6-1-transition-archimate.png) | Pandangan transisi baseline → target B2G dalam ArchiMate. |
| Roadmap implementasi | lihat [`../06_Phase_F_Migration_Planning/P15-Architecture-Roadmap.md`](../06_Phase_F_Migration_Planning/P15-Architecture-Roadmap.md) | Tiga gelombang (MVP, pilot, skala), work package, biaya, manfaat, risiko. |

## Kalau dosen bertanya

- **Apa saja gap yang ditemukan?** G-01 verifikasi 31 kriteria, G-02 asesmen manual, G-03 pengetahuan tersebar, G-04 progres tidak tercatat, G-05 laporan B2G manual, G-06 RBAC & audit.
- **Apa solusi yang dipilih?** Lima Must MVP: data usaha, asesmen 31 kriteria + skor/rekomendasi, konsultasi AI ber-guardrail + log, dan dashboard UMKM. Fase 2 (auth produksi, monitoring, billing, mentor, mobile, RAG penuh, analitik lanjutan, multi-tenant) dijadwalkan setelah MVP stabil.
- **Apa itu arsitektur transisi?** Gambaran perubahan dari proses manual/spreadsheet ke Growpath B2G, termasuk peran, data, dan sistem yang berubah.
- **Di mana paket kerjanya?** WP-01–WP-07 di Gelombang 1, WP-08 di Gelombang 2–3; detail ada di roadmap.
- **Apa urutan implementasinya?** Selesaikan MVP & bukti (0–3 bulan), pilot institusi 50 UMKM (3–6 bulan), tiga program berbayar & uji pendapatan (6–12 bulan).

## Status jujur

Gap analysis dan arsitektur transisi adalah artefak perencanaan. Fitur fase 2 belum dibangun; pilot institusi belum berjalan; semua angka biaya/manfaat adalah skenario.

## Sumber asli di repo

`07_Evidence/P15/GAP-ANALYSIS.md`, `05_Opportunities/P15-Architecture-Roadmap.md`, `LAPORAN/report-assets/fig6-1-transition-archimate.png`.
