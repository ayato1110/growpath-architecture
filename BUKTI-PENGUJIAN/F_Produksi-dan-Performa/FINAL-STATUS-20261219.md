# Status Final P16 Growpath — 19 Desember 2026

Dokumen ini menjadi acuan status final repositori. Snapshot P15/P16 yang lebih lama tetap disimpan sebagai arsip historis.

## Ringkasan status

| Aspek | Status final | Bukti |
|---|---|---|
| Lima Must | Selesai dan live di produksi | <https://growpath-staging.vercel.app>, <https://growpath-api.vercel.app> |
| Data dan asesmen | 31 kriteria, 5 dimensi scoring, 23 tabel, 38 FK, 271 kolom | `02_Data/diagrams/P16-ERD-Growpath.png` |
| Konsultasi AI dan log | Live; AI tidak menghitung skor | `08_Source/`, `07_Evidence/P15/AI-QUALITY-RETEST-20261213.md` |
| UAT | 6 respons; nilai AI 4,7/5; SUS 73,75; 10/10 kasus dinyatakan lulus peserta | `P15/UAT-RESULTS-FINAL-20261215.md` |
| Backup dan restore | Terbukti: 23 tabel, 0 selisih, 29,5 detik | `P15/RESTORE-DRILL.md` |
| Region deployment | `icn1` (Seoul) untuk backend dan frontend | `P16/REGION-FIX-20261215.md` |
| Gate 3 dan feature freeze | **Selesai** setelah presentasi akhir direview dosen pengampu (17 Desember 2026) | Laporan akhir P16; dokumen ini |
| Demo Day P16 | Terlaksana 17 Desember 2026; tiga umpan balik panel ditindaklanjuti | Laporan akhir Bab 8.2; `09_Pitch/` |
| Deck dan naskah P16 | Deck final 10 slide + naskah + panduan Q&A | `09_Pitch/` |
| Artefak per fase ADM | Tersedia | `TOGAF-ADM/README.md` |
| Bukti pengujian | Tersedia | `BUKTI-PENGUJIAN/README.md` |

## Umpan balik Demo Day dan tindak lanjut

1. UI/UX dapat ditingkatkan dan ditambahkan landing page → masuk rencana pengembangan berikutnya.
2. Model bisnis diperkuat → skenario biaya/pendapatan tiga program 50 UMKM, margin kontribusi, kebutuhan tim inti, validasi harga pada pilot.
3. Black box testing pada proyek berikutnya → dijadwalkan sebagai standar pengujian berikutnya.

## Artefak yang diperbarui/dibersihkan 19 Desember 2026

- ERD terbaru: `02_Data/diagrams/P16-ERD-Growpath.png` dan `.drawio` (menggantikan `erd-actual.png` yang dihapus).
- Deck dan naskah P16 ditambahkan di `09_Pitch/`; outline lama `P15-Dry-Run-Outline.md` dihapus.
- Status UAT final ditambahkan di `07_Evidence/P15/UAT-RESULTS-FINAL-20261215.md`; angka awal 13 Desember tetap diarsipkan.
- Dokumen rencana P15 yang sudah dilaksanakan diberi penanda **arsip historis**.

## Catatan

- Tag `v1.0` tidak dibuat di repositori ini.
- Video demo cadangan tidak diperlukan karena demo live terlaksana; laporan dan Deck final menjadi bukti presentasi.
- Laporan akhir berada di folder `LAPORAN/` workspace (`LaporanAkhir_R001_Growpath.pdf`), di luar repositori kode ini.
