# QA Pengujian Mendalam — Jawaban Siap Pakai

Dokumen ini untuk menjawab pertanyaan dosen yang menggali detail pengujian. Format: **jawaban singkat yang diucapkan** → **file yang dibuka**.

## 1. "Pengujian kalian apa saja?"

**Jawab:** Ada lima lapisan:
1. **Unit test backend** dengan pytest — 98 lulus, 5 dilewati dengan sengaja dari 103 item.
2. **Black-box / smoke test API** — 15 test case P14, plus smoke test produksi lima Must.
3. **Verifikasi database dan keamanan** — 23 tabel, 38 FK, RLS 10 tabel, trigger append-only, angka rupiah besar.
4. **UAT pengguna** — formulir 6 respons: 2 awal, 2 penilaian ulang AI, 2 revisi SUS; nilai AI 1,8 → 4,7/5; SUS 65,0 → 73,75.
5. **Operasional** — backup/restore ke database baru, restore artefak backup terjadwal, impor profil anonim, uji ulang AI prompt v2, dan ukur ulang performa setelah pindah region.

**Buka:** `00_Bank-Bukti-Pengujian-Growpath-P16.md` atau PDF-nya.

## 2. "Unit test-nya nguji apa aja? Buktinya mana?"

**Jawab:** 13 file tes di `08_Source/backend/tests`:
- aturan skor dan ambang segmen (`test_scoring.py`, 21 tes),
- cakupan rekomendasi 31 kriteria (`test_recommendation_coverage.py`),
- guardrail AI dan retry provider (`test_ai.py`, 17 tes),
- transaksi submit asesmen (`test_assessment_transaction.py`),
- peran dan login lokal 5 peran (`test_local_roles.py`, `test_roles_matrix.py`, `test_role.py`),
- klaim Supabase, validasi setting, kuota konsultasi, numeric rupiah, health check.

Hasil: **98 passed, 5 skipped, 0 gagal** (dijalankan 16 Des 2026). Yang 5 skip itu pasangan peran sama yang memang sudah diuji di tes izin-peran.

**Buka:** `A_Unit-Test-Backend/pytest-output.txt` dan `A_Unit-Test-Backend/README.md`.

## 3. "Unit test-nya cuma mock? Ada tes ke database nyata?"

**Jawab:** Tidak semua mock. Unit test memang memakai fungsi murni, `TestClient`, dan sesi tiruan untuk transaksi. Tapi ada bukti database nyata:
- smoke test P14 27 Nov 2026 ke Supabase nyata: 15 lulus, 2 skip (ditutup manual);
- smoke produksi 5 Des 2026: asesmen 31/31, skor 19,52, 3 milestone, konsultasi AI;
- verifikasi database 16 Des 2026: 23 tabel, 38 FK, 271 kolom, RLS 10 tabel;
- backup/restore ke database baru: 0 beda, 29,5 detik.

**Buka:** `B_Smoke-Test-P14/`, `D_Database-dan-Keamanan/`, `F_Produksi-dan-Performa/`.

## 4. "Bukti UAT asli mana? Berapa responden?"

**Jawab:** Formulir UAT ada di Google Form, saat ini **6 respons**: 2 respons awal 13 Des, 2 penilaian ulang AI 15 Des, dan 2 revisi SUS 15 Des. Pesertanya P-01 dan P-02, peran UMKM, mitra Rumah Setrika. **Nilai awal** AI 1,8/5 dan SUS 65,0. Setelah perbaikan, **penilaian ulang** AI 4,7/5 (P-01 4,6; P-02 4,8) dan **revisi SUS** 73,75 (P-01 75,0; P-02 72,5).

**Buka:** `C_UAT-P15/UAT-RESULTS-20261213.md` (awal), `C_UAT-P15/Catatan-Hasil-Terbaru-15Des2026.md` (terbaru), `C_UAT-P15/UAT-FORMS.md`, dan form online.

## 5. "Kenapa SUS bisa naik dari 65 ke 73,75? Jangan-jangan dikarang?"

**Jawab:** Nilai awal 65,0 dicatat 13 Des 2026. Setelah bug rupiah dan kualitas AI diperbaiki, peserta mengisi revisi SUS pada 15 Des 2026 pukul 16.28–16.29 WIB. Perubahannya tercatat di formulir dan laporan Bab 6.4 Tabel 6.4: P-01 67,5 → 75,0 dan P-02 62,5 → 72,5; rata-rata menjadi 73,75 dengan rumus Brooke. **Nilai lama tidak dihapus** — keduanya ditampilkan. Gate 3 dan feature freeze dinyatakan selesai setelah presentasi akhir direview dosen pengampu (17 Desember 2026); tag v1.0 tidak dibuat di repo ini. Bukti observasi formal yang tidak tercatat tetap menjadi batas bukti.

**Buka:** `C_UAT-P15/Catatan-Hasil-Terbaru-15Des2026.md`, Laporan Akhir Bab 6.4.

## 6. "Kualitas AI diuji bagaimana?"

**Jawab:** Tiga lapis:
- **Probe guardrail 27 Nov 2026**: 9 probe lokal dan 12 item staging; AI menolak permintaan menghitung/mengubah skor, kepastian hukum, data sensitif, pertanyaan di luar konteks, dan mendeteksi prompt injection.
- **Uji ulang teknis prompt v2 13 Des 2026**: lokal 5/5 dan produksi 5/5 pertanyaan dijawab; pertanyaan harga 3/3; waktu sekitar 7 detik per jawaban.
- **Uji pengguna**: nilai awal 1,8/5 → penilaian ulang 4,7/5; uji lanjutan 15 Des 10/10 jawaban succeeded.

Catatan jujur: catatan peserta masih menyebut Q1 saran umum marketplace dan P-01 menilai Q5 kurang relevan untuk jasa setrika.

**Buka:** `C_UAT-P15/AI-PROBE-LOCAL.json`, `AI-PROBE-STAGING.json`, `AI-QUALITY-RETEST-20261213.md`, Laporan Bab 6.4.

## 7. "Database aman? RLS dan trigger benar-benar diuji?"

**Jawab:** Ada dua bukti. Pertama, screenshot uji RLS: login sebagai Tenant 1 dan Tenant 2 tidak saling melihat data antar-tenant. Kedua, verifikasi skema 16 Des 2026: RLS aktif di 10 tabel data tenant dengan 10 policy, dan ada 2 trigger append-only di `progress_log` dan `audit_log` (ditambah 15 trigger updated_at). Di skema juga ada 38 foreign key, 37 check constraint, 12 unique constraint, dan `numeric_value numeric(18,2)`.

**Buka:** `D_Database-dan-Keamanan/Uji-RLS-Tenant-1.png`, `Uji-RLS-Tenant-2.png`, `Uji-Trigger.png`, `verifikasi-database-20261216.txt`.

## 8. "Backup dan restore sudah pernah dicoba?"

**Jawab:** Sudah, berulang:
- 28 Nov 2026: backup drill logis 23 tabel, 250 baris, 0 beda, rollback transaksi OK;
- 4 Des 2026: restore ke database baru 23 tabel, 0 beda, `verify_p14.sql` lulus, 29,5 detik;
- 5 Des 2026: backup terjadwal run pertama sukses (artefak `growpath-backup-1`);
- 5 Des 2026: restore dari artefak tersebut ke database baru, 23 tabel, 0 beda, 28,8 detik.

Catatan: ini restore logis, bukan restore fisik/WAL; database drill dihapus setelah verifikasi.

**Buka:** `E_Backup-Restore-Impor/`.

## 9. "Import data anonim sudah diuji?"

**Jawab:** Sudah, 5 Des 2026: dry-run 3 baris valid lalu rollback; impor 3 profil ke tenant uji; verifikasi jumlah user dan profil; database drill dihapus. Belum ada data mitra asli yang diimpor.

**Buka:** `E_Backup-Restore-Impor/IMPORT-ANONIM-20261205.txt`.

## 10. "Bug yang ditemukan saat pengujian apa aja?"

**Jawab:**
1. Nilai rupiah ≥ Rp1.000.000 gagal disimpan karena `numeric(8,2)` → migrasi 003 ke `numeric(18,2)`, diuji ulang 31/31.
2. Skor 0 dianggap belum dijawab karena pengecekan nilai falsy → diperbaiki menjadi `score === null`.
3. Jawaban AI banyak "Informasi belum tersedia" → prompt v2, `responseSchema`, retry; nilai naik ke 4,7/5.
4. Pesan validasi WhatsApp tidak menjelaskan format → diperbaiki.
5. Submit asesmen sempat tidak atomik / milestone melanggar FK → satu transaksi, roadmap dipastikan ada.
6. Region backend/frontend `iad1` jauh dari DB Seoul → pindah ke `icn1`, `/app` dari ±10 detik menjadi 1,24–1,64 detik.

**Buka:** `B_Smoke-Test-P14/EXECUTION-LOG.md`, `C_UAT-P15/Catatan-Hasil-Terbaru-15Des2026.md`, `F_Produksi-dan-Performa/REGION-FIX-20261215.md`.

## 11. "Task success rate UAT berapa?"

**Jawab:** Peserta menyatakan 10 dari 10 kasus uji dapat diselesaikan (laporan Tabel 6.2), tetapi kami **tidak mengklaim task success rate formal** karena formulir tidak mencatat waktu per tugas, jumlah error per tugas, daftar hadir, persetujuan tertulis, dan foto/rekaman. Karena itu task success rate formal tidak diklaim; Gate 3 dan feature freeze dinyatakan selesai setelah review presentasi akhir 17 Desember 2026.

**Buka:** Laporan Bab 6.4; `02_Batas-Bukti-dan-Yang-Belum-Diuji.md`.

## 12. "Sudah ada tes E2E otomatis seperti Playwright/Vitest?"

**Jawab:** Belum ada suite otomatis Vitest/Playwright di repo untuk frontend. Yang ada: skrip smoke API Python (`08_Source/tests/p14_smoke.py`), unit test backend, serta pengecekan frontend lewat `eslint`, `tsc --noEmit`, `next build`, dan verifikasi manual browser + 19 screenshot desktop/mobile. Ini kami catat sebagai batas bukti, bukan diklaim sudah ada.

**Buka:** `A_Unit-Test-Backend/frontend-checks.txt`, `B_Smoke-Test-P14/TEST-CASES-P14.md`.

## 13. "Load test atau Lighthouse sudah?"

**Jawab:** Belum. Yang sudah adalah pengukuran latensi manual sebelum/sesudah perbaikan region dan bukti fungsi end-to-end. NFR p95, LCP/INP/CLS, dan load test belum dijalankan; rencananya ada di `P13-NFR-Test-Plan.md` tetapi berstatus rencana. Kami tidak mengklaim angka tersebut.

**Buka:** `F_Produksi-dan-Performa/REGION-FIX-20261215.md`; `02_Batas-Bukti-dan-Yang-Belum-Diuji.md`.

## 14. "Transaksi submit asesmen benar-benar rollback di PostgreSQL?"

**Jawab:** Unit test (`test_assessment_transaction.py`) membuktikan alur kode tidak memanggil `commit()` saat penyimpanan skor atau roadmap gagal, tetapi memakai sesi tiruan, bukan rollback PostgreSQL nyata. Bukti rollback transaksi nyata yang ada adalah backup drill 28 Nov 2026 ("Uji rollback transaksi: OK"). Kami sebut ini batas bukti.

**Buka:** `B_Smoke-Test-P14/` dan `E_Backup-Restore-Impor/BACKUP-DRILL.txt`.
