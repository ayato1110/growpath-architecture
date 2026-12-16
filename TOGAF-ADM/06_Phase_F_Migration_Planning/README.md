# Phase F — Migration Planning — Artefak

**Tujuan fase:** merencanakan migrasi data, urutan implementasi, biaya, manfaat, dan langkah peralihan dari baseline ke target.

## Jawaban 30 detik

“Fase F berisi rencana migrasi data, contoh impor anonim, bukti uji impor di database drill, dan roadmap implementasi tiga gelombang: MVP & bukti 0–3 bulan, pilot 50 UMKM 3–6 bulan, tiga program berbayar 6–12 bulan. Migrasi profil anonim sudah diuji 3 baris/3 user/3 profil.”

## Artefak di folder ini

| Artefak | File | Kegunaan saat ditanya |
|---|---|---|
| Rencana migrasi data | [`P15-Data-Migration-Plan.md`](P15-Data-Migration-Plan.md) | Aturan anonimisasi, langkah impor, migrasi akun/data, kriteria aman. |
| Contoh impor anonim | [`contoh-impor-anonim.csv`](contoh-impor-anonim.csv) | Contoh tiga baris tanpa data pribadi. |
| Bukti uji impor | [`IMPORT-ANONIM-20261205.txt`](IMPORT-ANONIM-20261205.txt) | Hasil uji impor 3 user dan 3 profil di database drill. |
| Roadmap implementasi | [`P15-Architecture-Roadmap.md`](P15-Architecture-Roadmap.md) | Tiga gelombang, WP-01–WP-08, dependensi, kriteria keluar, model biaya/manfaat, risiko. |
| Diagram roadmap | [`diagrams/fig6-2-roadmap-archimate.png`](diagrams/fig6-2-roadmap-archimate.png) | Roadmap 12 bulan dalam ArchiMate. |

## Kalau dosen bertanya

- **Bagaimana migrasi data mitra?** Profil lama dianonimkan/dipetakan lewat skrip `import_profiles.py`; data pribadi tidak disalin mentah; uji awal 3 baris menghasilkan 3 user dan 3 profil; database drill lalu dihapus.
- **Apa isi roadmap 12 bulan?** Gelombang 1 (0–3 bulan): WP-01–WP-07, UAT lengkap, SUS ≥68, AI ≥4, auth produksi, monitoring; biaya infra sekitar Rp17,6 juta/tahun + tim. Gelombang 2 (3–6 bulan): pilot 50 UMKM, completion ≥70%, waktu <12 menit; biaya langsung sekitar Rp30,8 juta/program. Gelombang 3 (6–12 bulan): tiga program berbayar, laporan dampak, margin positif; biaya langsung sekitar Rp38,2 juta; pendapatan usulan sekitar Rp135 juta.
- **Apa rencana keuangan dan break even?** Biaya langsung program 50 UMKM Rp30,8 juta tahun pertama atau Rp24,8 juta tahun kedua; harga Rp900 ribu/UMKM = 1,8× biaya langsung; titik impas Rp496 ribu/UMKM/tahun; untuk menutup tim inti Rp180 juta/tahun perlu 8–9 program 50 UMKM tahun ke-2 atau 3 program institusi 200 UMKM. Semua angka skenario, belum realisasi.
- **Apa risiko migrasi?** Data ganda, kehilangan data, privasi PII, dependensi auth local; mitigasi: template anonim, backup/restore, verifikasi 23 tabel/0 selisih, pemisahan data UAT.
- **Kapan fase 2 dimulai?** Setelah MVP stabil dan temuan Gate 3 ditutup; urutan prioritas ada di roadmap.

## Status jujur

Rencana migrasi dan skrip impor sudah diuji pada database drill; belum ada migrasi massal mitra atau kontrak berbayar. Angka pendapatan dan harga adalah usulan yang harus divalidasi pilot.

## Sumber asli di repo

`05_Opportunities/`, `07_Evidence/P15/IMPORT-ANONIM-20261205.txt`, `LAPORAN/report-assets/fig6-2-roadmap-archimate.png`.
