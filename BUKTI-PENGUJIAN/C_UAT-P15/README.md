# C · UAT P15, SUS, dan Kualitas AI

## Angka terbaru (15 Des 2026)

| Ukuran | 13 Des 2026 (awal) | 15 Des 2026 (penilaian ulang) | Target | Status |
|---|---:|---:|---:|---|
| Nilai AI (skala 1–5) | 1,8 | **4,7** (P-01 4,6; P-02 4,8) | ≥ 4,0 | Tercapai pada penilaian ulang |
| SUS | 65,0 | **73,75** (P-01 75,0; P-02 72,5) | ≥ 68 | Tercapai pada revisi SUS |
| Uji lanjutan aplikasi | — | **10/10** jawaban succeeded | — | 15 Des 2026 13.41–13.51 |

- Formulir UAT total **6 respons**: 2 respons awal (13 Des), 2 penilaian ulang AI (15 Des 16.01–16.02), 2 revisi SUS (15 Des 16.28–16.29).
- Nilai lama tidak dihapus; kedua nilai ditampilkan.
- 10/10 kasus uji dinyatakan lulus oleh peserta (Tabel 6.2 laporan). **Bukan task success rate formal** karena waktu tugas, error, daftar hadir, persetujuan, dan observasi belum tercatat.

## File penting

| File | Isi |
|---|---|
| `Catatan-Hasil-Terbaru-15Des2026.md` | Ringkasan olahan hasil 15 Des dari Laporan Bab 6.4 |
| `UAT-RESULTS-20261213.md` | Hasil UAT awal 13 Des (2 respons, AI 1,8, SUS 65,0) beserta temuan |
| `AI-QUALITY-RETEST-20261213.md` | Uji ulang teknis prompt v2: lokal 5/5, produksi 5/5 |
| `AI-PROBE-LOCAL.json`, `AI-PROBE-STAGING.json` | Probe guardrail AI 27 Nov 2026 |
| `UAT-PLAN.md`, `UAT-FORMS.md`, `SUS-KUESIONER.md` | Rencana dan instrumen UAT |
| `UAT-ACCOUNT-CHECK-20261212.txt` | Verifikasi dua akun UAT (full flow 31/31) |
| `UAT-ACCOUNT-CLEAN-20261212.txt` | Pembersihan data uji sebelum UAT |
| `UAT-RERATE-CHAT-TEMPLATE.md`, `UAT-CHAT-TEMPLATE.md`, `UAT-SHARE-PACKAGE.md` | Template penilaian ulang dan paket berbagi |
| `GATE-3-CHECKLIST.md` | Checklist Gate 3 (status awal; belum lulus) |
| `UAT-REPORT.md` | Templat laporan UAT yang belum diisi lengkap |
| `Status-PR15-Asli.md` | README P15 asli |
| `screenshots-staging/` | 6 screenshot staging (konsultasi, log, data usaha, asesmen, mobile) |

## Link

- Form UAT: https://docs.google.com/forms/d/e/1FAIpQLSc-wsPZmPbM7_IBnsjlTHvEbOTa8nZABNyTOBo-2InENXFlGQ/viewform
- Folder UAT: https://drive.google.com/drive/folders/1viEDFLL2DwvxTvjZ-yAbZINwZfO6BONv

## Batas

- Laporan UAT formal belum lengkap → Gate 3, feature freeze, tag v1.0 belum diklaim.
- Catatan peserta: Q1 masih saran umum marketplace; P-01 menilai Q5 kurang relevan untuk jasa setrika.
