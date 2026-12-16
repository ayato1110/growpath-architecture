# Phase G — Implementation Governance — Artefak

**Tujuan fase:** memastikan implementasi patuh pada kontrak arsitektur, keputusan tercatat, kelayakan diuji, dan bukti operasional tersedia.

## Jawaban 30 detik

“Fase G memastikan implementasi lima Must sesuai arsitektur dan keputusan. Buktinya dua ADR, compliance review, Gate 3 checklist, demo readiness, dan seluruh bukti P15: UAT, penilaian AI, backup, restore, impor anonim, screenshot staging. Yang belum lengkap kami sebut jujur: bukti observasi UAT lengkap dan Gate 3 belum diklaim.”

## Artefak di folder ini

| Artefak | File | Kegunaan saat ditanya |
|---|---|---|
| ADR-001 tech stack | [`ADR-001-tech-stack.md`](ADR-001-tech-stack.md) | Keputusan tech stack: Next.js, FastAPI, Supabase, Gemini/Vercel, revisi keputusan. |
| ADR-002 struktur aplikasi | [`ADR-002-application-structure.md`](ADR-002-application-structure.md) | Monorepo, lapisan backend, batas tanggung jawab, branch/PR. |
| Compliance | [`COMPLIANCE.md`](COMPLIANCE.md) | Tinjauan kepatuhan arsitektur: sesuai/sebagian/menyimpang dan tindakan. |
| Gate 3 checklist | [`GATE-3-CHECKLIST.md`](GATE-3-CHECKLIST.md) | Lima butir resmi Gate 3 dan status bukti apa adanya. |
| Demo readiness | [`DEMO-READINESS.md`](DEMO-READINESS.md) | Checklist kesiapan demo, akun, data, jaringan, risiko. |
| Bukti P15 lengkap | folder [`Bukti-P15/`](Bukti-P15/) | UAT plan/form/SUS/hasil, penilaian ulang AI, backup/restore, impor anonim, screenshot staging. |

## Isi `Bukti-P15/` yang sering diminta

| Bukti | File |
|---|---|
| Formulir & skenario UAT | [`Bukti-P15/UAT-FORMS.md`](Bukti-P15/UAT-FORMS.md), [`UAT-PLAN.md`](Bukti-P15/UAT-PLAN.md), [`SUS-KUESIONER.md`](Bukti-P15/SUS-KUESIONER.md) |
| Hasil UAT awal 13 Des | [`Bukti-P15/UAT-RESULTS-20261213.md`](Bukti-P15/UAT-RESULTS-20261213.md) — arsip 2 respons awal |
| Uji ulang kualitas AI | [`Bukti-P15/AI-QUALITY-RETEST-20261213.md`](Bukti-P15/AI-QUALITY-RETEST-20261213.md) |
| Backup & restore | [`Bukti-P15/RESTORE-DRILL.md`](Bukti-P15/RESTORE-DRILL.md), [`BACKUP-RUN-20261205.txt`](Bukti-P15/BACKUP-RUN-20261205.txt), [`BACKUP-ARTIFACT-RESTORE-20261205.txt`](Bukti-P15/BACKUP-ARTIFACT-RESTORE-20261205.txt) |
| Impor anonim | [`Bukti-P15/IMPORT-ANONIM-20261205.txt`](Bukti-P15/IMPORT-ANONIM-20261205.txt) |
| Smoke test produksi | [`Bukti-P15/PRODUCTION-SMOKE-20261205.txt`](Bukti-P15/PRODUCTION-SMOKE-20261205.txt) |
| Screenshot staging | folder [`Bukti-P15/screenshots-staging/`](Bukti-P15/screenshots-staging/) |

> **Catatan angka terbaru:** `UAT-RESULTS-20261213.md` menyimpan respons awal 13 Desember (2 respons; AI 1,8/5; SUS 65,0). Penilaian ulang 15 Desember menjadi 6 respons dengan AI 4,7/5 dan SUS 73,75; rinciannya ada di laporan akhir Bab 6.4 dan panduan naskah P16. Jangan menyebut file 13 Des sebagai angka final.

## Kalau dosen bertanya

- **Apa bukti implementasi mengikuti arsitektur?** `COMPLIANCE.md`, ADR-001/002, dan bukti P15.
- **Apakah UAT lulus?** Form UAT terisi; UAT awal 2 respons, penilaian ulang 15 Des 6 respons; AI 4,7/5 dan SUS 73,75 (di atas target). 10/10 kasus uji dinyatakan lulus oleh peserta. Namun laporan UAT lengkap dan Gate 3 belum diklaim karena waktu tugas, error, daftar hadir, persetujuan, foto/rekaman, dan tanda tangan penguji belum lengkap.
- **Apa bukti backup/restore?** Backup harian GitHub Actions 02.00 WIB retensi 7 hari; restore ke database baru: 23 tabel, 0 selisih, 29,5 detik.
- **Apakah MVP sudah live?** Ya, lima Must di `https://growpath-staging.vercel.app` dan backend `https://growpath-api.vercel.app`; auth live masih local.
- **Apa yang belum?** Gate 3 belum diklaim, tag v1.0 belum, video demo cadangan belum, Sentry belum aktif, auth belum Supabase Auth, bukti observasi UAT lengkap belum.

## Status jujur

Gate 1 Hijau; lima Must live; UAT awal 13 Des 2 respons lalu penilaian ulang 15 Des 6 respons (AI 4,7/5, SUS 73,75); Gate 3, feature freeze, dan tag v1.0 **belum diklaim**. Bukti rencana tidak sama dengan bukti pelaksanaan.

## Sumber asli di repo

`06_Governance/` (ADR, compliance), `07_Evidence/P15/`.
