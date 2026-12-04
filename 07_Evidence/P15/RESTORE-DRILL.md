# P15 · Bukti Restore ke Database Baru

**Tanggal:** 4 Desember 2026, 19.59–20.00 WIB  
**Metode:** backup logis PostgreSQL, restore ke database baru, verifikasi jumlah baris, lalu database drill dihapus.  
**Target:** database baru `growpath_restore_drill_20261204` pada server Supabase yang sama.  
**Status:** berhasil. Ini bukan restore ke database staging yang berisi data asli.

## 1. Hasil

| Butir | Hasil |
|---|---|
| Backup sumber | 23 tabel, dibuat 4 Desember 2026 19.56 WIB |
| Database target | `growpath_restore_drill_20261204` |
| Skema | `001_init.sql` 160 statement, `002_p14.sql` 4 statement |
| Tabel dibandingkan | 23 |
| Tabel berbeda | **0** |
| Verifikasi skema | `verify_p14.sql` lulus |
| View laporan | `v_assessment_report` 41 baris |
| Durasi restore | **29,5 detik** |
| Batas P15 | 15 menit |
| Database drill | Dihapus setelah verifikasi |

## 2. Angka kunci

| Objek | Jumlah |
|---|---:|
| `tenant` | 4 |
| `user` | 32 |
| `umkm_profile` | 32 |
| `assessment` | 41 |
| `assessment_answer` | 170 |
| `dimension` | 6 |
| `criterion` | 31 |
| `segment` | 4 |
| `roadmap` | 10 |
| `milestone` | 30 |
| `consultation` | 17 |
| `ai_answer_log` | 17 |

## 3. Cara menjalankan

```bash
# 1. Backup logis
python 08_Source/db/backup_restore.py backup --out <folder-backup>

# 2. Restore ke database baru
python 08_Source/db/restore_new_database.py \
  --source <folder-backup> \
  --database growpath_restore_drill_YYYYMMDD
```

`DATABASE_URL` dibaca dari environment. Skrip membuat database baru, menjalankan skema, menyalin data, memverifikasi, lalu menghapus database baru. Opsi `--keep` menyimpan database untuk diperiksa.

## 4. Bukti mentah

- `RESTORE-DRILL-20261204.txt`: log lengkap waktu, 23 tabel, 0 perbedaan, verifikasi, dan durasi.
- `BACKUP-SCRIPT.txt`: backup logis 28 November 2026, arsip.
- `BACKUP-DRILL.txt`: drill schema terpisah 28 November 2026, arsip.

## 5. Batas dan catatan

- Ini restore logis, bukan restore fisik/WAL. Skema dibuat dari migrasi, data disalin dari backup.
- Database target adalah database baru di server yang sama, bukan database staging asli.
- Database drill dihapus setelah verifikasi agar tidak menambah data.
- `pg_dump` tidak dipakai. Backup memakai `COPY` per tabel dan manifest jumlah baris.
- Jangan menjalankan `001_init.sql` pada database berisi data tanpa backup.
- Data pada backup adalah data uji, termasuk akun dan asesmen UAT. Jangan menyebarkan file backup.
