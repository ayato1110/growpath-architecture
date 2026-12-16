# Perbaikan Region Fungsi Backend · 15 Desember 2026

**Status:** region proyek `growpath-api` di Vercel sudah diubah dari `iad1` ke `icn1` (Seoul), redeploy produksi selesai, dan hasil ukur sudah dicatat di bagian 3.

## Masalah

- Fungsi backend Vercel berjalan di `iad1` (Virginia), sedangkan database Supabase berada di Seoul (`ap-northeast-2`). Header `x-vercel-id` menunjukkan `sin1::iad1::...`.
- Setiap panggilan yang menyentuh database butuh sekitar 2 detik. `/health` hanya 0,4 detik karena tidak menyentuh database.
- Beranda memanggil profil, daftar asesmen, skor, roadmap, dan konsultasi secara berurutan, total sekitar 10 detik. Ini mepet batas waktu fungsi Vercel dan sesekali jatuh ke error boundary "Halaman tidak dapat dimuat".

## Yang sudah dikerjakan

- PR #115: panggilan Beranda dan Hasil dijalankan paralel.
- PR #116: Beranda tinggal dua gelombang panggilan.
- Proyek `growpath-api` di Vercel: Function Region diubah dari `iad1` ke `icn1`. Hanya satu region, sesuai batas paket Hobby.
- Proyek `growpath-staging` (frontend): Function Region diubah dari `iad1` ke `icn1` pada 15 Desember 2026. Hasil ukur setelah redeploy dicatat di bagian 4.
- Tidak ada perubahan kode pada dokumen ini. Deployment baru dipicu oleh merge ke `main`.

## Verifikasi

- Cek header `x-vercel-id` dari `https://growpath-api.vercel.app/health` setelah deploy selesai: fungsi harus `icn1`.
- Ukur ulang waktu panggilan database dan `/app` setelah deploy.
- Uji ulang `/app` beberapa kali muat untuk memastikan error boundary tidak muncul lagi.

## 3. Hasil setelah deploy

**Header region:** `X-Vercel-Id: sin1::icn1::...`, sebelumnya `sin1::iad1::...`.

| Ukur | Sebelum (region `iad1`) | Sesudah (region `icn1`) |
|---|---|---|
| `/auth/login` | 0,45 detik | 0,45 detik |
| `/me/profile` | 1,80 detik | 0,47 sampai 0,66 detik |
| `/assessments` | 1,99 detik | 0,46 detik |
| `/assessments/{id}/scores` | 2,53 detik | 0,25 detik |
| `/assessments/{id}/roadmap` | 2,17 detik | 0,27 detik |
| Respons server `/app` | 9,87 sampai 10,29 detik | 1,24 sampai 1,64 detik |
| Respons server `/app/hasil/{id}` | 7,30 detik | 1,16 detik |
| Navigasi browser `/app` | sekitar 10 detik, sesekali error boundary | sekitar 1 detik, h1 "Rumah Setrika" tampil |

Catatan:

- Ada jeda singkat saat deployment baru saja selesai; setelah halaman dimuat ulang, `/app` konsisten cepat dan error boundary tidak muncul lagi.
- Console browser hanya mencatat satu error dari skrip pihak ketiga `docs.google.com/forms`, bukan dari aplikasi.
- Hasil ukur diambil 15 Desember 2026 dari akun `umkm@growpath.id`.

## 4. Hasil setelah frontend pindah ke icn1

**Header frontend:** `X-Vercel-Id: sin1::icn1::...`, sebelumnya `sin1::iad1::...`.

| Ukur | Sebelum (frontend `iad1`) | Sesudah (frontend `icn1`) |
|---|---|---|
| Respons server `/app` | 1,24 sampai 1,64 detik | 0,71 sampai 1,26 detik |

Catatan: database berada di Seoul, jadi backend tetap di `icn1`. Memindahkan backend ke `sin1` akan menambah jarak ke database dan berpotensi memperlambat setiap query.
