# D · Verifikasi Database dan Keamanan

**Tanggal verifikasi:** 16 Desember 2026 (database aktif). **Bukti gambar:** 27 November 2026 (P14) dan bukti terkait.

## Angka kunci

| Objek | Jumlah / nilai | Cocok dengan ERD? |
|---|---|---|
| Tabel dasar (public) | 23 | Ya, 23 tabel ERD |
| Foreign key | 38 | Ya, 38 FK ERD |
| Primary key | 23 | 1 per tabel |
| Unique constraint | 12 | — |
| Check constraint | 37 | — |
| View | 1: `v_assessment_report` | — |
| Kolom | 271 di `information_schema` public = 251 kolom tabel dasar + 20 kolom view | Kamus lengkap ada di panduan Bagian 8 |
| `assessment_answer.numeric_value` | `numeric(18,2)` | Migrasi 003 |
| Seed | 31 kriteria, 6 dimensi, 4 segmen, 3 plan | Sesuai |
| Tabel fase 2 | 5 tabel ada, 0 baris: `mentor_session`, `subscription`, `invoice`, `report`, `notification` | Sesuai; belum dipakai |
| RLS | Aktif di 10 tabel data tenant (10 policy) | — |
| Trigger pengguna | 17 = 15 `updated_at` + 2 append-only (`progress_log`, `audit_log`) | — |

Daftar 10 tabel ber-RLS: `ai_answer_log`, `assessment`, `assessment_answer`, `audit_log`, `consultation`, `dimension_score`, `milestone`, `progress_log`, `roadmap`, `umkm_profile`.

## File penting

| File | Isi |
|---|---|
| `verifikasi-database-20261216.txt` | Hasil verifikasi 16 Des 2026 (tanpa kredensial) |
| `db-verify.txt` | Salinan verifikasi P14 27 Nov 2026 |
| `DDL.png`, `SEED.png` | Bukti DDL dan seed |
| `Uji-RLS-Tenant-1.png`, `Uji-RLS-Tenant-2.png` | Uji isolasi tenant dengan RLS |
| `Uji-Trigger.png` | Uji trigger append-only menolak update/delete |
| `Verifikasi-Jumlah-Baris-dan-Skor-Kosong.png` | Verifikasi jumlah baris dan skor kosong |
| `001_init.sql`, `002_p14.sql`, `003_p15_numeric_value.sql`, `seed.sql`, `verify_p14.sql` | SQL pendukung |

## Cara baca jika ditanya

- **"ERD cocok dengan DB?"** → 23 tabel dan 38 FK sama; tidak ada tabel hilang/bertambah; 271 kolom termasuk 20 kolom view.
- **"RLS benar-benar jalan?"** → ada 2 screenshot tenant berbeda + 10 tabel RLS di database aktif.
- **"Append-only di mana?"** → trigger di `progress_log` dan `audit_log`; screenshot `Uji-Trigger.png`.
- **"Rupiah besar?"** → `numeric_value numeric(18,2)`; migrasi `003_p15_numeric_value.sql`; unit test `test_numeric_answer.py`; uji produksi 31/31.
- **"Database-nya di mana?"** → PostgreSQL 17.12 region Seoul (`ap-northeast-2`), sesuai `04_Technology/P15-Deployment.md` dan `REGION-FIX-20261215.md`.
