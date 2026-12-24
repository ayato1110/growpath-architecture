# P15 · Gate 3 Dry-run Pitch Checklist

> **Arsip historis (status per tanggal dokumen).** Hasil UAT final: 6 respons, nilai AI 4,7/5, SUS 73,75, dan 10/10 kasus dinyatakan lulus peserta. Gate 3 dan feature freeze dinyatakan selesai setelah presentasi akhir direview dosen pengampu (17 Desember 2026). Status final: [UAT-RESULTS-FINAL-20261215.md](UAT-RESULTS-FINAL-20261215.md) dan [FINAL-STATUS-20261219.md](../../08_Phase_H_Architecture_Change_Management/FINAL-STATUS-20261219.md).


**Tanggal:** 4 Desember 2026  
**Status snapshot 4 Des 2026:** belum lulus saat itu. **Status final P16:** selesai setelah presentasi akhir direview dosen pengampu (17 Desember 2026).  
**Sumber:** Skenario Project ASP R001 halaman 34.

## 1. Definition of Done dosen

| No | Butir Gate 3 | Status 4 Desember | Bukti yang harus ada | Pemilik |
|---:|---|---|---|---|
| 1 | MVP feature-complete, ter-deploy, dan bisa diakses dosen | Lulus deploy; kredensial dosen belum diserahkan | PR #62 merged, deploy produksi 5 Desember 2026, URL dan akun diuji | Bagas/Haikal |
| 2 | Laporan UAT dengan bukti dan skor SUS | Sebagian | Form 2 respons; SUS 65,0; AI 1,8; laporan lengkap belum | Farras |
| 3 | Architecture Roadmap dan rencana migrasi tersedia | Lulus | PR #66 merged, roadmap dan migration plan tersedia | Ripa/Wisnu |
| 4 | Restore backup terbukti berhasil | Lulus | `07_Evidence/P15/RESTORE-DRILL.md`, 23 tabel, 0 perbedaan, 29,5 detik | Wisnu |
| 5 | Dry-run pitch 7 menit di depan kelas | Belum | Deck/script 7 menit, catatan waktu, umpan balik | Ripa |
| 6 | Peer review berantai | Belum | Formulir 1 kekuatan, 1 risiko, 1 masukan per kelompok | Ripa |

## 2. Butir 1 · MVP feature-complete dan akses dosen

- [x] PR #62 merge ke `dev`.
- [x] `dev` disinkronkan ke `main` melalui PR #68 dan #69.
- [x] Deploy produksi selesai 5 Desember 2026 00.08 WIB; frontend dan backend Ready.
- [x] Login `umkm@growpath.id` dan `umkm2@growpath.id` diuji di produksi.
- [x] Alur lima Must diuji lengkap di produksi: data usaha, 31 kriteria, hasil, rencana, konsultasi, log, dashboard. Bukti: `PRODUCTION-SMOKE-20261205.txt`.
- [x] URL frontend dan backend dicatat.
- [ ] Akun demo dan kata sandi diserahkan di luar repo.
- [x] Halaman login dapat dibuka publik tanpa protection yang menghalangi.

Catatan: jangan menulis "sudah ter-deploy" sebelum URL produksi diuji setelah merge.

## 3. Butir 2 · Laporan UAT dan SUS

- [ ] UAT dijalankan dengan minimal dua pelaku UMKM atau proksi berprofil jelas.
- [ ] Setiap peserta memakai akun dan profil sendiri.
- [ ] Sepuluh tugas dicatat berhasil, gagal, atau dilewati.
- [ ] Lima jawaban AI dinilai 1–5 oleh dua peserta.
- [ ] `consultation_id` lima jawaban dicatat.
- [ ] SUS sepuluh butir diisi dan dihitung.
- [ ] Kutipan, waktu, dan error dicatat.
- [ ] Foto atau rekaman dengan izin.
- [ ] `UAT-REPORT.md` terisi dan ditautkan.

## 4. Butir 3 · Roadmap dan migrasi

- [x] `05_Opportunities/P15-Architecture-Roadmap.md` merge.
- [x] `05_Opportunities/P15-Data-Migration-Plan.md` merge.
- [ ] Roadmap menyebut MVP, fase 2, dan fase 3.
- [ ] Model biaya dan manfaat ditandai sebagai asumsi.
- [ ] Rencana migrasi memuat anonimisasi, validasi, backup, dan rollback.
- [ ] Contoh CSV anonim tersedia.
- [ ] Tidak ada klaim bahwa fase 2 atau migrasi sudah dijalankan.

## 5. Butir 4 · Restore

- [x] Restore ke database baru dijalankan 4 Desember 2026.
- [x] 23 tabel dibandingkan, 0 perbedaan.
- [x] `verify_p14.sql` lulus.
- [x] Durasi 29,5 detik, di bawah 15 menit.
- [x] Database drill dihapus.
- [x] Log mentah disimpan.

## 6. Butir 5 · Dry-run pitch 7 menit

- [ ] Deck maksimal 10 slide untuk P15/P16.
- [ ] Naskah 7 menit dengan pembagian waktu.
- [ ] Demonstrasi lima Must dari database nyata.
- [ ] Hasil UAT dan SUS ditampilkan dengan angka asli.
- [ ] Roadmap dan biaya/manfaat ditampilkan.
- [ ] Latihan waktu diukur.
- [ ] Umpan balik dosen dan peer review dicatat.
- [ ] Tidak memakai klaim atau testimoni tanpa bukti.

## 7. Butir 6 · Peer review berantai

- [ ] Formulir peer review dicetak.
- [ ] Setiap kelompok menerima 1 kekuatan, 1 risiko, 1 masukan.
- [ ] Formulir diserahkan ke CEO kelompok yang direview.
- [ ] Masukan dimasukkan ke daftar tindak lanjut.
- [ ] Tindak lanjut dicek sebelum P16.

## 8. Feature freeze

Feature freeze dilakukan di akhir sesi P15. Setelah itu:

- Tidak ada fitur baru.
- Hanya bugfix dan persiapan demo.
- Setiap perubahan tetap lewat branch dan PR.
- Tag v1.0 dibuat setelah temuan Gate 3 diperbaiki dan disetujui.

## 9. Yang tidak boleh diklaim

- Jangan mengklaim Gate 3 lulus sebelum dry-run dan peer review benar-benar terjadi.
- Jangan mengisi hasil UAT atau SUS sebelum sesi.
- Jangan menyebut backup terjadwal aktif sebelum run pertama berhasil.
- Jangan menyebut fase 2 atau fase 3 sudah dibangun.
- Jangan menyebut dosen sudah bisa mengakses sebelum URL dan akun demo diuji.

## 10. Ringkasan status (snapshot historis 4 Des 2026)

| Butir | Status |
|---|---|
| MVP feature-complete dan deploy | Lulus deploy dan smoke test lima Must |
| UAT dan SUS | Belum |
| Roadmap dan migrasi | Lulus |
| Restore | Lulus |
| Dry-run pitch | Belum |
| Peer review | Belum |
| Feature freeze | Belum |
