# P15 · Status PR15 dan kesiapan UAT

**Diperbarui:** 4 Desember 2026  
**Arti PR15:** pekerjaan rumah sebelum P15, bukan pull request GitHub.

## 1. Status butir PR15

| Butir PR15 | Status | Bukti atau catatan |
|---|---|---|
| Gap analysis per domain | Ada, perlu pembaruan | `GAP-ANALYSIS.md`; bagian 1–5 adalah snapshot 27 November, status 1 Desember ada di dalamnya |
| Jadwal UAT terkonfirmasi | Dijadwalkan ulang | Semula 5 Desember 2026 10.00 WIB; kini 6–7 Desember 2026, jam final menunggu konfirmasi mitra |
| Skenario UAT berbasis tugas | Diperbarui 4 Desember | `UAT-PLAN.md`, sepuluh tugas, lima Must, 31 kriteria, dan penilaian lima jawaban AI |
| Kuesioner SUS 10 butir | Ada | `SUS-KUESIONER.md` |
| Formulir UAT | Diperbarui 4 Desember | `UAT-FORMS.md`, termasuk profil peserta dan lembar penilaian AI |
| Backup dan restore | Sebagian | Backup logis 28 November 0 selisih; restore ke database baru dalam 15 menit belum diuji |
| Transaksi proses kritis | Ada, bukti terbatas | Submit asesmen satu commit; tes memakai sesi tiruan, bukan rollback PostgreSQL nyata |
| Konsultasi AI dan log jawaban | Ada, teruji live 2 Desember | Gemini 3.5 Flash-Lite; `AI-PROBE-*`, `screenshots-staging/` |
| Dokumentasi route/endpoint | Sebagian | `08_Source/docs/routes.md`; OpenAPI kontrak 15 path, runtime 14 path |
| TCO 12 bulan | Ada, menunggu review | `04_Technology/P15-TCO.md`; PR #61 masih open |
| Staging | Ada | https://growpath-staging.vercel.app dan https://growpath-api.vercel.app |
| Lima Must | Empat ada; dashboard dan 31 kriteria dalam PR #62 | Beranda sudah punya skor/progres; PR #62 mengaktifkan 31 kriteria dan aktivitas terakhir |

## 2. Kondisi aplikasi yang diverifikasi 4 Desember

- `main` `44019cc`, `dev` `b8c4aa8`, isi sama.
- Produksi Vercel aktif; deploy produksi 2 Desember 2026 15.41 WIB.
- `/health` menjawab `status: ok`, versi `0.1.0`, `auth: local`.
- Database Supabase Seoul, PostgreSQL 17.12: 31 kriteria aktif, 5 dimensi scored.
- Baseline tes backend: `92 passed, 5 skipped` setelah PR #62; frontend lint dan build bersih.
- Uji lokal dengan database staging: 31 jawaban, submit, hasil 31/31, 5 dimensi, 3 milestone.
- Akun staging: `umkm` dan `umkm2` disiapkan untuk UAT; `umkm2` sudah ditambahkan ke environment Vercel pada 4 Desember dan menunggu deploy berikutnya.

## 3. Bukti AI

- `AI-PROBE-LOCAL.json`: sembilan probe lokal.
- `AI-PROBE-STAGING.json`: dua belas item, termasuk guardrail skor, hukum, data sensitif, dan luar konteks.
- `screenshots-staging/01-konsultasi-jawaban.png` dan `02-log.png`.
- Model `gemini-3.5-flash-lite`; 3.8/3.6 Flash timeout dan 3.7 Flash 503 pada free tier saat diuji.

Catatan: probe staging baru membuktikan satu pertanyaan substantif berulang. Kualitas lima jawaban untuk UAT belum terbukti sampai peserta benar-benar menilai.

## 4. Urutan berikutnya

1. Review dan merge PR #62 ke `dev`, lalu sinkronkan ke `main`.
2. Verifikasi deploy produksi dan login `umkm2`.
3. Konfirmasi tanggal baru UAT dengan mitra dan kirim pengingat.
4. Jalankan UAT, isi formulir, hitung SUS, dan tulis laporan.
5. Uji restore ke database baru dalam 15 menit.
6. Tambahkan backup terjadwal.
7. Susun roadmap, rencana migrasi, checklist demo, dan checklist Gate 3.
8. Feature freeze setelah UAT dan dry-run.

## 5. Aturan

- Jangan menulis hasil UAT, nilai AI, atau skor SUS sebelum sesi.
- Jangan mengklaim backup terbukti penuh; yang sudah diuji baru salinan logis.
- Jangan mengklaim Gate 3 atau tag v1.0 sebelum bukti dan persetujuan ada.
- Jangan menambah fitur baru setelah feature freeze.
