# P15 · Backup Terjadwal

**Tanggal:** 4 Desember 2026  
**Status:** aktif. Secret `DATABASE_URL` sudah diisi dan run pertama berhasil 5 Desember 2026. Lihat `07_Evidence/P15/BACKUP-RUN-20261205.txt`.

## 1. Keputusan

Backup terjadwal memakai GitHub Actions harian, bukan upgrade Supabase Pro. Alasan:

- Supabase Free tidak menyediakan backup harian otomatis.
- GitHub Actions sudah tersedia untuk repo dan tidak menambah biaya.
- Skrip backup logis yang sudah diuji dapat dipakai ulang.
- Artefak disimpan 7 hari, cukup untuk kebutuhan akademik P15.

Konsekuensi:

- Backup berisi data uji. Jangan menyimpan data pribadi mentah.
- Artefak hanya dapat diakses collaborator repo. Jangan mengubah repo menjadi publik dengan data sensitif.
- Retensi 7 hari bukan kebijakan produksi. Untuk produksi, gunakan Supabase Pro atau object storage terpisah.

## 2. Workflow

File: `.github/workflows/p15-backup.yml`

- Jadwal: setiap hari pukul 19.00 UTC, atau 02.00 WIB.
- Manual: `workflow_dispatch`.
- Perintah: `python 08_Source/db/backup_restore.py backup --out backup`.
- Artefak: `growpath-backup-<run_number>`, retensi 7 hari.
- Jika secret `DATABASE_URL` belum ada, workflow melewati backup dengan pesan, bukan gagal.

## 3. Cara mengaktifkan

1. Buka repo GitHub, `Settings` > `Secrets and variables` > `Actions`.
2. Tambahkan repository secret `DATABASE_URL` berisi connection string Supabase.
3. Buka tab `Actions`, pilih `P15 scheduled backup`, lalu `Run workflow`.
4. Periksa log dan unduh artefak.
5. Simpan tangkapan layar dan nomor run di `07_Evidence/P15/`.

Jangan menaruh nilai secret di repo, issue, pull request, atau dokumen.

## 4. Bukti run pertama

| Butir | Hasil |
|---|---|
| Waktu | 5 Desember 2026 00.33 WIB |
| Run | https://github.com/ayato1110/growpath-architecture/actions/runs/47388274715 |
| Status | Success, sekitar 29 detik |
| Artefak | `growpath-backup-1`, 21.950 byte, retensi 7 hari |
| Tabel | 23 tabel, jumlah baris tercatat di `07_Evidence/P15/BACKUP-RUN-20261205.txt` |
| Secret | `DATABASE_URL` tidak tampil di log |
| Restore artefak | Berhasil, 23 tabel, 0 perbedaan, 28,8 detik |

Jadwal berikutnya berjalan otomatis pukul 19.00 UTC atau 02.00 WIB. Restore dari artefak GitHub sudah diuji 5 Desember 2026: 23 tabel, 0 perbedaan, 28,8 detik. Lihat `07_Evidence/P15/BACKUP-ARTIFACT-RESTORE-20261205.txt`.

## 5. Pemulihan

1. Unduh artefak backup.
2. Jalankan `python 08_Source/db/restore_new_database.py --source <folder> --database growpath_restore_drill_YYYYMMDD`.
3. Periksa hasil `verify_p14.sql` dan jumlah baris.
4. Hapus database drill setelah verifikasi.

Bukti drill 4 Desember 2026: 23 tabel, 0 perbedaan, 29,5 detik. Lihat `07_Evidence/P15/RESTORE-DRILL.md`.

## 6. Batas

- RPO: 24 jam bila workflow berjalan setiap hari.
- RTO: di bawah 15 menit berdasarkan drill 4 Desember 2026 dan restore artefak 5 Desember 2026 (28,8 detik).
- Backup logis bukan point-in-time recovery.
- Jangan menjalankan backup terhadap database yang sedang di-restore atau dimigrasi.
- Jangan mengklaim backup terjadwal berhasil sebelum run pertama tercatat.
