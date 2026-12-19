# B · Smoke Test dan 15 Test Case P14

**Tanggal eksekusi:** 27 November 2026; penutupan manual 1 Desember 2026.

## Ringkasan

- Smoke otomatis API di lokal dengan database Supabase nyata: **15 lulus, 0 gagal, 2 skip**.
- Skip: TC-03 dan TC-07 butuh akun tanpa profil; keduanya ditutup manual 1 Des 2026 memakai akun kedua `umkm2@growpath.id`.
- Status tabel test case: **14 lulus, 1 lulus sebagian (TC-13), 0 gagal**.
- TC-13 di smoke hanya menguji satu titik skor (47,92). Semua ambang segmen (0, 30, 55, 80, 100) diuji di unit test `A_Unit-Test-Backend/test_scoring.py`.
- 19 screenshot desktop/mobile 390px ada di `screenshots/`.

## File penting

| File | Isi |
|---|---|
| `TEST-CASES-P14.md` | 15 test case lengkap dengan langkah, hasil, status |
| `smoke-report.json` | Hasil mentah smoke test per TC (15 lulus, 2 skip) |
| `EXECUTION-LOG.md` | Log eksekusi database, bug yang ditemukan, perbaikan |
| `db-verify.txt` | Ringkasan verifikasi database P14 27 Nov 2026 |
| `UI-CHECK.md` | Perbandingan UI implementasi vs prototipe |
| `GATE-2-CHECKLIST.md` | Status Gate 2 saat P14 |
| `p14_smoke.py` | Skrip smoke test live |
| `Status-P14-Asli.md` | README P14 asli |
| `screenshots/` | 19 gambar alur dan mobile |

## Catatan jujur

- Smoke test sendiri bukan UAT dan tidak mengukur SUS atau nilai pengguna.
- UI diverifikasi manual lewat screenshot, bukan E2E otomatis.
