# Requirements Management — Artefak

**Tujuan fase (berjalan di seluruh siklus):** menyimpan, menelusuri, dan memvalidasi kebutuhan agar tetap konsisten dari visi sampai pengujian.

## Jawaban 30 detik

“Requirements Management bukan satu fase sekali jalan; kita menjaga traceability dari kebutuhan ke use case, user story, tabel, layar, tes, dan UAT. Buktinya traceability matrix 15 baris, use case, user story, cross-review, serta UAT plan/form dan hasil UAT di folder Bukti-P15 Fase G.”

## Artefak di folder ini

| Artefak | File | Kegunaan saat ditanya |
|---|---|---|
| Traceability matrix | [`P13-Traceability-Matrix.md`](P13-Traceability-Matrix.md) | 15 baris: kebutuhan → use case → tabel → layar → tes/bukti. |
| Use case | [`use-cases.md`](use-cases.md) | 9 use case UC-01–UC-09 dari login sampai dashboard. |
| User story & acceptance criteria | [`P13-User-Stories.md`](P13-User-Stories.md) | 8 user story yang menurunkan kebutuhan fungsional. |
| Cross-review | [`P13-CROSS-REVIEW.md`](P13-CROSS-REVIEW.md) | Review silang use case, ERD, DDL, konsistensi kebutuhan. |
| UAT plan | [`UAT-PLAN.md`](UAT-PLAN.md) | Rencana UAT, tugas, kriteria, SUS, peran peserta. |
| Formulir UAT | [`UAT-FORMS.md`](UAT-FORMS.md) | Lembar persetujuan, daftar hadir, tugas T1–T10, penilaian lima jawaban AI, SUS. |

> Bukti hasil UAT, screenshot, backup/restore, dan bukti operasional lain ada di [`../07_Phase_G_Implementation_Governance/Bukti-P15/`](../07_Phase_G_Implementation_Governance/Bukti-P15/). Angka terbaru 15 Des (6 respons, AI 4,7/5, SUS 73,75) ada di laporan akhir Bab 6.4 dan panduan naskah P16.

## Kalau dosen bertanya

- **Bagaimana menelusuri kebutuhan?** Buka `P13-Traceability-Matrix.md`; setiap kebutuhan dipetakan ke use case, tabel, layar, dan bukti.
- **Ada berapa use case dan user story?** 9 use case dan 8 user story.
- **Bagaimana kebutuhan divalidasi?** Lewat cross-review, UAT plan/form, uji UAT, dan penilaian SUS/AI; hasilnya dicatat dengan kode peserta P-01/P-02.
- **Apa status validasi?** Form UAT terisi 6 respons total (2 awal 13 Des, 2 penilaian ulang AI 15 Des, 2 revisi SUS 15 Des). Nilai AI naik 1,8 → 4,7/5; SUS 65,0 → 73,75; 10/10 kasus uji dinyatakan lulus oleh peserta. Gate 3 dan feature freeze dinyatakan selesai setelah presentasi akhir direview dosen pengampu (17 Des 2026); bukti observasi formal yang tidak tercatat tetap menjadi batas bukti dan task success rate formal tidak diklaim.
- **Bagaimana perubahan kebutuhan dikelola?** Lewat change request (lihat Fase H) dan pembaruan traceability.

## Status jujur

Traceability matrix, use case, user story, dan instrumen UAT ada. Bukti pelaksanaan UAT final ada di `07_Phase_G_Implementation_Governance/Bukti-P15/UAT-RESULTS-FINAL-20261215.md`. UAT awal 13 Des 2026 diarsipkan di `Bukti-P15/UAT-RESULTS-20261213.md` (2 respons). Status final: Gate 3 dan feature freeze selesai setelah review presentasi akhir 17 Des 2026; tag v1.0 tidak dibuat di repo.

## Sumber asli di repo

`06_Governance/P13-Traceability-Matrix.md`, `01_Business/use-cases.md`, `01_Business/P13-User-Stories.md`, `07_Evidence/P13-CROSS-REVIEW.md`, `07_Evidence/P15/UAT-PLAN.md`, `07_Evidence/P15/UAT-FORMS.md`.
