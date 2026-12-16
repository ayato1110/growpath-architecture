# E · Backup, Restore, dan Impor Anonim

| Uji | Tanggal | Hasil | File |
|---|---|---|---|
| Backup drill logis | 28 Nov 2026 | 23 tabel, 250 baris, 0 beda, rollback transaksi OK | `BACKUP-DRILL.txt`, `BACKUP-SCRIPT.txt` |
| Restore ke database baru | 4 Des 2026 | 23 tabel, 0 beda, `verify_p14.sql` lulus, 41 baris view, **29,5 detik** | `RESTORE-DRILL.md`, `RESTORE-DRILL-20261204.txt` |
| Backup terjadwal run pertama | 5 Des 2026 | Workflow sukses, artefak `growpath-backup-1` 21.950 byte, retensi 7 hari | `BACKUP-RUN-20261205.txt` |
| Restore artefak backup terjadwal | 5 Des 2026 | 23 tabel, 0 beda, **28,8 detik**, `verify_p14.sql` lulus | `BACKUP-ARTIFACT-RESTORE-20261205.txt` |
| Dry-run & impor profil anonim | 5 Des 2026 | Dry-run 3 baris rollback; impor 3 profil ke tenant uji; cleanup | `IMPORT-ANONIM-20261205.txt` |

## Catatan

- Restore yang diuji adalah **restore logis** (dump/restore), bukan restore fisik/WAL.
- Database drill dihapus setelah verifikasi; database staging/produksi tidak disentuh.
- Impor anonim baru memakai 3 baris sintetis; belum ada data mitra asli.
- Run backup terjadwal GitHub Actions: https://github.com/ayato1110/growpath-architecture/actions/runs/47388274715
