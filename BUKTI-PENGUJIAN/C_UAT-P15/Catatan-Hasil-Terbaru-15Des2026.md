# Catatan Hasil Terbaru UAT — 15 Desember 2026

**Sumber olahan:** `LAPORAN/LaporanAkhir_R001_Growpath.pdf` Bab 6.4 (Tabel 6.2–6.5).  
**Bukan file mentah formulir:** Google Form tetap jadi sumber mentah; file ini ringkasan untuk cepat menjawab dosen. File mentah awal 13 Des ada di `UAT-RESULTS-20261213.md`.

## 1. Bentuk data

Formulir UAT berisi **6 respons**:
- 2 respons awal — 13 Desember 2026;
- 2 penilaian ulang lima jawaban AI — 15 Desember 2026 pukul 16.01–16.02 WIB;
- 2 revisi SUS — 15 Desember 2026 pukul 16.28–16.29 WIB.

Peserta: P-01 dan P-02, keduanya memilih peran UMKM, mitra Rumah Setrika.

## 2. Nilai lima jawaban AI

### Awal 13 Des 2026 — rata-rata 1,8/5
| Peserta | Rata-rata |
|---|---:|
| P-01 | 1,6 |
| P-02 | 2,0 |

### Penilaian ulang 15 Des 2026 — rata-rata 4,7/5
| Pertanyaan | P-01 | P-02 | Rata-rata |
|---|---:|---:|---:|
| 1. Kenaikan penjualan di marketplace | 4 | 4 | 4,0 |
| 2. Kemasan untuk pengiriman jauh | 5 | 5 | 5,0 |
| 3. Harga jual untuk pelanggan sekitar | 5 | 5 | 5,0 |
| 4. Membuat pelanggan membeli lagi | 5 | 5 | 5,0 |
| 5. Promosi lokal dengan anggaran kecil | 4 | 5 | 4,5 |
| **Rata-rata peserta** | **4,6** | **4,8** | **4,7** |

Target ≥ 4,0 tercapai. Catatan peserta: Q2–Q4 relevan; Q1 masih saran umum marketplace; P-01 menilai Q5 kurang relevan untuk jasa setrika; fitur terasa lebih konsisten setelah perbaikan AI.

## 3. SUS

### Awal 13 Des 2026 — rata-rata 65,0
| Peserta | Skor |
|---|---:|
| P-01 | 67,5 |
| P-02 | 62,5 |

### Revisi 15 Des 2026 — rata-rata 73,75
| Butir SUS | P-01 | P-02 |
|---|---:|---:|
| 1. Ingin sering memakai | 4 | 3 |
| 2. Terlalu rumit | 2 | 2 |
| 3. Mudah digunakan | 4 | 5 |
| 4. Perlu bantuan teknis | 2 | 2 |
| 5. Fitur berjalan baik | 4 | 4 |
| 6. Terlalu banyak ketidakkonsistenan | 2 | 3 |
| 7. Cepat dipelajari orang lain | 4 | 4 |
| 8. Sangat canggung | 2 | 2 |
| 9. Percaya diri memakai | 4 | 4 |
| 10. Perlu belajar banyak sebelum memakai | 2 | 2 |
| **Skor SUS** | **75,0** | **72,5** |

Target ≥ 68 tercapai. Rumus Brooke: butir ganjil dikurangi 1, butir genap dikurangi dari 5, jumlah dikali 2,5.

## 4. Skenario uji

10 dari 10 kasus uji dinyatakan lulus oleh peserta:
TC-01 login, TC-02 isi data usaha, TC-03 mulai asesmen, TC-04 isi 31 kriteria, TC-05 tinjau & submit, TC-06 lihat skor & segmen, TC-07 lihat rekomendasi, TC-08 ajukan pertanyaan AI (nilai awal 1,8 → membaik 4,7), TC-09 baca log & umpan balik, TC-10 buka dashboard.

**Batas:** laporan tidak menghitung task success rate formal karena formulir tidak mencatat waktu per tugas, jumlah error per tugas, daftar hadir, persetujuan tertulis, atau foto/rekaman.

## 5. Uji lanjutan aplikasi 15 Des 2026

- Pukul 13.41–13.51 WIB dengan dua akun: **10 dari 10 jawaban succeeded**, tanpa "Informasi belum tersedia".
- Sebelumnya, uji ulang teknis 13 Des: lokal 5/5, produksi 5/5, pertanyaan harga 3/3, waktu sekitar 7 detik per jawaban.

## 6. Temuan dan status

| Temuan | Tingkat | Tindakan | Status |
|---|---|---|---|
| Nilai rupiah ≥ Rp1.000.000 gagal disimpan (`numeric(8,2)`) | Kritis | Migrasi 003 ke `numeric(18,2)`; uji produksi 31/31 | Diperbaiki |
| Pesan validasi WhatsApp tidak menjelaskan format | Sedang | Validasi frontend + pesan format 08/62/+62 | Diperbaiki |
| Jawaban AI banyak "Informasi belum tersedia" | Tinggi | Prompt v2, `responseSchema`, retry; 5/5; penilaian ulang 4,7/5 | Diperbaiki; terukur membaik |
| Waktu tugas, error, kehadiran, persetujuan tidak tercatat | Tinggi | Lengkapi lembar observasi dan penilaian ulang | Belum |

**Kesimpulan:** target AI (≥4,0) dan SUS (≥68) tercapai pada penilaian ulang 15 Des 2026. Gate 3 dan feature freeze dinyatakan selesai setelah presentasi akhir direview dosen pengampu (17 Desember 2026); tag v1.0 tidak dibuat di repo ini. Bukti observasi formal yang tidak tercatat tetap menjadi batas bukti, sehingga task success rate formal tidak diklaim.
