# Database

Folder ini memuat skema dan seed PostgreSQL P13.

```text
db/
  migrations/001_init.sql
  migrations/002_p14.sql
  migrations/003_p15_numeric_value.sql
  seed/seed.sql
```

## Menjalankan

Dari root repo:

```bash
psql "$DATABASE_URL" -f 08_Source/db/migrations/001_init.sql
psql "$DATABASE_URL" -f 08_Source/db/seed/seed.sql
psql "$DATABASE_URL" -f 08_Source/db/migrations/002_p14.sql
psql "$DATABASE_URL" -f 08_Source/db/migrations/003_p15_numeric_value.sql
psql "$DATABASE_URL" -f 08_Source/db/verify_p14.sql
```

Aturan:

- `001_init.sql` menghapus objek Growpath yang sudah ada sebelum membuat ulang. Jalankan hanya di database kosong atau database uji.
- `seed.sql` memuat data uji, bukan data produksi.
- Skor tidak diisi di seed. Skor dihitung Scoring Service.
- Bukti eksekusi ada di `07_Evidence/DDL.png`, `07_Evidence/SEED.png`, dan uji RLS di `07_Evidence/`.

Rujukan:

- `02_Data/erd-3nf.md`
- `02_Data/kamus-data-p13.md`
- `02_Data/seed-data.md`
- `02_Data/P13-31-Kriteria.md`


## Tanpa psql

Mesin tanpa `psql` dapat memakai runner Python:

```bash
pip install -r 08_Source/db/requirements-tools.txt
python 08_Source/db/run_sql.py 08_Source/db/migrations/001_init.sql 08_Source/db/seed/seed.sql 08_Source/db/migrations/002_p14.sql 08_Source/db/verify_p14.sql --yes
```

`DATABASE_URL` dibaca dari environment. `001_init.sql` menghapus tabel Growpath, jadi jangan jalankan tanpa `--yes` di database berisi data.

## Transaksi proses kritis

Proses kritis P14 adalah submit asesmen: menulis skor per kriteria, skor per dimensi, segmen, dan roadmap. Semua penulisan itu berjalan dalam satu transaksi.

- `08_Source/backend/app/services/assessment.py` memanggil repository dengan `commit=False`.
- Hanya ada satu `session.commit()` di akhir, setelah skor dan roadmap siap.
- Kalau satu langkah gagal, commit tidak pernah terjadi dan sesi ditutup tanpa perubahan. Tidak ada skor yang tertinggal tanpa roadmap.

Bukti: `08_Source/backend/tests/test_assessment_transaction.py` memuat tiga tes.

| Tes | Yang dibuktikan |
|---|---|
| `test_kegagalan_saat_simpan_skor_tidak_commit` | Gagal menulis skor, tidak ada commit |
| `test_kegagalan_saat_simpan_roadmap_tidak_commit` | Skor sudah ditulis lalu roadmap gagal, tetap tidak ada commit |
| `test_asesmen_tidak_lengkap_ditolak_sebelum_menulis` | Validasi menolak lebih dulu, belum ada penulisan |

Jalankan dengan:

```bash
cd 08_Source/backend
python -m pytest -q tests/test_assessment_transaction.py
```

## Kenapa tidak ada stored procedure

Aturan skor dan pemilihan rekomendasi ada di Python (`services/scoring.py` dan `services/recommendation.py`). Tujuannya dua: bisa diuji tanpa database, dan dipakai bersama oleh API. Menyalin aturan yang sama ke PL/pgSQL membuat dua sumber kebenaran yang mudah menyimpang, sementara batas transaksi sudah dijaga oleh satu commit di lapisan aplikasi.

Procedure baru masuk akal kalau nanti ada klien yang menulis langsung ke database di luar API, misalnya proses batch. Sampai itu ada, keputusan ini dicatat dan tidak diubah diam-diam.

## Restore ke database baru

Simulasi pemulihan P15 memakai `restore_new_database.py`. Skrip membuat database baru, menjalankan `001_init.sql` dan `002_p14.sql`, menyalin data dari backup logis, menjalankan `verify_p14.sql`, lalu menghapus database drill.

```bash
python 08_Source/db/backup_restore.py backup --out <folder-backup>
python 08_Source/db/restore_new_database.py --source <folder-backup> --database growpath_restore_drill_YYYYMMDD
```

Gunakan `--keep` bila database ingin diperiksa sebelum dihapus. `DATABASE_URL` dibaca dari environment. Skrip membutuhkan `pglast` dan `psycopg` dari `requirements-tools.txt`.

Bukti drill 4 Desember 2026 ada di `07_Evidence/P15/RESTORE-DRILL.md`: 23 tabel, 0 perbedaan, 29,5 detik.


## Impor profil anonim

`import_profiles.py` membaca CSV anonim, memvalidasi kolom, membuat satu user dan satu profil per baris, lalu melaporkan jumlah berhasil. Jalankan pada database uji atau database hasil restore, bukan staging berisi data pengguna.

```bash
python 08_Source/db/import_profiles.py 05_Opportunities/contoh-impor-anonim.csv   --create-tenant --tenant-slug impor-p15-YYYYMMDD --dry-run
```

Hapus `--dry-run` untuk impor. Gunakan `--tenant-id` bila ingin memakai tenant yang sudah ada. Kolom WhatsApp dan email harus kosong kecuali `--allow-contact` diberikan. Rollback: hapus tenant impor atau pulihkan dari backup.

Bukti 5 Desember 2026: 3 baris, 3 user, 3 profil, tenant `impor-p15-20261205`, database drill dihapus. Lihat `07_Evidence/P15/IMPORT-ANONIM-20261205.txt`.
