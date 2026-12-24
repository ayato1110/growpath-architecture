# Phase G — Implementation Governance — Artefak

**Tujuan fase:** memastikan implementasi patuh pada kontrak arsitektur, keputusan tercatat, kelayakan diuji, dan bukti operasional tersedia.

## Jawaban 30 detik

“Fase G memastikan implementasi lima Must sesuai arsitektur dan keputusan. Buktinya dua ADR, compliance review, Gate 3 checklist (arsip historis 4 Des), demo readiness (arsip 4 Des), dan seluruh bukti P15: UAT final 6 respons (AI 4,7/5; SUS 73,75; 10/10 kasus dinyatakan lulus peserta), penilaian ulang AI, backup, restore, impor anonim, screenshot staging. Gate 3 dan feature freeze dinyatakan selesai setelah presentasi akhir direview dosen pengampu (17 Desember 2026); tag v1.0 tidak dibuat di repositori ini. Bukti observasi formal yang tidak tercatat tetap disebut sebagai batas bukti.”

## Artefak di folder ini

| Artefak | File | Kegunaan saat ditanya |
|---|---|---|
| ADR-001 tech stack | [`ADR-001-tech-stack.md`](ADR-001-tech-stack.md) | Keputusan tech stack: Next.js, FastAPI, Supabase, Gemini/Vercel, revisi keputusan. |
| ADR-002 struktur aplikasi | [`ADR-002-application-structure.md`](ADR-002-application-structure.md) | Monorepo, lapisan backend, batas tanggung jawab, branch/PR. |
| Compliance | [`COMPLIANCE.md`](COMPLIANCE.md) | Tinjauan kepatuhan arsitektur: sesuai/sebagian/menyimpang dan tindakan. |
| Gate 3 checklist | [`GATE-3-CHECKLIST.md`](GATE-3-CHECKLIST.md) | Arsip historis butir resmi Gate 3; status snapshot 4 Des + status final P16. |
| Demo readiness | [`DEMO-READINESS.md`](DEMO-READINESS.md) | Arsip historis checklist kesiapan demo 4 Des. |
| Bukti P15 lengkap | folder [`Bukti-P15/`](Bukti-P15/) | UAT final, UAT plan/form/SUS (arsip), penilaian ulang AI, backup/restore, impor anonim, screenshot staging. |

## Isi `Bukti-P15/` yang sering diminta

| Bukti | File |
|---|---|
| Hasil UAT final | [`Bukti-P15/UAT-RESULTS-FINAL-20261215.md`](Bukti-P15/UAT-RESULTS-FINAL-20261215.md) — 6 respons; AI 4,7/5; SUS 73,75; 10/10 kasus dinyatakan lulus peserta |
| Arsip UAT awal 13 Des | [`Bukti-P15/UAT-RESULTS-20261213.md`](Bukti-P15/UAT-RESULTS-20261213.md) — arsip 2 respons awal; AI 1,8/5; SUS 65,0 |
| Formulir & skenario UAT | [`Bukti-P15/UAT-FORMS.md`](Bukti-P15/UAT-FORMS.md), [`UAT-PLAN.md`](Bukti-P15/UAT-PLAN.md), [`SUS-KUESIONER.md`](Bukti-P15/SUS-KUESIONER.md) |
| Uji ulang kualitas AI | [`Bukti-P15/AI-QUALITY-RETEST-20261213.md`](Bukti-P15/AI-QUALITY-RETEST-20261213.md) |
| Backup & restore | [`Bukti-P15/RESTORE-DRILL.md`](Bukti-P15/RESTORE-DRILL.md), [`BACKUP-RUN-20261205.txt`](Bukti-P15/BACKUP-RUN-20261205.txt), [`BACKUP-ARTIFACT-RESTORE-20261205.txt`](Bukti-P15/BACKUP-ARTIFACT-RESTORE-20261205.txt) |
| Impor anonim | [`Bukti-P15/IMPORT-ANONIM-20261205.txt`](Bukti-P15/IMPORT-ANONIM-20261205.txt) |
| Smoke test produksi | [`Bukti-P15/PRODUCTION-SMOKE-20261205.txt`](Bukti-P15/PRODUCTION-SMOKE-20261205.txt) |
| Screenshot staging | folder [`Bukti-P15/screenshots-staging/`](Bukti-P15/screenshots-staging/) |

> **Catatan angka:** `UAT-RESULTS-20261213.md` menyimpan respons awal 13 Desember (2 respons; AI 1,8/5; SUS 65,0). Penilaian ulang 15 Desember menjadi 6 respons dengan AI 4,7/5 dan SUS 73,75. Jangan menyebut file 13 Des sebagai angka final.

## Kalau dosen bertanya

- **Apa bukti implementasi mengikuti arsitektur?** `COMPLIANCE.md`, ADR-001/002, dan bukti P15.
- **Apakah UAT lulus?** Form UAT terisi 6 respons; AI 4,7/5 dan SUS 73,75 (di atas target ≥4,0 dan ≥68); 10/10 kasus dinyatakan lulus peserta. Task success rate formal tidak diklaim karena bukti observasi lengkap tidak tercatat. Gate 3 dan feature freeze dinyatakan selesai setelah review presentasi akhir (17 Des 2026).
- **Apa bukti backup/restore?** Backup harian GitHub Actions 02.00 WIB retensi 7 hari; restore ke database baru: 23 tabel, 0 selisih, 29,5 detik; restore artefak backup 28,8 detik.
- **Apakah MVP sudah live?** Ya, lima Must di `https://growpath-staging.vercel.app` dan backend `https://growpath-api.vercel.app`; auth live masih local.
- **Apa batasnya?** Tag v1.0 tidak dibuat di repo, video demo cadangan tidak diperlukan, Sentry belum aktif, auth live belum Supabase Auth, bukti observasi UAT formal belum lengkap.

## Status final

Gate 1 Hijau; lima Must live; UAT final 6 respons (AI 4,7/5, SUS 73,75, 10/10 kasus dinyatakan lulus peserta); **Gate 3 dan feature freeze selesai setelah presentasi akhir direview dosen pengampu (17 Desember 2026)**; tag v1.0 tidak dibuat di repo ini. Bukti rencana tidak sama dengan bukti pelaksanaan.

## Sumber asli di repo

`06_Governance/` (ADR, compliance), `07_Evidence/P15/`, `07_Evidence/P16/FINAL-STATUS-20261219.md`.
