# BUKTI PENGUJIAN GROWPATH — Paket untuk Dosen (P16)

**Proyek:** Growpath — platform advisory UMKM berbasis AI
**Kelompok:** 6 — Kelas R001
**Disusun:** 16 Desember 2026

Folder ini mengumpulkan **file uji asli** dan **ringkasan yang sudah diolah** supaya saat dosen bertanya detail tentang pengujian, kita bisa langsung menunjukkan file-nya.

> **Status final P16:** Semua angka di sini adalah hasil pengujian yang tercatat. **Gate 3 dan feature freeze dinyatakan selesai** setelah presentasi akhir direview dosen pengampu (17 Desember 2026); tag v1.0 tidak dibuat di repositori ini. Bukti observasi formal UAT (waktu tugas, jumlah error, daftar hadir, persetujuan tertulis, foto/rekaman) tidak tercatat sehingga task success rate formal tidak diklaim.

## Mulai dari mana?

| Kalau dosen minta... | Buka |
|---|---|
| Ringkasan semua tes dalam satu dokumen | `Bank-Bukti-Pengujian-Growpath-P16.pdf` atau `00_Bank-Bukti-Pengujian-Growpath-P16.md` |
| Data responden UAT dalam Excel (8 sheet, siap ditunjuk) | `Bukti-Pengujian-UAT-Responden-Growpath-P16.xlsx` |
| Jawaban pertanyaan mendalam | `01_QA-Pengujian-Mendalam.md` |
| Batas bukti / yang belum diuji | `02_Batas-Bukti-dan-Yang-Belum-Diuji.md` |
| Unit test backend (pytest) | `A_Unit-Test-Backend/` |
| 15 test case black-box & smoke P14 | `B_Smoke-Test-P14/` |
| UAT, SUS, penilaian AI, probe guardrail | `C_UAT-P15/` |
| Verifikasi database, ERD, RLS, trigger | `D_Database-dan-Keamanan/` |
| Backup, restore, impor anonim | `E_Backup-Restore-Impor/` |
| Smoke produksi, kesiapan P16, performa region | `F_Produksi-dan-Performa/` |

## Angka kunci terbaru (jangan salah sebut)

- **Unit test backend:** `98 passed, 5 skipped` dari 103 item (skipped disengaja karena duplikat pasangan peran).
- **Frontend:** `eslint` bersih, `tsc --noEmit` bersih, `next build` sukses (16 Des 2026).
- **Smoke P14:** `15 lulus, 0 gagal, 2 skip`; TC-03 & TC-07 ditutup manual 1 Des 2026; TC-13 lulus sebagian di black-box tetapi ambang segmen sudah diuji lengkap di unit test.
- **Database aktual 16 Des 2026:** 23 tabel, 38 FK, 23 PK, 12 UNIQUE, 37 CHECK, 1 view, 23 tabel + 271 kolom (251 kolom tabel dasar + 20 kolom view), RLS di 10 tabel, 2 trigger append-only (`progress_log`, `audit_log`), `numeric_value numeric(18,2)`, seed 31 kriteria / 6 dimensi / 4 segmen / 3 plan; 5 tabel fase 2 ada dan 0 baris.
- **UAT 13 Des 2026 (awal):** 2 respons; nilai AI **1,8/5**; SUS **65,0**.
- **UAT 15 Des 2026 (penilaian ulang):** nilai AI **4,7/5** (P-01 4,6; P-02 4,8); SUS **73,75** (P-01 75,0; P-02 72,5); uji lanjutan aplikasi 2 akun **10/10 jawaban succeeded**.
- **Form UAT total:** **6 respons** (2 respons awal, 2 penilaian ulang AI, 2 revisi SUS).
- **Uji ulang teknis AI (prompt v2):** lokal **5/5**, produksi **5/5**, pertanyaan harga **3/3**.
- **Backup/restore:** restore ke database baru **23 tabel, 0 beda, 29,5 detik**; restore artefak backup terjadwal **23 tabel, 0 beda, 28,8 detik**.
- **Performa setelah pindah region `icn1` (15 Des 2026):** `/app` turun dari sekitar 9,9–10,3 detik menjadi 1,24–1,64 detik; `/app/hasil` dari 7,30 detik menjadi 1,16 detik.

## Link pendukung

- Form UAT: https://docs.google.com/forms/d/e/1FAIpQLSc-wsPZmPbM7_IBnsjlTHvEbOTa8nZABNyTOBo-2InENXFlGQ/viewform
- Folder UAT: https://drive.google.com/drive/folders/1viEDFLL2DwvxTvjZ-yAbZINwZfO6BONv
- Aplikasi: https://growpath-staging.vercel.app
- Backend: https://growpath-api.vercel.app

## Dokumen laporan yang sudah diolah

- `LAPORAN/LaporanAkhir_R001_Growpath.pdf` — Bab 6.4 UAT, Bab 6.5 traceability, Bab 7.
- `C_UAT-P15/UAT-RESULTS-FINAL-20261215.md` — ringkasan hasil UAT final (6 respons; AI 4,7/5; SUS 73,75; 10/10 kasus dinyatakan lulus peserta).
- `Naskah-Presentasi-dan-Panduan-QA-Growpath-P16.pdf` — Bagian 7–11: verifikasi ERD/DB, jenis data, 38 FK, bukti UAT, proyeksi.
- `Growpath-P16-Demo-Day.pdf` — deck 10 slide presentasi.
- `Bank-Bukti-Pengujian-Growpath-P16.pdf` — ringkasan paket ini.
- `Bukti-Pengujian-UAT-Responden-Growpath-P16.xlsx` — workbook Excel 8 sheet berisi data responden langsung P-01 & P-02: ringkasan, profil & jejak 6 respons, 10 skenario UAT, nilai lima jawaban AI (awal vs ulang), SUS 10 butir (awal vs revisi) beserta rumus & grafik, temuan tindak lanjut, dan indeks bukti.

## Aturan menjawab

1. Sebut angka + sumber file-nya.
2. Kalau ditanya "mana buktinya?", buka folder di tabel atas.
3. Kalau ditanya "yang belum apa?", buka `02_Batas-Bukti-dan-Yang-Belum-Diuji.md`.
4. Jangan menampilkan `.env`, kata sandi, token, atau connection string.
