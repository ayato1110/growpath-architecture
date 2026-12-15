# Perbaikan Region Fungsi Backend · 15 Desember 2026

**Status:** region proyek `growpath-api` di Vercel sudah diubah dari `iad1` ke `icn1` (Seoul). Redeploy produksi dipicu lewat PR ini. Hasil ukur setelah deploy dicatat menyusul di dokumen ini.

## Masalah

- Fungsi backend Vercel berjalan di `iad1` (Virginia), sedangkan database Supabase berada di Seoul (`ap-northeast-2`). Header `x-vercel-id` menunjukkan `sin1::iad1::...`.
- Setiap panggilan yang menyentuh database butuh sekitar 2 detik. `/health` hanya 0,4 detik karena tidak menyentuh database.
- Beranda memanggil profil, daftar asesmen, skor, roadmap, dan konsultasi secara berurutan, total sekitar 10 detik. Ini mepet batas waktu fungsi Vercel dan sesekali jatuh ke error boundary "Halaman tidak dapat dimuat".

## Yang sudah dikerjakan

- PR #115: panggilan Beranda dan Hasil dijalankan paralel.
- PR #116: Beranda tinggal dua gelombang panggilan.
- Proyek `growpath-api` di Vercel: Function Region diubah dari `iad1` ke `icn1`. Hanya satu region, sesuai batas paket Hobby.
- Tidak ada perubahan kode pada dokumen ini. Deployment baru dipicu oleh merge ke `main`.

## Verifikasi

- Cek header `x-vercel-id` dari `https://growpath-api.vercel.app/health` setelah deploy selesai: fungsi harus `icn1`.
- Ukur ulang waktu panggilan database dan `/app` setelah deploy.
- Uji ulang `/app` beberapa kali muat untuk memastikan error boundary tidak muncul lagi.
