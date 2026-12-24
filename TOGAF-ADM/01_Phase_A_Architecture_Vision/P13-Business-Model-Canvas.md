# BUSINESS MODEL CANVAS GROWPATH

**Deliverable:** PR14-02
**Pemilik:** Ripa Bagaskara
**Disusun oleh:** Tim Growpath P13, 22 November 2026
**Status:** v2.1 final P16, 19 Desember 2026. Canvas tetap; model ekonomi dan pembelaan diperdalam di `P15-Business-Model.md`.

## Canvas

![Business Model Canvas Growpath](diagrams/P13-Business-Model-Canvas.png)

Sumber editable: `diagrams/P13-Business-Model-Canvas.drawio`.

## 0. Ringkasan v2

- **Pembayar:** institusi pembina (dinas, inkubator, koperasi sekunder, CSR, kampus). **Pengguna:** pendamping dan UMKM. UMKM tidak membayar layanan inti.
- **Yang dijual:** lisensi program tahunan, implementasi, dan laporan dampak. Bukan iklan, bukan penjualan data, bukan skor berbayar.
- **Paket usulan:** 50 UMKM Rp45 juta/tahun (Rp900 ribu/UMKM); 200 UMKM Rp140 juta/tahun (Rp700 ribu/UMKM). Harga belum divalidasi.
- **Titik impas langsung:** sekitar Rp496 ribu/UMKM/tahun pada skala 50 UMKM. Margin kontribusi 41–52% sebelum biaya tim inti.
- **Pembeda:** katalog 31 kriteria yang berversi, skor deterministik, data benchmark, dan jejak audit — bukan model AI.
- **Status bukti final:** UAT 6 respons; nilai AI 4,7/5 dan SUS 73,75 (target terlampaui); 10/10 kasus dinyatakan lulus peserta. Harga dan margin tetap asumsi yang diuji pada pilot institusi.

Rincian unit economics, go-to-market, moat, risiko, dan kriteria berhenti ada di `P15-Business-Model.md`.

## 1. Ringkasan model

Growpath memakai model B2G. Institusi pembina membayar lisensi atau paket program, UMKM memakai layanan inti gratis, dan layanan premium serta mentor masuk fase 2. Pendapatan berasal dari lisensi institusi dan paket program.

## 2. Sembilan blok

### 2.1 Customer segments

| Segmen | Keterangan | Prioritas |
|---|---|---|
| Institusi pembina UMKM | Kementerian, dinas koperasi dan UKM, inkubator, koperasi sekunder, program CSR | Utama |
| Pendamping lapangan | Fasilitator yang mendampingi banyak UMKM | Pengguna, bukan pembayar |
| UMKM | Pemilik usaha yang butuh panduan | Pengguna utama, layanan inti gratis |
| Institusi pendidikan dan asosiasi | Kampus, politeknik, asosiasi UMKM | Sekunder |

### 2.2 Value propositions

Untuk institusi:

- Profiling dan skor yang konsisten, bisa dibandingkan antar UMKM.
- Bukti progres dan laporan dampak, bukan narasi tanpa data.
- Kapasitas pendamping bertambah tanpa menambah jumlah orang secara linear.

Untuk UMKM:

- Tahu posisi usaha dan satu langkah berikutnya.
- Konsultasi yang tercatat dan bisa dibaca ulang.
- Bahasa yang tenang, tidak menghakimi, dan tidak menuntut istilah akuntansi.

### 2.3 Channels

- Penjualan langsung ke institusi melalui proposal dan demo.
- Program bersama institusi pembina.
- Situs produk dan materi pitch.
- Pendamping sebagai pengguna harian yang memperkenalkan ke UMKM.

### 2.4 Customer relationships

- Kontrak lisensi tahunan dengan institusi.
- Onboarding dan pelatihan pendamping.
- Dukungan teknis melalui email pada MVP.
- Laporan berkala untuk institusi.

### 2.5 Revenue streams

| Sumber | Model |
|---|---|
| Lisensi institusi | Per tenant per tahun, jumlah UMKM tercakup |
| Paket program | Per program pembinaan dengan jumlah UMKM tertentu |
| Premium UMKM | Fitur lanjutan, fase 2 |
| Mentor | Bagi hasil sesi, fase 2 |
| Layanan pendampingan data | Implementasi dan pelatihan |

Harga per kontrak institusi. Rentang usulan: Rp45 juta/tahun untuk 50 UMKM, Rp140 juta/tahun untuk 200 UMKM. Angka ini belum diuji dan bukan janji harga.

### 2.6 Key resources

- Framework 31 kriteria dan aturan skor.
- Katalog kriteria dan versi konfigurasi.
- Kekayaan pengetahuan legal dan pembinaan yang terkurasi.
- Platform web dan basis data.
- Tim kecil yang menguasai bisnis, data, aplikasi, dan AI.
- Relasi dengan institusi pembina.

### 2.7 Key activities

- Menjaga kualitas katalog kriteria dan aturan skor.
- Mengkurasi dokumen rujukan dan memverifikasi sumber.
- Mengembangkan dan mengoperasikan platform.
- Melatih pendamping dan institusi.
- Mengukur hasil dan menyusun laporan dampak.
- Menjaga keamanan dan privasi data UMKM.

### 2.8 Key partnerships

| Mitra | Peran |
|---|---|
| Institusi pembina | Pengguna dan pembayar |
| Penyedia cloud dan AI | Infrastruktur dan model |
| Kurator konten legal | Menjaga akurasi rujukan |
| Pendamping lapangan | Pengguna dan umpan balik |
| UMKM | Pengguna utama dan mitra umpan balik |
| Kampus | Riset dan masukan |

### 2.9 Cost structure

| Komponen | Sifat | Catatan |
|---|---|---|
| Infrastruktur aplikasi dan basis data | Bulanan, sebagian variabel | Rincian di `hosting-options.md` |
| Panggilan model AI | Variabel per konsultasi | Rincian di `hosting-options.md` |
| Observability dan domain | Bulanan kecil | Komponen biaya |
| Kurasi konten dan aturan kriteria | Waktu orang | Komponen biaya |
| Dukungan dan pelatihan | Waktu orang | Komponen biaya |
| Pengembangan produk | Waktu tim | Komponen biaya |
| Biaya orang dan akuisisi | Waktu orang | Komponen biaya |

## 3. Hubungan dengan arsitektur

| Blok BMC | Artefak arsitektur terkait |
|---|---|
| Value proposition | `vision-v1.md`, `use-cases.md` |
| Customer segments | `vision-v1.md` bagian pemangku kepentingan |
| Channels | `../../01_Business/README.md`, peta aplikasi |
| Revenue streams | `hosting-options.md` untuk sisi biaya |
| Key resources | `erd-3nf.md`, katalog 31 kriteria |
| Key activities | `bpmn-target.md` |
| Cost structure | `hosting-options.md`, `nfr.md` |

## 4. Bukti, asumsi, dan batas klaim

| Butir | Status final P16 (19 Desember 2026) | Bukti |
|---|---|---|
| Mitra UAT | Satu, Rumah Setrika | `07_Evidence/P14-01/` |
| UAT | 6 respons (2 awal, 2 penilaian ulang AI, 2 revisi SUS); 10/10 kasus dinyatakan lulus peserta | `07_Evidence/P15/UAT-RESULTS-FINAL-20261215.md` |
| SUS | 73,75 (target 68); awal 65,0 | Form UAT |
| Nilai AI | 4,7/5 (target 4,0); awal 1,8/5; uji ulang teknis 5/5 menjawab | `07_Evidence/P15/UAT-RESULTS-FINAL-20261215.md` |
| Kesiapan bayar institusi | Belum diuji | Belum ada LOI/kontrak |
| Biaya infrastruktur | Dihitung dari harga daftar | `04_Technology/P15-TCO.md` |
| Margin | Estimasi, bukan laba | `P15-Business-Model.md` §6 |

## 5. Rujukan

- `P15-Business-Model.md` — model ekonomi, go-to-market, moat, risiko, kriteria berhenti.
- `../04_Technology/P15-TCO.md` — biaya infrastruktur.
- `../05_Opportunities/P15-Architecture-Roadmap.md` — roadmap MVP, fase 2, fase 3.
- `../00_Vision/P13-Vision-v1.0.md` — visi, KPI, asumsi.
