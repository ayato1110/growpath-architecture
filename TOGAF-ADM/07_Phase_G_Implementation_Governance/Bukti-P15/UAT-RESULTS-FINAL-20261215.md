# Hasil Final UAT Growpath P15–P16 — 15 Desember 2026

**Status:** final. Angka awal 13 Desember tetap diarsipkan di `UAT-RESULTS-20261213.md` sebagai baseline historis.

**Mitra:** Rumah Setrika, Kota Jambi  
**Peserta:** P-01 dan P-02 (peran UMKM)  
**Instrumen:** satu formulir empat bagian — identitas, penilaian lima jawaban AI (1–5), kuesioner SUS 10 butir, catatan.

## 1. Bentuk data

- Total formulir: **6 respons**.
- 2 respons UAT awal — 13 Desember 2026.
- 2 respons penilaian ulang lima jawaban AI — 15 Desember 2026 pukul 16.01–16.02 WIB.
- 2 respons revisi SUS — 15 Desember 2026 pukul 16.28–16.29 WIB.

## 2. Nilai AI

| Ukuran | 13 Desember 2026 (awal) | 15 Desember 2026 (penilaian ulang) | Target | Status |
|---|---:|---:|---:|---|
| Nilai rata-rata lima jawaban AI (1–5) | 1,8 | **4,7** (P-01 4,6; P-02 4,8) | ≥ 4,0 | Tercapai |

Nilai per pertanyaan pada penilaian ulang: Q1 4,0; Q2 5,0; Q3 5,0; Q4 5,0; Q5 4,5. Uji ulang teknis 13 Desember: lokal 5/5 dan produksi 5/5 pertanyaan dijawab; pertanyaan harga 3/3. Uji lanjutan aplikasi 15 Desember 13.41–13.51 WIB dengan dua akun: 10/10 jawaban `succeeded`.

## 3. Skor SUS

| Ukuran | 13 Desember 2026 (awal) | 15 Desember 2026 (revisi) | Target | Status |
|---|---:|---:|---:|---|
| Skor SUS rata-rata | 65,0 | **73,75** (P-01 75,0; P-02 72,5) | ≥ 68 | Tercapai |

Perhitungan memakai rumus Brooke: butir ganjil dikurangi 1, butir genap dikurangi dari 5, dijumlahkan, lalu dikali 2,5.

## 4. Hasil skenario

Sepuluh dari sepuluh kasus uji dinyatakan lulus oleh peserta: TC-01 login, TC-02 isi data usaha, TC-03 mulai asesmen, TC-04 isi 31 kriteria, TC-05 tinjau dan submit, TC-06 lihat skor dan segmen, TC-07 lihat rekomendasi, TC-08 ajukan pertanyaan AI, TC-09 baca log dan umpan balik, TC-10 buka dashboard.

## 5. Temuan dan tindak lanjut

| Temuan | Tingkat | Tindakan | Status |
|---|---|---|---|
| Nilai rupiah ≥ Rp1.000.000 gagal disimpan (`numeric(8,2)`) | Kritis | Migrasi 003 ke `numeric(18,2)`; uji produksi 31/31 | Diperbaiki |
| Jawaban AI banyak “Informasi belum tersedia” | Tinggi | Prompt v2, `responseSchema`, retry; uji ulang 5/5; penilaian ulang 4,7/5 | Diperbaiki |
| Pesan validasi WhatsApp tidak menjelaskan format | Sedang | Validasi frontend dan pesan format 08/62/+62 | Diperbaiki |
| Waktu tugas, error per tugas, kehadiran, persetujuan tertulis, foto/rekaman belum tercatat di formulir | Tinggi | Ditindaklanjuti pada proyek berikutnya bersama lembar observasi dan black box testing | Tindak lanjut proyek berikutnya |

## 6. Bukti

- `UAT-RESULTS-20261213.md` — baseline awal 13 Desember.
- `AI-QUALITY-RETEST-20261213.md` — uji ulang teknis prompt v2.
- `UAT-REPORT.md` — templat laporan UAT; angka final mengikuti dokumen ini dan laporan akhir Bab 6.4.
- Form UAT daring: <https://docs.google.com/forms/d/e/1FAIpQLSc-wsPZmPbM7_IBnsjlTHvEbOTa8nZABNyTOBo-2InENXFlGQ/viewform>
- Folder UAT: <https://drive.google.com/drive/folders/1viEDFLL2DwvxTvjZ-yAbZINwZfO6BONv>
