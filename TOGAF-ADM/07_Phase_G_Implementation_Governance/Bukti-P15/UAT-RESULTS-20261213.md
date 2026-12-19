# Hasil Formulir UAT · 13 Desember 2026

> **Arsip historis (status per tanggal dokumen).** Hasil UAT final: 6 respons, nilai AI 4,7/5, SUS 73,75, dan 10/10 kasus dinyatakan lulus peserta. Gate 3 dan feature freeze dinyatakan selesai setelah presentasi akhir direview dosen pengampu (17 Desember 2026). Status final: [UAT-RESULTS-FINAL-20261215.md](UAT-RESULTS-FINAL-20261215.md) dan [FINAL-STATUS-20261219.md](../../08_Phase_H_Architecture_Change_Management/FINAL-STATUS-20261219.md).


**Sumber:** Google Form `Kuesioner UAT Growpath P15`  
**Jumlah respons:** 2  
**Peserta:** P-01 dan P-02, keduanya memilih peran `UMKM`  
**Mitra:** Rumah Setrika  
**Status:** formulir terisi. Ini belum menjadi laporan UAT lengkap karena waktu tugas, jumlah error, daftar hadir, persetujuan, dan bukti foto/rekaman tidak tercatat di formulir.

## 1. Penilaian lima jawaban AI

Skala 1–5. Nilai per peserta:

| Pertanyaan | P-01 | P-02 | Rata-rata |
|---|---:|---:|---:|
| 1. Kenaikan penjualan di marketplace | 1 | 2 | 1,5 |
| 2. Kemasan untuk pengiriman jauh | 1 | 1 | 1,0 |
| 3. Harga jual untuk pelanggan sekitar | 1 | 2 | 1,5 |
| 4. Membuat pelanggan membeli lagi | 2 | 3 | 2,5 |
| 5. Promosi lokal dengan anggaran kecil | 3 | 2 | 2,5 |
| **Rata-rata peserta** | **1,6** | **2,0** | **1,8** |

Target di UAT-PLAN adalah rata-rata **≥ 4,0**. Hasil aktual **1,8**, jauh di bawah target.

## 2. Skor SUS

| Peserta | Skor SUS |
|---|---:|
| P-01 | 67,5 |
| P-02 | 62,5 |
| **Rata-rata** | **65,0** |
| Median | 65,0 |

Target di UAT-PLAN adalah **≥ 68**. Hasil aktual **65,0**, di bawah target.

Rincian P-01: 3, 2, 4, 2, 3, 3, 4, 2, 4, 2.  
Rincian P-02: 3, 2, 4, 2, 3, 3, 3, 2, 3, 2.

## 3. Temuan dari catatan peserta

### Kritis: nilai rupiah besar gagal disimpan

Kedua peserta melaporkan isian omzet, aset, atau laba **Rp1.000.000 atau lebih** memunculkan pesan `Gagal menyimpan` (kesalahan internal). Peserta harus memakai nilai kecil agar bisa lanjut.

Penyebab: kolom `assessment_answer.numeric_value` hanya `numeric(8,2)`, sehingga nilai Rp1.000.000 melewati batas. Perbaikan sudah dibuat di PR #100: migrasi `003_p15_numeric_value.sql` memperlebar menjadi `numeric(18,2)`, model dan `001_init.sql` diperbarui, dan uji produksi dengan Rp1.000.000 berhasil submit 31/31. Migrasi sudah diterapkan ke staging.

### Tinggi: kualitas jawaban AI rendah

- P-01: 4 dari 5 pertanyaan dijawab `Informasi belum tersedia`; hanya pertanyaan promosi lokal yang relevan.
- P-02: 2 dari 5 jawaban `belum tersedia`; 3 jawaban lain hanya mengarahkan ke prioritas asesmen, belum menjawab pertanyaan.

Ini konsisten dengan rata-rata nilai AI 1,8. Sudah diperbaiki pada 13 Desember 2026: prompt `growpath-consult-v2` memberi saran umum berlabel saat dokumen rujukan kosong, dan keluaran dipaksa JSON valid. Uji ulang teknis lokal dan produksi: 5 dari 5 pertanyaan dijawab. Bukti: `AI-QUALITY-RETEST-20261213.md`. Nilai peserta belum diukur ulang; template chat ada di `UAT-RERATE-CHAT-TEMPLATE.md`.

### Sedang: pesan validasi WhatsApp tidak menjelaskan format

Pesan hanya `Data permintaan tidak valid`, tidak memberi contoh format. Perbaikan frontend sudah dibuat di PR #100: pesan sekarang menjelaskan awalan 08/62/+62 dan jumlah angka.

## 4. Tugas yang dilaporkan berhasil

Catatan peserta menyebut data usaha, asesmen 31 kriteria, hasil, rencana aksi, log, dan validasi berhasil. Namun formulir tidak mencatat waktu per tugas, jumlah error, atau status lulus/gagal per tugas. Karena itu:

- Jangan mengklaim task success rate tertentu.
- Jangan mengklaim waktu tugas.
- Jangan mengklaim UAT lulus penuh.

## 5. Dampak ke Gate 3

| Butir | Status |
|---|---|
| Form UAT terisi | Ya, 2 respons |
| Laporan UAT lengkap | Belum: waktu, observasi, persetujuan, bukti belum lengkap |
| SUS ≥ 68 | Tidak, 65,0 |
| Nilai AI ≥ 4,0 | Tidak, 1,8 |
| Bug kritis rupiah | Diperbaiki dan diuji |
| Validasi WhatsApp | Diperbaiki |
| Kualitas AI | Diperbaiki, belum dinilai ulang | Prompt v2: 5/5 pertanyaan dijawab; lihat `AI-QUALITY-RETEST-20261213.md` |

**Kesimpulan:** UAT formulir sudah berjalan, tetapi Gate 3 belum bisa diklaim lulus. Perbaiki kualitas AI dan lakukan validasi ulang minimal untuk lima jawaban AI. SUS perlu diukur ulang setelah perbaikan bila memungkinkan.

## 6. Tindak lanjut

1. Perbaiki kualitas jawaban AI: konteks, sumber pengetahuan, atau prompt. Jangan melemahkan guardrail.
2. Uji ulang lima pertanyaan AI dengan dua peserta yang sama atau proksi berlabel.
3. Kumpulkan waktu tugas, error, persetujuan, dan bukti untuk melengkapi laporan UAT.
4. Hitung ulang SUS setelah perbaikan bila peserta bersedia.
5. Perbarui laporan UAT dan Gate 3 dengan hasil asli.
