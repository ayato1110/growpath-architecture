# 07_Evidence/P15 — Bukti UAT dan Operasional (Status Final P16)

**Diperbarui:** 19 Desember 2026  
**Status:** final P16. Dokumen rencana/templat P15 di folder ini disimpan sebagai arsip historis.

## 1. Hasil UAT final

| Metrik | Awal 13 Des 2026 | Final 15 Des 2026 | Target | Status |
|---|---:|---:|---:|---|
| Respons formulir | 2 | **6** (2 awal, 2 penilaian ulang AI, 2 revisi SUS) | — | Lengkap |
| Nilai AI (1–5) | 1,8 | **4,7** (P-01 4,6; P-02 4,8) | ≥ 4,0 | Tercapai |
| Skor SUS | 65,0 | **73,75** (P-01 75,0; P-02 72,5) | ≥ 68 | Tercapai |
| Kasus uji dinyatakan lulus peserta | — | **10/10** | — | Tercapai |
| Uji lanjutan aplikasi (2 akun) | — | **10/10** jawaban `succeeded` | — | Tercapai |

Peserta: P-01 dan P-02, mitra Rumah Setrika. Ringkasan lengkap: [`UAT-RESULTS-FINAL-20261215.md`](UAT-RESULTS-FINAL-20261215.md); angka awal diarsipkan di [`UAT-RESULTS-20261213.md`](UAT-RESULTS-20261213.md).

## 2. Bukti operasional

| Bukti | File |
|---|---|
| Verifikasi dua akun UAT | `UAT-ACCOUNT-CHECK-20261212.txt`, `UAT-ACCOUNT-CLEAN-20261212.txt` |
| Uji ulang teknis AI prompt v2 | `AI-QUALITY-RETEST-20261213.md` |
| Probe guardrail AI | `AI-PROBE-LOCAL.json`, `AI-PROBE-STAGING.json` |
| Backup terjadwal dan restore artefak | `BACKUP-RUN-20261205.txt`, `BACKUP-ARTIFACT-RESTORE-20261205.txt` |
| Restore ke database baru | `RESTORE-DRILL.md`, `RESTORE-DRILL-20261204.txt` |
| Impor profil anonim | `IMPORT-ANONIM-20261205.txt` |
| Smoke test produksi lima Must | `PRODUCTION-SMOKE-20261205.txt` |
| Region fix dan hasil ukur | `../P16/REGION-FIX-20261215.md` |

## 3. Status gate

Gate 3 dan feature freeze **dinyatakan selesai** setelah presentasi akhir direview dosen pengampu pada 17 Desember 2026. Ringkasan status final: [`../P16/FINAL-STATUS-20261219.md`](../../08_Phase_H_Architecture_Change_Management/FINAL-STATUS-20261219.md).

## 4. Dokumen arsip historis

Dokumen rencana/templat P15 berikut tetap disimpan untuk jejak audit, dengan penanda arsip di bagian atas: `UAT-PLAN.md`, `UAT-FORMS.md`, `UAT-REPORT.md`, `UAT-RERATE-CHAT-TEMPLATE.md`, `UAT-SHARE-PACKAGE.md`, `PANDUAN-TESTING-UMKM.md`, `GAP-ANALYSIS.md`, `GATE-3-CHECKLIST.md`, `UAT-RESULTS-20261213.md`, `AI-QUALITY-RETEST-20261213.md`.

## 5. Aturan bukti

- Bukti rencana tidak sama dengan bukti pelaksanaan.
- Angka final merujuk `UAT-RESULTS-FINAL-20261215.md` dan laporan akhir Bab 6.4.
- Data pribadi peserta dianonimkan; jangan menampilkan kata sandi atau token.
