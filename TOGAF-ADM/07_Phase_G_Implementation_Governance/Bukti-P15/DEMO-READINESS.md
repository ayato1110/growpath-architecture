# P15 · Checklist Kesiapan Demo

> **Arsip historis (snapshot 4 Desember 2026).** Demo Day P16 terlaksana 17 Desember 2026; Gate 3 dan feature freeze dinyatakan selesai setelah presentasi akhir direview dosen pengampu. Status final: `07_Evidence/P16/FINAL-STATUS-20261219.md`; deck dan naskah final ada di `09_Pitch/`.


**Tanggal:** 4 Desember 2026  
**Status:** aplikasi sudah ter-deploy dan dua akun teruji. Demo belum siap sampai data demo, video cadangan, dan latihan 7 menit selesai.

## 1. Target demo

- URL frontend: `https://growpath-staging.vercel.app`
- URL backend: `https://growpath-api.vercel.app`
- Database: Supabase Seoul, PostgreSQL 17
- Akun demo: `umkm@growpath.id` dan `umkm2@growpath.id`
- Kata sandi: diserahkan di luar repo, jangan ditempel di slide atau dokumen publik
- Durasi demo: 7 menit untuk Gate 3, 20 menit untuk Demo Day
- Data demo: data uji yang sudah disetujui, bukan data pribadi mitra

## 2. Kesiapan aplikasi

| Butir | Status | Catatan |
|---|---|---|
| Build 31 kriteria dan dashboard | Siap | PR #62 merged dan deploy produksi 5 Desember 2026 |
| Login dua akun UMKM | Siap | `umkm` dan `umkm2` berhasil login di produksi |
| Data usaha | Ada | Perlu data demo yang rapi |
| Asesmen 31 kriteria | Siap | API produksi mengembalikan 31 kriteria; halaman lima aspek tampil |
| Hasil, segmen, lima dimensi | Ada | Perlu uji produksi |
| Rencana aksi | Ada | Perlu uji produksi |
| Konsultasi AI | Ada | Siapkan lima pertanyaan dan cadangan |
| Log jawaban | Ada | Perlu uji filter tanggal |
| Dashboard | Ada | Perlu uji aktivitas terakhir |
| HTTPS | Ada | Vercel |
| Akses dosen | Sebagian | URL publik dan login terbuka; kredensial demo belum diserahkan |

## 3. Akun dan data demo

- [x] Akun `umkm` bisa login di produksi.
- [x] Akun `umkm2` bisa login di produksi.
- [x] Profil kedua akun terpisah.
- [ ] Data usaha tidak memakai nomor atau alamat asli.
- [ ] Asesmen sudah selesai dan menghasilkan skor.
- [ ] Rencana aksi punya tiga milestone.
- [ ] Lima pertanyaan AI sudah disiapkan.
- [ ] Log berisi jawaban yang bisa dibuka.
- [ ] Kata sandi demo dikirim ke dosen di luar repo.

## 4. Perangkat dan jaringan

- [ ] Laptop utama terisi daya.
- [ ] Browser yang dipakai sudah diuji.
- [ ] Zoom browser 100% dan 200% diuji.
- [ ] Internet utama tersedia.
- [ ] Tethering cadangan aktif dan diuji.
- [ ] Kabel atau adaptor proyektor tersedia.
- [ ] Suara dan notifikasi dimatikan.
- [ ] Tab lain ditutup.

## 5. Video dan tangkapan layar cadangan

- [ ] Rekaman layar alur lima Must.
- [ ] Video demo 3–5 menit.
- [ ] Tangkapan layar setiap layar utama.
- [ ] File cadangan disimpan di dua tempat.
- [ ] Video cadangan bisa diputar tanpa internet.

Jika demo live gagal, video cadangan boleh diputar dengan pengurangan nilai sesuai aturan dosen. Jangan mengklaim demo live berhasil jika hanya memutar video.

## 6. Runbook 7 menit

| Waktu | Bagian | Aksi |
|---:|---|---|
| 0.00–0.45 | Pembuka | Masalah, mitra, tujuan |
| 0.45–1.30 | Data usaha | Tunjukkan profil dan kelengkapan |
| 1.30–2.30 | Asesmen | Tunjukkan lima aspek dan 31 kriteria |
| 2.30–3.15 | Hasil | Skor, segmen, lima dimensi |
| 3.15–4.00 | Rencana | Tiga langkah prioritas |
| 4.00–4.45 | Konsultasi | Satu pertanyaan dan jawaban |
| 4.45–5.15 | Log dan dashboard | Log, filter, aktivitas |
| 5.15–6.15 | UAT dan SUS | Hasil asli, bukan klaim |
| 6.15–7.00 | Roadmap dan penutup | Fase 2, biaya, ajakan |

## 7. Pembagian peran saat demo

| Peran | Orang | Tugas |
|---|---|---|
| Presenter | Ripa | Narasi dan waktu |
| Operator | Bagas | Menjalankan aplikasi |
| Jaringan | Haikal | Internet, proyektor, video cadangan |
| Data | Wisnu | Akun dan data demo |
| Pencatat | Farras | Waktu, pertanyaan dosen, umpan balik |

## 8. Sebelum tampil

- [ ] Deploy produksi dari `main` diverifikasi.
- [ ] `/health` menjawab `ok`.
- [ ] Login diuji 30 menit sebelum tampil.
- [ ] Alur lima Must diuji dari akun demo.
- [ ] Kuota AI cukup.
- [ ] Log dan dashboard tidak kosong.
- [ ] Tidak ada data pribadi di layar.
- [ ] Tidak ada label demo, dummy, atau simulasi pada UI.
- [ ] Video cadangan siap.

## 9. Setelah tampil

- [ ] Catat pertanyaan dosen.
- [ ] Catat masukan peer review.
- [ ] Catat kegagalan atau bug.
- [ ] Simpan tangkapan layar dan video.
- [ ] Perbaiki temuan sebelum P16.

## 10. Status

Belum siap. Jangan menandai kesiapan demo sebelum deploy final, akun, data, jaringan, dan video cadangan diuji.
