# P15 · Gap Analysis per Domain

> **Arsip historis (status per tanggal dokumen).** Hasil UAT final: 6 respons, nilai AI 4,7/5, SUS 73,75, dan 10/10 kasus dinyatakan lulus peserta. Gate 3 dan feature freeze dinyatakan selesai setelah presentasi akhir direview dosen pengampu (17 Desember 2026). Status final: [UAT-RESULTS-FINAL-20261215.md](UAT-RESULTS-FINAL-20261215.md) dan [FINAL-STATUS-20261219.md](../../08_Phase_H_Architecture_Change_Management/FINAL-STATUS-20261219.md).


**Tanggal:** 27 November 2026  
**Posisi:** akhir P14, sebelum PR15 dan P15  
**Sumber acuan:** Vision v1.0, PRD, TRD, ERD 3NF, OpenAPI, ADR-001, dan hasil P14.

> Bagian 1 sampai 5 di bawah ditulis 27 November 2026, saat itu staging belum hidup dan konsultasi AI belum dibangun. Selisihnya dicatat di bagian **Status akhir 1 Desember 2026** di bawah, supaya dokumen ini tidak dibaca sebagai kondisi terkini.

## Status akhir 1 Desember 2026

| Target | Kondisi 27 November 2026 | Kondisi 1 Desember 2026 | Sisa gap |
|---|---|---|---|
| Staging | Belum ada | Frontend `growpath-staging.vercel.app`, backend `growpath-api.vercel.app`, Supabase Seoul | Shareable link Hobby perlu diaktifkan ulang setelah redeploy |
| Must 2 konsultasi AI | Belum | Dibangun: Gemini 3.5 Flash-Lite sebagai penyedia tunggal; DeepSeek tidak dipakai | Uji kualitas jawaban dan kuota saat pemakaian nyata |
| Must 4 log jawaban | Belum | Dibangun: log tersimpan dan halaman log tersedia | Filter tanggal dan aspek belum ada |
| Dokumentasi route | Belum | `08_Source/docs/routes.md` memuat route profil, asesmen, skor, roadmap, milestone, dan konsultasi | Perbarui bila endpoint berubah |
| Transaksi proses kritis | Submit asesmen satu transaksi | Sama, satu `session.commit()` di akhir, ditambah 3 tes batas transaksi | Tidak ada; tes ada di `08_Source/backend/tests/test_assessment_transaction.py` |
| Dashboard Must 5 | Belum | Belum | Belum dibangun; dijadwalkan P15 |
| Cakupan kriteria | 12 dari 31 | 12 dari 31 | 19 kriteria belum dinilai |
| UAT dan SUS | Jadwal ada, belum dijalankan | Berkas siap: `UAT-PLAN.md`, `SUS-KUESIONER.md`, `UAT-FORMS.md` | UAT 5 Desember 2026 belum dijalankan |
| Test case P14 | 15 kasus ditulis, belum dijalankan | Dijalankan 27 November 2026 (13 lulus), lalu 1 Desember 2026 menutup TC-03 dan TC-07 dengan akun uji kedua | Tidak ada. Total 14 lulus, 1 lulus sebagian (TC-13: satu ambang segmen) |
| Observability | Sentry belum | Sentry belum | Ditunda ke P16 |
| Kode di `dev` | P13 | Kode P14 dan PR15 masih di branch `staging` dan `polish/ui-code` | Lima PR P14 lalu lima PR PR15 belum merge |

Yang **belum** boleh diklaim selesai: UAT, SUS, Gate 2, dan dashboard Must 5.

## Update 5 Desember 2026

Bagian ini menggantikan status yang lebih lama. Tabel 27 November dan 1 Desember tetap disimpan sebagai arsip. Status di bawah diperiksa setelah PR #62–#69 merge.

| Target | Kondisi 4 Desember 2026 | Sisa gap |
|---|---|---|
| 31 kriteria | PR #62 merged dan ter-deploy. Backend memilih semua dimensi scored, frontend memakai lima aspek, rekomendasi mencakup 31 kode | Tidak ada; verifikasi produksi 31 kriteria lulus |
| Dashboard Must 5 | Beranda punya langkah berikutnya, skor, segmen, lima dimensi, aktivitas terakhir, dan tautan. Skor tetap tampil saat ada draf baru | Tidak ada; verifikasi produksi lulus |
| UAT dan SUS | Rencana dan formulir diperbarui untuk lima Must, 31 kriteria, dan lima jawaban AI. UAT digeser ke 6–7 Desember 2026 | Tanggal final, pengingat, dan pelaksanaan belum ada |
| Akun UAT | `umkm` dan `umkm2` berhasil login di produksi dan punya profil terpisah | Tidak ada untuk login; data UAT peserta belum diisi |
| Restore | Drill database baru lulus 4 Desember: 23 tabel, 0 perbedaan, 29,5 detik | Tidak ada; backup terjadwal belum aktif |
| Backup terjadwal | Workflow GitHub Actions ada | Secret `DATABASE_URL` belum diisi; run pertama belum ada |
| Roadmap dan migrasi | PR #66 merged: roadmap MVP/fase 2/fase 3 dan rencana migrasi | Model biaya/manfaat masih asumsi; impor belum dijalankan |
| Kontrak API | OpenAPI 15 path, runtime 14 path | `/me/dashboard` belum diimplementasikan atau dikoreksi |
| Gate 2/CR | Belum ada bukti CR Kartu Kejutan | Jangan diklaim selesai tanpa bukti |

Urutan kerja PR15 di bagian bawah dokumen ini adalah arsip 27 November. Urutan yang berlaku ada di `README.md` dan `UAT-PLAN.md` versi 5 Desember.

## Ringkasan

P14 menyelesaikan dua dari lima Must: **data usaha** dan **rekomendasi**. Skor deterministik, segmen, dan tiga langkah prioritas sudah berjalan di Supabase. Gap terbesar ada di tiga Must yang belum dibangun, staging yang belum deploy, dan bukti UAT yang belum dijalankan.

## 1. Business architecture

| Target | Kondisi 27 November 2026 | Gap | Aksi | Pemilik |
|---|---|---|---|---|
| Lima Must berjalan | Dua Must berjalan: data usaha, rekomendasi | Konsultasi AI, log jawaban, dashboard | Bangun Must 2, 4, 5 sebelum P15 | Bagas, Ripa |
| Tiga KPI Vision terukur | Belum ada pengukuran | Baseline KPI belum diambil | Ukur saat UAT: penyelesaian asesmen, waktu, pemahaman langkah | Ripa |
| Model B2G jelas | BMC ada, harga belum ditetapkan | Harga dan paket masih asumsi | Finalkan di P15/P16 | Ripa |
| Mitra UAT terkonfirmasi | Rumah Setrika, 5 Desember 2026, 10.00 WIB | Pengingat H-1 dan daftar hadir | Kirim pengingat, siapkan berkas UAT | Ripa |
| Change Request dari Kartu Kejutan | Belum ada | CR baru muncul di kelas | Catat dan analisis saat kelas | Ripa |

## 2. Data architecture

| Target | Kondisi | Gap | Aksi | Pemilik |
|---|---|---|---|---|
| 23 entitas, 31 kriteria, 4 segmen | Terpasang di Supabase, terverifikasi | Tidak ada | Jaga migrasi | Wisnu |
| PK, FK, unique, check, index | 126 PK, 68 FK, 73 unique, 97 check, 56 index | Tidak ada | Lampirkan bukti | Wisnu |
| View laporan | `v_assessment_report` aktif | Belum dipakai di UI | Pakai untuk dashboard P15 | Wisnu |
| Backup dan restore terbukti | Skrip backup/restore logis diuji, 0 selisih | Restore penuh cluster belum | Skrip tersedia; jadwalkan backup sebelum UAT | Wisnu |
| Transaksi proses kritis | Submit asesmen sudah satu transaksi | Perlu uji kegagalan di tengah | Tambah tes rollback | Bagas |
| Pemisahan data uji dan produksi | Seed P13 dan data uji ada di database staging | Belum ada kebijakan retensi | Bersihkan data uji sebelum demo, catat asal data | Wisnu |
| RLS | Aktif di DDL, backend memakai role owner | RLS belum diuji dari role terbatas | Uji role aplikasi terbatas di P15 | Wisnu, Haikal |

## 3. Application architecture

| Target | Kondisi | Gap | Aksi | Pemilik |
|---|---|---|---|---|
| Kontrak 15 endpoint | 11 endpoint aktif; OpenAPI sudah diselaraskan | Endpoint konsultasi, log, dashboard belum | Tambah endpoint Must 2, 4, 5 | Bagas |
| Must 1 data usaha | Selesai, tervalidasi | Tidak ada | Jaga tes | Bagas |
| Must 3 rekomendasi | Selesai, deterministik | Baru 12 dari 31 kriteria | Lengkapi 31 kriteria | Bagas, Farras |
| Must 2 konsultasi AI | Belum | Butuh DeepSeek, guardrail, kuota, penafian | Bangun `services/ai.py` dan endpoint | Ripa, Bagas |
| Must 4 log jawaban | Belum | Butuh `Consultation`, `AIAnswerLog`, halaman log | Bangun setelah Must 2 | Bagas |
| Must 5 dashboard | Belum | Butuh ringkasan skor, progres, langkah berikutnya | Bangun P15 | Farras |
| Validasi dan error state | Ada di profil dan asesmen | Belum diuji untuk konsultasi | Tambah tes | Bagas |
| Dokumentasi route | OpenAPI dan README diperbarui | Belum ada daftar route per role | Tulis `docs/routes.md` | Bagas |

## 4. Technology architecture

| Target | Kondisi | Gap | Aksi | Pemilik |
|---|---|---|---|---|
| Staging Vercel + Render + Supabase | Supabase aktif; frontend dan backend baru lokal | Staging belum ada | Deploy Render dan Vercel | Haikal |
| ADR tech stack | Accepted 27 November 2026 | Tidak ada | Jaga keputusan | Ripa |
| Topologi dan deployment diagram | Dokumen staging ada; diagram P13 memakai label Singapura | Region database Seoul | Perbarui diagram atau beri catatan | Haikal |
| Keamanan staging | Checklist ada; CORS belum diisi untuk domain Vercel | Deploy belum | Isi env dan uji HTTPS | Haikal |
| Observability | Sentry belum dipasang | Belum ada error tracking | Pasang Sentry saat staging | Haikal |
| TCO 12 bulan | Ada | `04_Technology/P15-TCO.md` | Perbarui bila harga berubah | Haikal |
| Kinerja | Belum diukur | LCP, waktu submit, latensi DB belum ada | Ukur saat staging | Haikal |

## 5. People dan process

| Target | Kondisi | Gap | Aksi | Pemilik |
|---|---|---|---|---|
| Setiap anggota berkontribusi | Audit kontribusi lulus | PR P14 belum diunggah per role | Distribusikan paket role dan merge berurutan | Ripa |
| Review pull request | Aturan CODEOWNERS ada | PR P14 belum dibuat | Satu PR per role, review Ripa | Semua |
| UAT dan SUS | Jadwal ada, belum dijalankan | Skenario dan kuesioner belum ada | Pakai `UAT-PLAN.md` dan `SUS-KUESIONER.md` | Farras |
| Notulen dan bukti | Notulen P13 ada | Notulen P15 belum | Catat saat UAT | Haikal |

## Urutan kerja PR15

| Prioritas | Pekerjaan | Alasan |
|---:|---|---|
| P0 | Deploy staging Render + Vercel | Syarat Gate 2 dan P15 |
| P0 | Gap analysis ini disetujui tim | Acuan PR15 |
| P0 | Skenario UAT + SUS siap | UAT 5 Desember |
| P0 | Backup restore drill | Drill logical lulus; uji `pg_dump` menyusul |
| P1 | Must 2 dan 4: konsultasi AI + log | Dua Must tersisa |
| P1 | Transaksi submit asesmen | Mencegah data setengah jadi |
| P1 | TCO 12 bulan | Syarat PR15 |
| P2 | Dashboard Must 5 | P15 |
| P2 | Lengkapi 31 kriteria | P15 |
| P3 | Sentry, domain, polish | P16 |

## Yang tidak boleh dilakukan

- Menambah Must keenam.
- Memakai AI untuk menghitung skor.
- Mengklaim UAT atau SUS sebelum dijalankan.
- Menjalankan `001_init.sql` di database berisi data tanpa backup.
