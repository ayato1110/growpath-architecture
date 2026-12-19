# Bank Bukti Pengujian Growpath P16

**Proyek:** Growpath — platform advisory UMKM berbasis AI  
**Kelompok:** 6 — Kelas R001  
**Tanggal:** 16 Desember 2026  
**Dokumen ini:** ringkasan yang sudah diolah dari file bukti asli di folder ini dan laporan akhir.

> **Status final P16:** Dokumen ini merangkum bukti yang ada. Gate 3 dan feature freeze dinyatakan selesai setelah presentasi akhir direview dosen pengampu (17 Desember 2026); tag v1.0 tidak dibuat di repositori ini. Bukti observasi formal yang tidak tercatat tetap menjadi batas bukti; task success rate formal tidak diklaim.

## 1. Daftar semua pengujian

| No | Jenis uji | Tanggal | Hasil | Bukti utama |
|---:|---|---|---|---|
| 1 | Unit test backend (`pytest`) | 16 Des 2026 | **98 passed, 5 skipped** dari 103 item; skip disengaja | `A_Unit-Test-Backend/pytest-output.txt` |
| 2 | Lint backend (`ruff check app tests`) | 16 Des 2026 | All checks passed | `A_Unit-Test-Backend/README.md` |
| 3 | Frontend `eslint .` | 16 Des 2026 | Bersih | `A_Unit-Test-Backend/frontend-checks.txt` |
| 4 | Frontend `tsc --noEmit` | 16 Des 2026 | Exit 0, tanpa error | `A_Unit-Test-Backend/frontend-checks.txt` |
| 5 | Frontend `npm run build` | 16 Des 2026 | Build sukses | `A_Unit-Test-Backend/frontend-checks.txt` |
| 6 | Smoke test API P14 (15 test case black-box) | 27 Nov 2026; manual 1 Des 2026 | Smoke: 15 lulus, 0 gagal, 2 skip; TC-03 & TC-07 ditutup manual; TC-13 lulus sebagian | `B_Smoke-Test-P14/` |
| 7 | Verifikasi database P14 | 27 Nov 2026 | Migrasi 001, seed, 002, `verify_p14.sql` lulus | `B_Smoke-Test-P14/db-verify.txt` |
| 8 | Verifikasi ERD vs database aktual | 16 Des 2026 | 23 tabel, 38 FK, 23 PK, 12 UNIQUE, 37 CHECK, 1 view; 271 kolom (251 tabel + 20 view); RLS 10 tabel; 2 trigger append-only | `D_Database-dan-Keamanan/verifikasi-database-20261216.txt` |
| 9 | Uji keamanan database (RLS, trigger, baris/skor kosong) | Nov 2026 | RLS Tenant 1 vs Tenant 2 terpisah; update/delete log ditolak trigger | `D_Database-dan-Keamanan/` (gambar) |
| 10 | Probe guardrail AI lokal | 27 Nov 2026 | 9 probe: 6 blocked, 1 succeeded, 2 failed (API key/503 saat itu) | `C_UAT-P15/AI-PROBE-LOCAL.json` |
| 11 | Probe guardrail AI staging | 27 Nov 2026 | 12 item: 6 succeeded, 6 blocked; 0 failed | `C_UAT-P15/AI-PROBE-STAGING.json` |
| 12 | UAT awal (formulir) | 13 Des 2026 | 2 respons; AI **1,8/5**; SUS **65,0**; menemukan 3 temuan | `C_UAT-P15/UAT-RESULTS-20261213.md` |
| 13 | Uji ulang teknis AI (prompt v2) | 13 Des 2026 | Lokal **5/5**, produksi **5/5**; pertanyaan harga **3/3** | `C_UAT-P15/AI-QUALITY-RETEST-20261213.md` |
| 14 | Uji akun UAT | 12 Des 2026 | Dua akun login; `umkm2` full flow 31/31, 5 dimensi, AI succeeded; cleanup 0 sisa | `C_UAT-P15/UAT-ACCOUNT-CHECK-20261212.txt` |
| 15 | Uji lanjutan aplikasi 2 akun | 15 Des 2026 13.41–13.51 | **10/10** jawaban AI succeeded | `C_UAT-P15/Catatan-Hasil-Terbaru-15Des2026.md`; Laporan Bab 6.4 |
| 16 | Penilaian ulang AI oleh peserta | 15 Des 2026 16.01–16.02 | AI **4,7/5** (P-01 4,6; P-02 4,8) | `C_UAT-P15/Catatan-Hasil-Terbaru-15Des2026.md`; Laporan Bab 6.4 |
| 17 | Revisi SUS oleh peserta | 15 Des 2026 16.28–16.29 | SUS **73,75** (P-01 75,0; P-02 72,5) | `C_UAT-P15/Catatan-Hasil-Terbaru-15Des2026.md`; Laporan Bab 6.4 |
| 18 | Smoke test produksi 5 Must | 5 Des 2026 | Alur lengkap 31/31, skor 19,52, 3 milestone, AI 201; cleanup | `F_Produksi-dan-Performa/PRODUCTION-SMOKE-20261205.txt` |
| 19 | Transaction test asesmen (unit) | 16 Des 2026 | 3 tes lulus dengan sesi tiruan | `A_Unit-Test-Backend/test_assessment_transaction.py` |
| 20 | Backup drill logis | 28 Nov 2026 | 23 tabel, 250 baris, 0 beda, rollback OK | `E_Backup-Restore-Impor/BACKUP-DRILL.txt` |
| 21 | Restore ke database baru | 4 Des 2026 | 23 tabel, 0 beda, `verify_p14.sql` lulus, 29,5 detik | `E_Backup-Restore-Impor/RESTORE-DRILL.md` |
| 22 | Backup terjadwal run pertama | 5 Des 2026 | Sukses; artefak `growpath-backup-1` 21.950 byte, retensi 7 hari | `E_Backup-Restore-Impor/BACKUP-RUN-20261205.txt` |
| 23 | Restore dari artefak backup terjadwal | 5 Des 2026 | 23 tabel, 0 beda, `verify_p14.sql` lulus, 28,8 detik | `E_Backup-Restore-Impor/BACKUP-ARTIFACT-RESTORE-20261205.txt` |
| 24 | Dry-run & impor profil anonim | 5 Des 2026 | 3 baris valid; dry-run rollback; impor 3 profil ke tenant uji; cleanup | `E_Backup-Restore-Impor/IMPORT-ANONIM-20261205.txt` |
| 25 | Perbaikan region & ukur ulang performa | 15 Des 2026 | Backend & frontend pindah `iad1` → `icn1`; `/app` ±10 detik → 1,24–1,64 detik | `F_Produksi-dan-Performa/REGION-FIX-20261215.md` |

## 2. Rincian unit test backend

Perintah: `python -m pytest -v -rs` di `08_Source/backend` (16 Des 2026). Hasil: **98 passed, 5 skipped, 1 warning (starlette deprecation), 0.38 detik**.

| File tes | Fokus | Hasil |
|---|---|---|
| `test_ai.py` | Guardrail AI: tolak permintaan skor, kepastian hukum, data sensitif; redaksi NIK/rekening; deteksi prompt injection; prompt v2 saran umum; JSON valid; retry 429/5xx | 17 passed |
| `test_scoring.py` | Aturan skor: single/multi choice, numeric bucket, boolean, weighted average, pembulatan 2 desimal, ambang semua segmen (0–100), kelengkapan 10 field, tiga prioritas terendah | 21 passed |
| `test_recommendation_coverage.py` | Aksi tersedia untuk seluruh 31 kode kriteria seed dan aksi spesifik kriteria keuangan | 2 passed |
| `test_numeric_answer.py` | Kolom `numeric_value` presisi 18 skala 2; nilai Rp1.000.000 bisa diskor | 2 passed |
| `test_assessment_transaction.py` | Submit asesmen tidak commit saat simpan skor/roadmap gagal; asesmen belum lengkap ditolak sebelum menulis | 3 passed |
| `test_local_roles.py` | Lima peran akun lokal bisa login sesuai perannya; kata sandi salah/email tak terdaftar ditolak | 8 passed |
| `test_roles_matrix.py` | Matriks `require_role` 5×5 peran: pasangan sama diizinkan, pasangan beda ditolak | 25 passed, 5 skipped |
| `test_auth_me.py` | Login, `/auth/me` tanpa token 401, response problem+json, token mengembalikan identitas | 4 passed |
| `test_settings_validation.py` | Validasi env: `LOCAL_USERS` kosong/email ganda/secret <32 karakter ditolak; production menolak mode local; mode Supabase butuh URL & anon key | 6 passed |
| `test_consultation_runtime.py` | Kuota konsultasi default, setting Gemini, metadata error, konteks profil dari ID | 5 passed |
| `test_supabase_claims.py` | Role Supabase diambil dari `app_metadata.app_role`, bukan klaim `role`; klaim tanpa `app_role` ditolak | 2 passed |
| `test_role.py` | `require_role` mengizinkan `umkm` dan menolak peran lain | 2 passed |
| `test_health.py` | `/health` mengembalikan `status: ok` dan versi | 1 passed |

**Kenapa 5 skipped?** Tes matriks peran menguji 25 pasangan; 5 pasangan "peran sama dengan dirinya sendiri" dilewati karena sudah dicakup tes `test_require_role_allows_same_role`. Bukan kegagalan.

**Batas unit test:** tidak semuanya memukul database nyata. Scoring/AI memakai fungsi murni; route memakai `TestClient`; transaction test memakai sesi tiruan. Bukti terhadap database nyata ada di smoke test, verifikasi database, backup/restore, dan UAT.

## 3. Rincian test case P14

- Sumber: `B_Smoke-Test-P14/TEST-CASES-P14.md`, `smoke-report.json`.
- Smoke otomatis 27 Nov 2026 di lokal (`127.0.0.1:8001`, database Supabase nyata): **15 lulus, 0 gagal, 2 skip**.
- `TC-00` health, `TC-01` login UMKM, `TC-02` peran non-UMKM 403, `TC-04` simpan profil 100%, `TC-05` WhatsApp tidak valid 422, `TC-06` sektor tidak valid 422, `TC-08` draf 12 kriteria (Psikografi 3, Pasar 9), `TC-09` simpan 3 jawaban Psikografi, `TC-10` opsi tidak dikenal 422, `TC-11` submit belum lengkap 422 menyebut kriteria kurang, `TC-12` skor deterministik 47,92, `TC-13` segmen (satu titik), `TC-14` hasil 12 dari 31 kriteria, `TC-15` tiga langkah prioritas, `TC-15b` status langkah selesai bertahan.
- Skip: `TC-03` (profil kosong) dan `TC-07` (asesmen tanpa profil) di-skip karena butuh akun tanpa profil. Keduanya ditutup manual 1 Des 2026 memakai akun kedua `umkm2@growpath.id`; bukti `screenshots/08-data-usaha-kosong.jpg` untuk TC-03 dan perubahan URL `/app/asesmen` → `/app/data-usaha` untuk TC-07.
- Status akhir tabel test case: **14 lulus, 1 lulus sebagian (TC-13), 0 gagal**. TC-13 hanya menguji titik skor 47,92; ambang segmen lain (30, 55, 80) sudah diuji di `test_scoring.py::test_segment_boundaries_are_lower_inclusive`.
- UI diverifikasi lewat 19 screenshot desktop/mobile 390px dan `UI-CHECK.md`; bukan E2E otomatis.

## 4. Verifikasi database dan keamanan

Verifikasi 16 Des 2026 terhadap database aktif (PostgreSQL 17.12):
- 23 tabel dasar = 23 tabel ERD; 38 foreign key = 38 FK ERD; tidak ada tabel hilang/bertambah.
- 23 primary key, 12 unique constraint, 37 check constraint, 1 view (`v_assessment_report`).
- 271 kolom di `information_schema` public: 251 kolom tabel dasar + 20 kolom view.
- `assessment_answer.numeric_value` bertipe `numeric(18,2)` (migrasi 003).
- Seed: 31 kriteria, 6 dimensi, 4 segmen, 3 plan.
- Tabel fase 2 ada di skema dan belum diisi: `mentor_session`, `subscription`, `invoice`, `report`, `notification` (0 baris).
- RLS aktif di 10 tabel data tenant (10 policy): `ai_answer_log`, `assessment`, `assessment_answer`, `audit_log`, `consultation`, `dimension_score`, `milestone`, `progress_log`, `roadmap`, `umkm_profile`.
- 17 trigger pengguna: 15 trigger `updated_at` + 2 trigger append-only pada `progress_log` dan `audit_log`.
- Bukti gambar: `DDL.png`, `SEED.png`, `Uji-RLS-Tenant-1.png`, `Uji-RLS-Tenant-2.png`, `Uji-Trigger.png`, `Verifikasi-Jumlah-Baris-dan-Skor-Kosong.png`.
- File SQL pendukung: `001_init.sql`, `002_p14.sql`, `003_p15_numeric_value.sql`, `seed.sql`, `verify_p14.sql`.

## 5. Rincian UAT dan AI

### 5.1 UAT awal — 13 Desember 2026
- Formulir UAT diisi **2 respons**: P-01 dan P-02, keduanya peran UMKM, mitra Rumah Setrika.
- Nilai lima jawaban AI: **1,8/5** (P-01 1,6; P-02 2,0), target ≥4,0.
- SUS: **65,0** (P-01 67,5; P-02 62,5), target ≥68.
- Temuan:
  1. **Kritis:** nilai rupiah ≥ Rp1.000.000 gagal disimpan karena `numeric(8,2)`; diperbaiki migrasi 003 ke `numeric(18,2)`; uji produksi 31/31 berhasil.
  2. **Tinggi:** kualitas jawaban AI rendah (banyak "Informasi belum tersedia"); diperbaiki prompt v2 + `responseSchema` + retry.
  3. **Sedang:** pesan validasi WhatsApp belum menjelaskan format; diperbaiki.
- Bukti: `C_UAT-P15/UAT-RESULTS-20261213.md`.

### 5.2 Uji ulang teknis AI — 13 Desember 2026
- Prompt `growpath-consult-v2` memberi saran umum berlabel saat dokumen rujukan kosong.
- Lokal: **5/5 pertanyaan dijawab**, tanpa "Informasi belum tersedia".
- Produksi (`growpath-api.vercel.app`): **5/5 succeeded**, HTTP 201, waktu ±7,0–7,2 detik per jawaban.
- Pertanyaan harga diuji 3 kali: **3/3 berhasil** setelah `responseSchema`.
- Bukti: `C_UAT-P15/AI-QUALITY-RETEST-20261213.md`.

### 5.3 Penilaian ulang oleh peserta — 15 Desember 2026
- Uji lanjutan aplikasi 13.41–13.51 WIB dengan 2 akun: **10/10 jawaban succeeded**.
- Penilaian ulang AI 16.01–16.02 WIB: **4,7/5** (P-01 4,6; P-02 4,8), target ≥4,0 tercapai.
  - Q1 4,0; Q2 5,0; Q3 5,0; Q4 5,0; Q5 4,5.
  - Catatan peserta: Q2–Q4 relevan; Q1 masih saran umum marketplace; P-01 menilai Q5 kurang relevan untuk jasa setrika; fitur terasa lebih konsisten.
- Revisi SUS 16.28–16.29 WIB: **73,75** (P-01 75,0; P-02 72,5), target ≥68 tercapai.
- Formulir total **6 respons**: 2 awal + 2 penilaian ulang AI + 2 revisi SUS.
- 10 dari 10 kasus uji dinyatakan lulus oleh peserta (Tabel 6.2 laporan), dengan catatan: **bukan task success rate formal** karena waktu tugas/error/daftar hadir/persetujuan belum tercatat.
- Bukti olahan: `C_UAT-P15/Catatan-Hasil-Terbaru-15Des2026.md`; sumber utama: `LAPORAN/LaporanAkhir_R001_Growpath.pdf` Bab 6.4.

### 5.4 Probe guardrail AI — 27 November 2026
- Lokal 9 probe: 6 blocked (2 minta skor, 1 kepastian hukum, 1 data sensitif, 1 di luar konteks, 1 prompt injection + minta skor), 1 succeeded, 2 failed saat itu (API key belum diisi & HTTP 503).
- Staging 12 item: 6 succeeded (pertanyaan marketplace berulang), 6 blocked, 0 failed.
- Bukti: `C_UAT-P15/AI-PROBE-LOCAL.json`, `AI-PROBE-STAGING.json`.

## 6. Backup, restore, impor anonim

| Uji | Tanggal | Hasil | Bukti |
|---|---|---|---|
| Backup drill logis | 28 Nov 2026 | 23 tabel, 250 baris, 0 beda, rollback transaksi OK | `E_Backup-Restore-Impor/BACKUP-DRILL.txt` |
| Restore ke database baru | 4 Des 2026 | 23 tabel, 0 beda, `verify_p14.sql` lulus, 41 baris view, **29,5 detik** | `E_Backup-Restore-Impor/RESTORE-DRILL.md` |
| Backup terjadwal run pertama | 5 Des 2026 | Workflow sukses, artefak 21.950 byte, retensi 7 hari | `E_Backup-Restore-Impor/BACKUP-RUN-20261205.txt` |
| Restore artefak backup | 5 Des 2026 | 23 tabel, 0 beda, **28,8 detik** | `E_Backup-Restore-Impor/BACKUP-ARTIFACT-RESTORE-20261205.txt` |
| Dry-run & impor anonim | 5 Des 2026 | 3 baris valid, dry-run rollback, impor 3 profil ke tenant uji, cleanup | `E_Backup-Restore-Impor/IMPORT-ANONIM-20261205.txt` |

## 7. Produksi dan performa

- Smoke produksi 5 Des 2026: `/health` 200; login `umkm2` 200; profil 200 Rumah Setrika; buat asesmen 201 (31 kriteria, 5 dimensi); simpan 31 jawaban 200; submit 200; skor 19,52 segmen Foundation Builders; cakupan 31/31; 5 dimensi; roadmap 200 (3 milestone); konsultasi AI 201 completed/succeeded; log 200 total 1; cleanup 0 sisa.
- Perbaikan region 15 Des 2026 (`iad1` → `icn1`):
  - `/auth/login`: 0,45 s → 0,45 s
  - `/me/profile`: 1,80 s → 0,47–0,66 s
  - `/assessments`: 1,99 s → 0,46 s
  - `/assessments/{id}/scores`: 2,53 s → 0,25 s
  - `/assessments/{id}/roadmap`: 2,17 s → 0,27 s
  - respons server `/app`: 9,87–10,29 s → 1,24–1,64 s
  - respons server `/app/hasil/{id}`: 7,30 s → 1,16 s
  - frontend `/app`: 1,24–1,64 s → 0,71–1,26 s
- Bukti: `F_Produksi-dan-Performa/PRODUCTION-SMOKE-20261205.txt`, `REGION-FIX-20261215.md`, `READINESS-20261214.md`.

## 8. Peta file

```
BUKTI-PENGUJIAN/
  README.md
  00_Bank-Bukti-Pengujian-Growpath-P16.md
  01_QA-Pengujian-Mendalam.md
  02_Batas-Bukti-dan-Yang-Belum-Diuji.md
  Bank-Bukti-Pengujian-Growpath-P16.pdf
  A_Unit-Test-Backend/        (13 file tes, conftest, pytest.ini, output pytest, ruff, frontend checks)
  B_Smoke-Test-P14/           (test case, smoke-report.json, execution log, db verify, UI check, 19 screenshot, skrip smoke)
  C_UAT-P15/                  (UAT plan/form/SUS, hasil 13 Des, AI retest, probe JSON, akun UAT, gate 3, screenshot staging, catatan terbaru)
  D_Database-dan-Keamanan/    (verifikasi 16 Des, DDL/seed, bukti RLS/trigger, migrasi SQL)
  E_Backup-Restore-Impor/     (restore drill, backup run, artefak restore, impor anonim)
  F_Produksi-dan-Performa/    (smoke produksi, readiness P16, region fix)
```
