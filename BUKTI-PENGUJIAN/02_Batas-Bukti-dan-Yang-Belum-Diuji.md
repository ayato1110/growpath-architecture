# Batas Bukti dan Yang Belum Diuji

Dokumen ini penting supaya jawaban ke dosen tetap jujur. **Jangan mengubah batas bukti menjadi klaim yang tidak didukung data.**

## 1. Status gate dan batas bukti

| Hal | Status sebenarnya | Catatan |
|---|---|---|
| Gate 3 | **Selesai** setelah presentasi akhir direview dosen pengampu (17 Desember 2026) | Status final laporan/P16 |
| Feature freeze | **Selesai** bersama Gate 3 setelah review presentasi akhir | Tidak menambah fitur setelah 17 Des 2026 |
| Tag `v1.0` | Tidak dibuat di repositori ini | Status gate dicatat di laporan dan bukti P16 |
| Laporan UAT formal | Formulir UAT 6 respons; 10/10 kasus dinyatakan lulus peserta | Bukti observasi formal (waktu tugas, jumlah error per tugas, daftar hadir, persetujuan tertulis, foto/rekaman) tidak tercatat |
| Task success rate formal | Tidak diklaim | Form UAT tidak mencatat waktu/error per tugas |

## 2. Celah teknis pengujian

| Celah | Penjelasan | Bukti/rujukan |
|---|---|---|
| Tes frontend otomatis (Vitest/Playwright) | Belum ada suite otomatis di repo. Frontend dicek lewat `eslint`, `tsc --noEmit`, `next build`, verifikasi manual, dan screenshot | `A_Unit-Test-Backend/frontend-checks.txt`; `08_Source/README.md` |
| Rollback PostgreSQL nyata untuk submit asesmen | Unit test transaksi memakai sesi tiruan; belum ada tes yang memaksa error di PostgreSQL nyata saat submit | `A_Unit-Test-Backend/test_assessment_transaction.py`; `07_Evidence/P15/README.md` |
| Load test & Web Vitals | Belum ada load test p95; Lighthouse LCP/INP/CLS belum dijalankan. Yang ada: ukur latensi manual sebelum/sesudah region fix | `02`/`P13-NFR-Test-Plan.md` (rencana); `REGION-FIX-20261215.md` |
| Jalur Supabase Auth | Sudah ditulis tetapi belum diuji karena tidak ada kredensial di mesin pengembangan; bukti login memakai mode local | `08_Source/README.md` bagian Mode Supabase Auth |
| TC-13 black-box | Hanya satu titik skor (47,92) yang diuji di smoke; ambang segmen lengkap diuji di unit test | `B_Smoke-Test-P14/TEST-CASES-P14.md`; `test_scoring.py` |
| Data mitra asli untuk impor | Impor anonim baru diuji dengan 3 baris sintetis; belum ada data mitra asli | `E_Backup-Restore-Impor/IMPORT-ANONIM-20261205.txt` |
| Uji penetrasi / audit keamanan menyeluruh | Belum ada. Yang ada: RLS 10 tabel, role-based access unit test, guardrail AI, tidak ada service role key di browser | `D_Database-dan-Keamanan/`, `test_ai.py`, `test_roles_matrix.py` |
| Catatan AI masih kurang untuk sebagian pertanyaan | Peserta masih menilai Q1 saran umum marketplace dan P-01 menilai Q5 kurang relevan untuk jasa setrika | Laporan Bab 6.4 |
| 5 unit test di-skip | Disengaja: pasangan peran sama yang sudah diuji terpisah. Bukan kegagalan | `A_Unit-Test-Backend/pytest-output.txt` |

## 3. Batas dari bukti yang sudah ada

- Backup/restore adalah **restore logis** (dump/restore tabel), bukan restore fisik/WAL.
- Smoke test P14 27 Nov 2026 dijalankan di lokal dan staging; staging diverifikasi ulang di P15.
- Angka UAT final (AI 4,7/5 dan SUS 73,75) berasal dari **penilaian ulang peserta 15 Des 2026** yang tercatat di formulir, bukan dari sesi tatap muka baru.
- Form UAT total 6 respons adalah 2 peserta × 3 pengisian (awal, penilaian ulang AI, revisi SUS), bukan 6 peserta berbeda.
- Uji data UAT memakai akun demo `umkm@growpath.id` dan `umkm2@growpath.id`; data uji dibersihkan setelah pengujian.
- Semua screenshot dan log yang dibagikan tidak memuat kata sandi, token, atau connection string.

## 4. Kalimat aman untuk presentasi

> "Gate 3 dan feature freeze dinyatakan selesai setelah presentasi akhir direview dosen pengampu, 17 Desember 2026. Yang sudah kami miliki: 98 unit test lulus, smoke test P14 dan produksi, verifikasi database 23 tabel/38 FK/RLS 10 tabel, UAT final 6 respons dengan nilai AI 4,7/5 dan SUS 73,75, serta backup/restore 0 selisih. Kami tidak mengklaim task success rate formal karena bukti observasi lengkap tidak tercatat."
