# P15 · Status PR15 dan kesiapan UAT

> **Arsip historis (snapshot 13 Desember 2026).** UAT final 15 Desember 2026: 6 respons; AI 4,7/5; SUS 73,75; 10/10 kasus dinyatakan lulus peserta. Gate 3 dan feature freeze dinyatakan selesai setelah presentasi akhir direview dosen pengampu (17 Desember 2026); tag v1.0 tidak dibuat di repo. Status final ada di `07_Evidence/P16/FINAL-STATUS-20261219.md`.


**Diperbarui:** 13 Desember 2026  
**Arti PR15:** pekerjaan rumah sebelum P15, bukan pull request GitHub.

## 1. Status butir PR15

| Butir PR15 | Status | Bukti atau catatan |
|---|---|---|
| Gap analysis per domain | Ada, diperbarui | `GAP-ANALYSIS.md`; snapshot lama disimpan, update 4 Desember ada di dalamnya |
| Jadwal UAT terkonfirmasi | Form terisi 13 Desember 2026 | Jadwal mitra sebelumnya 6–7 Desember tidak tercatat sebagai pelaksanaan |
| Skenario UAT berbasis tugas | Siap | `UAT-PLAN.md`, sepuluh tugas, lima Must, 31 kriteria, dan penilaian lima jawaban AI |
| Kuesioner SUS 10 butir | Ada | `SUS-KUESIONER.md` |
| Formulir UAT | Siap | `UAT-FORMS.md`, termasuk profil peserta dan lembar penilaian AI |
| Data UAT di akun `umkm` | Ada, jangan dihapus | Profil Rumah Setrika/Ratna Dewi dibuat 13 Desember 2026; bagian dari bukti UAT |
| Hasil UAT | Ada, perlu validasi ulang | `UAT-RESULTS-20261213.md`: 2 respons, SUS 65,0, nilai AI 1,8. Uji ulang prompt v2 lokal dan produksi: 5/5 pertanyaan dijawab (`AI-QUALITY-RETEST-20261213.md`). Nilai peserta belum diukur ulang; template di `UAT-RERATE-CHAT-TEMPLATE.md` |
| Panduan peserta | Siap dibagikan | Google Docs: https://docs.google.com/document/d/1x2Wk63uep0HNM6wR8_dYwYpLQ4pAXt7hR9a3eUYFNA8/edit |
| Folder UAT | Siap dibagikan | https://drive.google.com/drive/folders/1viEDFLL2DwvxTvjZ-yAbZINwZfO6BONv |
| Kata sandi UAT | Ada di Google Docs | Hanya untuk akun uji; jangan disebar di luar sesi |
| Form UAT daring | Siap | Satu formulir empat bagian: https://docs.google.com/forms/d/e/1FAIpQLSc-wsPZmPbM7_IBnsjlTHvEbOTa8nZABNyTOBo-2InENXFlGQ/viewform |
| Verifikasi akun UMKM | Lulus | `UAT-ACCOUNT-CHECK-20261212.txt`: dua akun login, umkm2 full flow 31/31, 5 dimensi, AI succeeded |
| Akun UAT kosong | Siap | `UAT-ACCOUNT-CLEAN-20261212.txt`: dua profil, asesmen, dan konsultasi dihapus; login 200, profil 404 |
| Paket share mitra | Siap | `UAT-SHARE-PACKAGE.md`, `UAT-CHAT-TEMPLATE.md` |
| Backup dan restore | Lulus drill baru | Restore ke database baru 23 tabel, 0 perbedaan, 29,5 detik; lihat `RESTORE-DRILL.md` |
| Backup terjadwal | Aktif, run pertama dan restore artefak sukses | Run 47388274715, artefak `growpath-backup-1`, restore 23 tabel 0 perbedaan 28,8 detik |
| Transaksi proses kritis | Ada, bukti terbatas | Submit asesmen satu commit; tes memakai sesi tiruan, bukan rollback PostgreSQL nyata |
| Konsultasi AI dan log jawaban | Ada, teruji live 2 Desember | Gemini 3.5 Flash-Lite; `AI-PROBE-*`, `screenshots-staging/` |
| Dokumentasi route/endpoint | Sebagian | `08_Source/docs/routes.md`; OpenAPI kontrak 15 path, runtime 14 path |
| TCO 12 bulan | Selesai | `04_Technology/P15-TCO.md`; PR #61 merged |
| Migrasi/impor anonim | Skrip dan uji drill selesai | `IMPORT-ANONIM-20261205.txt`; 3 baris, 3 profil, database drill dihapus. Belum ada data mitra asli |
| Staging | Ada dan diperbarui | https://growpath-staging.vercel.app dan https://growpath-api.vercel.app |
| Lima Must | Selesai di kode dan produksi | PR #62 merged; 31 kriteria dan dashboard aktif di produksi |

## 2. Kondisi aplikasi yang diverifikasi 5 Desember 2026

- `main` `539877c`, `dev` `8d50bfb`, isi sama.
- Deploy produksi 5 Desember 2026 00.08 WIB; frontend dan backend status Ready.
- `/health` menjawab `status: ok`, versi `0.1.0`, `auth: local`.
- Database Supabase Seoul, PostgreSQL 17.12: 31 kriteria aktif, 5 dimensi scored.
- Tes backend: `92 passed, 5 skipped`.
- Frontend lint dan build bersih.
- Uji produksi: login `umkm` dan `umkm2` berhasil, assessment baru mengembalikan 31 kriteria lima dimensi, halaman asesmen menampilkan lima aspek.
- Uji lokal dengan database staging: 31 jawaban, submit, hasil 31/31, 5 dimensi, 3 milestone.
- Data asesmen uji `umkm2` dibersihkan agar peserta UAT mulai dari kondisi bersih. Profil uji tetap ada.

## 3. Bukti AI

- `AI-PROBE-LOCAL.json`: sembilan probe lokal.
- `AI-PROBE-STAGING.json`: dua belas item, termasuk guardrail skor, hukum, data sensitif, dan luar konteks.
- `screenshots-staging/01-konsultasi-jawaban.png` dan `02-log.png`.
- Model `gemini-3.5-flash-lite`; 3.8/3.6 Flash timeout dan 3.7 Flash 503 pada free tier saat diuji.

Catatan: probe staging baru membuktikan satu pertanyaan substantif berulang. Kualitas lima jawaban untuk UAT belum terbukti sampai peserta benar-benar menilai.

## 4. Urutan berikutnya

1. Konfirmasi tanggal dan jam final UAT 6–7 Desember 2026, lalu kirim pengingat.
2. Jalankan UAT dengan dua pelaku UMKM atau proksi berprofil jelas.
3. Isi formulir, nilai lima jawaban AI, hitung SUS, dan tulis laporan.
4. Tambahkan secret `DATABASE_URL`, jalankan workflow backup, dan simpan bukti run pertama.
5. Siapkan dry-run pitch 7 menit dan peer review.
6. Feature freeze setelah UAT dan dry-run.
7. Tag v1.0 setelah temuan Gate 3 diperbaiki.

## 5. Aturan

- Jangan menulis hasil UAT, nilai AI, atau skor SUS sebelum sesi.
- Jangan mengklaim backup terjadwal aktif sebelum run pertama berhasil.
- Jangan mengklaim Gate 3 atau tag v1.0 sebelum bukti dan persetujuan ada.
- Jangan menambah fitur baru setelah feature freeze.
