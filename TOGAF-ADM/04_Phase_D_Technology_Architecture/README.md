# Phase D — Technology Architecture — Artefak

**Tujuan fase:** merancang teknologi, hosting, topologi, deployment, keamanan, backup, dan biaya yang mendukung aplikasi MVP.

## Jawaban 30 detik

“Fase D menghasilkan deployment final di Vercel Functions region icn1 dan Supabase PostgreSQL 17 Seoul, diagram deployment, NFR, checklist keamanan, topologi, backup harian, serta TCO 12 bulan: produksi awal Rp14,64 juta/tahun atau sekitar Rp17,6 juta/tahun setelah kontingensi 20 persen.”

## Artefak di folder ini

| Artefak | File | Kegunaan saat ditanya |
|---|---|---|
| Deployment final | [`P15-Deployment.md`](P15-Deployment.md) | Zona kepercayaan, frontend, backend, database, AI, backup, port, alur request, keamanan, risiko. |
| Diagram deployment | [`P15-Deployment-Diagram.png`](P15-Deployment-Diagram.png) · [SVG](P15-Deployment-Diagram.svg) · [drawio](P15-Deployment-Diagram.drawio) | Satu diagram final hubungan komponen. |
| Topologi & network | [`diagrams/fig5-1-network-topology.png`](diagrams/fig5-1-network-topology.png) · [`P13-Topology-As-Is.png`](P13-Topology-As-Is.png) · [`P13-Topology-Target.png`](P13-Topology-Target.png) · [`P13-Topology-Deployment.drawio`](P13-Topology-Deployment.drawio) | Topologi as-is, target, deployment. |
| Technology viewpoint | [`diagrams/fig5-2-tech-viewpoint.png`](diagrams/fig5-2-tech-viewpoint.png) | Pandangan node & komponen teknologi. |
| NFR | [`P13-NFR.md`](P13-NFR.md) | Kebutuhan non-fungsional: performa, keamanan, ketersediaan, privasi, pemeliharaan. |
| Keamanan | [`P13-Security-Checklist.md`](P13-Security-Checklist.md) | Kontrol keamanan, TLS, JWT, RLS, Vercel Authentication, redaksi PII, rate limit. |
| Opsi hosting | [`P13-Hosting-Options.md`](P13-Hosting-Options.md) | Perbandingan opsi hosting awal. |
| TCO 12 bulan | [`P15-TCO.md`](P15-TCO.md) | Rincian biaya Vercel, Supabase, Gemini, Sentry, domain; skenario A/B/C. |
| Jadwal backup | [`P15-BACKUP-SCHEDULE.md`](P15-BACKUP-SCHEDULE.md) | Backup harian GitHub Actions 02.00 WIB, retensi 7 hari. |
| Bukti perbaikan region | [`Bukti-Region-Fix-20261215.md`](Bukti-Region-Fix-20261215.md) | Perpindahan backend/frontend ke icn1 dan hasil latency. |

## Kalau dosen bertanya

- **Hosting di mana?** Frontend & backend di Vercel Functions region icn1; database Supabase PostgreSQL 17 Seoul `ap-northeast-2`; AI Gemini 3.5 Flash-Lite hanya lewat backend; backup GitHub Actions; Sentry direncanakan.
- **Kenapa Vercel Functions, bukan Render?** Render Free meminta kartu kredit saat provisioning; backend dipindah ke Vercel Functions (D-049/CR-002).
- **Kenapa Seoul?** Provisioning Supabase Asia-Pacific mengarah ke Seoul (D-048); frontend/backend functions didekatkan ke icn1.
- **Apa dampak perbaikan region?** Respons server `/app`: 9,9–10,3 detik → 1,24–1,64 detik (backend icn1) → 0,71–1,26 detik (frontend icn1).
- **Berapa biaya?** Akademik Rp0; produksi awal Rp1,22 juta/bulan atau Rp14,64 juta/tahun; dengan kontingensi 20% Rp1,46 juta/bulan atau sekitar Rp17,6 juta/tahun; skenario tumbuh Rp3,3 juta/bulan atau Rp39,6 juta/tahun.
- **Apakah aman?** TLS, JWT 60 menit + cookie HttpOnly, tenant dari token + RLS, Vercel Authentication backend, redaksi PII sebelum AI, rate limit 10/hari dan burst 6/menit, trigger append-only pada progress_log & audit_log, backup harian, restore 23 tabel 0 selisih 29,5 detik.
- **Apa batasnya?** Autentikasi live masih local, Sentry belum aktif; free tier dipakai untuk UAT.

## Status jujur

Deployment dan region fix sudah diukur 15 Desember 2026. Restore ke database baru lulus 29,5 detik (23 tabel, 0 selisih). Backup harian berjalan dan retensi 7 hari. Sentry belum aktif dan auth live belum Supabase Auth.

## Sumber asli di repo

`04_Technology/`, `07_Evidence/P15/` (backup/restore), `07_Evidence/P16/REGION-FIX-20261215.md`; diagram tambahan dari `LAPORAN/report-assets/`.
