# F · Smoke Produksi dan Performa

## Smoke produksi 5 Desember 2026

Lihat `PRODUCTION-SMOKE-20261205.txt`:
- health 200 ok (versi 0.1.0, auth local);
- login `umkm2@growpath.id` 200;
- profil 200 Rumah Setrika;
- buat asesmen 201 — 31 kriteria, 5 dimensi INT/KEU/LIN/PAS/PSY;
- simpan 31 jawaban 200; submit 200;
- skor 19,52; segmen Foundation Builders; cakupan 31/31; 5 dimensi;
- roadmap 200 — 3 milestone;
- konsultasi AI 201 completed, answer succeeded (`gemini-3.5-flash-lite`);
- log konsultasi 200 total 1;
- pembersihan: 0 sisa asesmen dan konsultasi.

## Kesiapan P16 — 14 Desember 2026

`READINESS-20261214.md` (arsip snapshot 14 Des) mencatat: PR #113 merge `dev` ke `main`, deploy produksi sukses, halaman `/app/data-usaha` menampilkan tombol `Simpan` dan `Simpan dan lanjut`, console browser 0 error, backend `pytest` 98 passed/5 skipped, ruff bersih, frontend `lint`/`tsc`/`build` sukses, login dan 31 kriteria di produksi berjalan. Status final 19 Des 2026 ada di `FINAL-STATUS-20261219.md`: UAT final 6 respons (AI 4,7/5; SUS 73,75; 10/10 kasus dinyatakan lulus peserta); Gate 3 dan feature freeze selesai setelah review presentasi akhir 17 Des 2026; tag v1.0 tidak dibuat di repo.

## Perbaikan region 15 Desember 2026

`REGION-FIX-20261215.md`: backend dan frontend Vercel dipindah dari `iad1` (Virginia) ke `icn1` (Seoul) agar dekat database Supabase Seoul.

| Ukur | Sebelum (`iad1`) | Sesudah (`icn1`) |
|---|---:|---:|
| `/auth/login` | 0,45 s | 0,45 s |
| `/me/profile` | 1,80 s | 0,47–0,66 s |
| `/assessments` | 1,99 s | 0,46 s |
| `/assessments/{id}/scores` | 2,53 s | 0,25 s |
| `/assessments/{id}/roadmap` | 2,17 s | 0,27 s |
| Respons server `/app` | 9,87–10,29 s | 1,24–1,64 s |
| Respons server `/app/hasil/{id}` | 7,30 s | 1,16 s |
| Navigasi browser `/app` | ±10 s, sesekali error boundary | ±1 s, h1 "Rumah Setrika" tampil |
| Frontend `/app` | 1,24–1,64 s | 0,71–1,26 s |

Catatan: ini pengukuran latensi manual, bukan load test. NFR p95 dan Lighthouse belum dijalankan.
