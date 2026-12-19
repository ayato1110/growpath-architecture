# MODEL BISNIS GROWPATH · P15

**Deliverable:** pendalaman PR14-02 dan bahan Bab 2/8 laporan akhir
**Pemilik:** Ripa Bagaskara
**Disusun:** 13 Desember 2026 · **Diperbarui:** 19 Desember 2026
**Status:** final P16; model ekonomi diperkuat. Angka harga dan margin tetap skenario yang diuji pada pilot institusi.
**Rujukan:** `P13-Vision-v1.0.md`, `P13-Business-Model-Canvas.md`, `04_Technology/P15-TCO.md`, `05_Opportunities/P15-Architecture-Roadmap.md`.

## 1. Ringkasan eksekutif

Growpath bukan aplikasi konsumen yang menjual langganan ke UMKM satu per satu. Growpath adalah **infrastruktur profiling dan pendampingan** yang dijual ke institusi pembina UMKM: dinas koperasi/UKM, inkubator, koperasi sekunder, program CSR, dan kampus.

Institusi membayar lisensi program. UMKM memakai layanan inti tanpa biaya. Pendamping menjadi pengguna harian dan penjaga hubungan. Nilai yang dijual bukan "AI", melainkan **data kondisi UMKM yang bisa dibandingkan, langkah berikutnya yang konsisten, dan jejak progres yang bisa diaudit**.

Model ini bertahan bila tiga hal terbukti:

1. UMKM mau menyelesaikan asesmen 31 kriteria.
2. Pendamping menghemat waktu administrasi dan memakai rekomendasi Growpath.
3. Institusi bersedia membayar per program, bukan hanya meminta demo gratis.

Per 15 Desember 2026, validasi pengguna telah membaik: UAT final mencatat 6 respons, nilai AI 4,7/5 (target 4,0), SUS 73,75 (target 68), dan 10/10 kasus dinyatakan lulus peserta. Validasi willingness to pay dan harga tetap menjadi agenda pilot institusi; dokumen ini memisahkan fakta, asumsi, dan hal yang harus diuji.

## 2. Masalah yang layak dibayar

| Pihak | Masalah | Akibat yang terlihat |
|---|---|---|
| Institusi pembina | Data UMKM tersebar di formulir, spreadsheet, dan laporan naratif | Sulit membandingkan kondisi, memilih prioritas, dan membuktikan dampak program |
| Pendamping | Harus mengulang wawancara, rekap, dan follow-up manual untuk puluhan UMKM | Kapasitas habis untuk administrasi, bukan pendampingan |
| UMKM | Tidak tahu aspek mana yang harus dibenahi lebih dulu | Saran tidak konsisten dan mudah hilang |
| Pemberi dana/CSR | Butuh bukti penggunaan anggaran | Laporan disusun manual, definisi metrik berubah-ubah |

Growpath menjawab masalah ini dengan satu rantai yang tidak dimiliki spreadsheet:

```text
profil usaha → asesmen 31 kriteria → skor deterministik → segmen
→ rekomendasi berbasis aturan → konsultasi AI tercatat → progres
```

**Batas bukti:** problem statement berasal dari brief dosen, Progress 12, dan diskusi tim. Wawancara lapangan baru dilakukan dengan Rumah Setrika. Klaim "menghemat waktu pendamping" masih hipotesis yang harus diukur di pilot institusi.

## 3. Pelanggan, pengguna, dan pembayar

| Peran | Siapa | Yang dibeli atau dipakai | Prioritas |
|---|---|---|---|
| Pembayar | Dinas koperasi/UKM, inkubator, koperasi sekunder, program CSR, kampus | Lisensi program tahunan, implementasi, pelatihan | Utama |
| Champion | Kepala bidang pembinaan, manajer program, dosen pendamping | Bukti dampak dan laporan program | Utama |
| Pengguna harian | Pendamping lapangan/fasilitator | Alat asesmen, rekomendasi, follow-up | Utama |
| Pengguna akhir | Pemilik UMKM | Asesmen, hasil, rencana aksi, konsultasi | Wajib puas, bukan pembayar |
| Penjaga kualitas | Kurator kriteria dan dokumen rujukan | Menjaga validitas dan legalitas | Internal |

**Ideal customer profile (ICP) awal:** institusi dengan 50–500 UMKM binaan, punya pendamping tetap, anggaran pembinaan tahunan, dan kebutuhan laporan program. Institusi dengan satu UMKM atau tanpa pendamping bukan ICP.

**Yang tidak dilayani MVP:** UMKM yang ingin membeli sendiri, perusahaan yang ingin white-label, dan institusi yang meminta integrasi SSO penuh.

## 4. Value proposition yang bisa diukur

| Pihak | Janji | Metrik bukti | Status |
|---|---|---|---|
| Institusi | Profil UMKM yang bisa dibandingkan antar wilayah/waktu | Persentase UMKM dengan asesmen lengkap dan skor valid | Belum diukur |
| Institusi | Laporan program lebih cepat dan konsisten | Jam penyusunan laporan sebelum vs sesudah | Belum diukur |
| Pendamping | Waktu administrasi per UMKM turun | Menit per UMKM untuk asesmen dan rekap | Belum diukur |
| UMKM | Tahu satu langkah berikutnya | 4 dari 5 merasa langkah berikutnya jelas | Belum diukur |
| UMKM | Bisa bertanya dengan jawaban yang tercatat | Nilai kegunaan jawaban AI ≥4/5 | 1,8/5 awal → 4,7/5 penilaian ulang 15 Des 2026 |
| Semua | Hasil tidak berubah untuk input yang sama | Skor identik pada input identik | Terbukti deterministik di kode |

**Pembeda:** bukan model AI. Pembeda adalah kombinasi katalog 31 kriteria yang dipakai institusi, skor yang bisa direproduksi, rekomendasi berbasis aturan, dan log jawaban yang bisa diperiksa. AI hanya lapisan narasi.

## 5. Model pendapatan

### 5.1 Struktur

| Aliran | Dasar | Kapan ditagih | Catatan |
|---|---|---|---|
| Lisensi program | Jumlah UMKM tercakup per tahun | Tahunan, di muka | Pendapatan utama |
| Implementasi | Setup tenant, impor data, pelatihan pendamping | Sekali di awal | Menutup biaya onboarding |
| Paket laporan | Laporan dampak per periode | Tahunan atau per program | Nilai tambah untuk institusi |
| Pilot berbayar | 15–50 UMKM, 3–6 bulan | Di muka | Membuktikan nilai sebelum kontrak tahunan |
| Mentor dan billing | Fase 2 | Belum dibangun | Bukan bagian MVP |

**Tidak dijual:** iklan, penjualan data UMKM, skor berbayar, atau akses API terbuka tanpa kontrak.

### 5.2 Paket usulan

Angka adalah **usulan untuk diuji**, bukan harga final.

| Paket | Cakupan | Harga usulan | Harga per UMKM/tahun | Catatan |
|---|---|---:|---:|---|
| Pilot | 15 UMKM, 6 bulan | Rp15 juta | Rp1,0 juta (6 bulan) | Termasuk setup dan pelatihan |
| Program | 50 UMKM, 12 bulan | Rp45 juta | Rp900 ribu | Implementasi Rp7,5 juta di tahun pertama |
| Institusi | 200 UMKM, 12 bulan | Rp140 juta | Rp700 ribu | Implementasi Rp20 juta; SLA dan laporan |
| Laporan tambahan | Per periode | Rp5–10 juta | - | Jika diminta di luar paket |

Logika harga: biaya langsung per UMKM turun saat volume naik, tetapi biaya kurasi, dukungan, dan implementasi tetap. Harga per UMKM sengaja tidak dibuat sangat murah agar tidak memicu ekspektasi layanan gratis.

## 6. Unit economics

### 6.1 Asumsi

| Kode | Asumsi | Nilai | Status |
|---|---|---|---|
| A-01 | Kurs | Rp16.500/USD | Dipakai konsisten |
| A-02 | Infrastruktur 50 UMKM | Rp17,6 juta/tahun | Dari TCO Skenario B + kontingensi 20% |
| A-03 | Dukungan/kurasi 50 UMKM | 0,1 FTE = Rp7,2 juta/tahun | Asumsi; belum diukur |
| A-04 | Biaya implementasi 50 UMKM | Rp6 juta | 40 jam × Rp150 ribu |
| A-05 | Infrastruktur 200 UMKM | Rp39,6 juta/tahun | TCO Skenario C |
| A-06 | Dukungan/kurasi 200 UMKM | 0,3 FTE = Rp21,6 juta/tahun | Asumsi |
| A-07 | Biaya implementasi 200 UMKM | Rp15 juta | Asumsi |
| A-08 | Biaya tim inti | Tidak dimasukkan | Akademik; harus dimasukkan saat komersial |

### 6.2 Kontribusi per paket

| Paket | Pendapatan tahun 1 | Biaya langsung | Kontribusi | Margin kontribusi |
|---|---:|---:|---:|---:|
| Program 50 UMKM | Rp52,5 juta (lisensi + implementasi) | Rp30,8 juta (infra + support + implementasi) | Rp21,7 juta | 41% |
| Program 50 UMKM tahun 2 | Rp45,0 juta | Rp24,8 juta | Rp20,2 juta | 45% |
| Institusi 200 UMKM | Rp160,0 juta | Rp76,2 juta | Rp83,8 juta | 52% |

**Titik impas satu program 50 UMKM:** Rp24,8 juta / 50 = **Rp496 ribu per UMKM/tahun**. Harga Rp900 ribu memberi ruang 1,8× biaya langsung.

**Tiga program 50 UMKM:** pendapatan Rp135 juta; biaya langsung sekitar Rp38,2 juta (infra lebih tinggi + support 0,2 FTE); kontribusi sekitar Rp96,8 juta sebelum biaya tim inti.

### 6.3 Yang harus dibaca hati-hati

- Margin di atas **bukan laba**. Biaya tim inti, penjualan, hukum, pajak, dan perjalanan belum masuk.
- Jika biaya tim inti Rp15 juta/bulan (Rp180 juta/tahun), model baru menutup biaya tim pada sekitar 8–9 program 50 UMKM atau 3 program 200 UMKM. Angka ini menunjukkan bahwa model B2G harus mengejar beberapa institusi, bukan satu pilot.
- Harga per UMKM tidak boleh dibandingkan dengan harga aplikasi konsumen; yang dibeli institusi adalah program, laporan, dan pengurangan beban pendamping.

## 7. Go-to-market

### 7.1 Urutan

| Tahap | Sasaran | Bukti yang harus didapat | Ukuran keberhasilan |
|---|---|---|---|
| 0. Kasus mitra | Rumah Setrika | UAT, kutipan, waktu tugas, perbaikan produk | UAT lengkap dan SUS ≥68 |
| 1. Pilot institusi | Satu dinas/inkubator, 15–50 UMKM | Waktu pendamping turun, completion rate, willingness to pay | Pilot berbayar Rp15–25 juta |
| 2. Program tahunan | Tiga institusi, 150 UMKM | Kontrak tahunan, laporan dampak | 3 kontrak ≥Rp45 juta |
| 3. Skala | 5–10 institusi | Playbook onboarding, SLA, margin stabil | Kontribusi positif setelah biaya tim |

### 7.2 Kanal

- Penjualan langsung oleh founder ke kepala bidang dan manajer program.
- Pendamping sebagai champion internal; mereka merasakan manfaat harian.
- Kampus dan inkubator sebagai pintu masuk program pembinaan.
- CSR perusahaan sebagai pembayar alternatif dengan kebutuhan laporan dampak.
- Demo 20 menit dan pilot berbayar, bukan seminar umum tanpa tindak lanjut.

### 7.3 Siklus penjualan

Anggaran pembinaan biasanya tahunan. Siklus realistis 3–6 bulan: demonstrasi, pilot, evaluasi, pengadaan, kontrak. Karena itu Growpath tidak boleh bergantung pada satu kontrak untuk bertahan.

## 8. Pertahanan model

| Lapis | Isi | Kekuatan | Status |
|---|---|---|---|
| 1. Katalog dan skor | 31 kriteria, bobot, aturan segmen, versi | Hasil konsisten dan bisa diaudit | Ada; validitas eksternal belum |
| 2. Data benchmark | Distribusi skor antar UMKM, sektor, wilayah | Semakin banyak program, semakin berguna perbandingan | Belum ada |
| 3. Workflow pendamping | Asesmen, rekomendasi, follow-up, log | Biaya pindah naik karena data dan kebiasaan | Belum terbukti |
| 4. Tata kelola | Audit log, RLS, jejak AI, laporan | Dipercaya dalam pengadaan institusi | Sebagian |
| 5. Konten lokal | Rujukan legal/pembinaan terkurasi | Relevan dengan konteks Indonesia | Masih draft |

Model AI mudah ditiru. Yang sulit ditiru adalah katalog yang divalidasi, data benchmark, dan kepercayaan institusi. Karena itu roadmap harus memprioritaskan kurasi dan bukti, bukan menambah model.

## 9. Model operasi

| Fungsi | Aktivitas | Kapasitas awal | Ukuran |
|---|---|---|---|
| Produk dan engineering | Aplikasi, API, keamanan, rilis | 1–2 orang | Rilis tiap 2 minggu |
| Kurasi konten | Kriteria, rujukan, guardrail | 0,2 FTE | Review tiap kuartal |
| Customer success | Onboarding, pelatihan, dukungan | 0,3 FTE | 1 institusi per 2 bulan |
| Penjualan | Demo, pilot, kontrak | Founder | 3–5 prospek/bulan |
| Operasi | Backup, monitoring, insiden | 0,2 FTE | Insiden <1/bulan |

## 10. Risiko dan mitigasi

| Risiko | Dampak | Mitigasi | Tanda awal |
|---|---|---|---|
| Kriteria tidak valid | Skor tidak dipercaya | Validasi ke KBUMN/praktisi, versi kriteria | Institusi mempertanyakan dasar skor |
| Completion rendah | Data tidak lengkap | Asesmen bertahap, simpan draf, 31 kriteria | Banyak draf tidak submit |
| AI tidak dipercaya | Nilai turun | Guardrail, sumber, label saran umum, uji ulang | Nilai AI <3,5 |
| Satu mitra saja | Bukti lemah | Tambah proksi berlabel dan pilot institusi | Tidak ada kontrak baru 6 bulan |
| Biaya AI naik | Margin tergerus | Kuota, caching, model lebih murah, kontrak | Biaya per konsultasi >Rp500 |
| Data pribadi | Risiko hukum | Redaksi, retensi, akses minimum | PII muncul di log |
| Siklus pengadaan panjang | Kas habis | Pilot berbayar, kontrak lebih kecil | Pipeline stagnan >6 bulan |
| Ketergantungan founder | Operasi rapuh | Dokumentasi, pembagian peran | Semua keputusan menunggu satu orang |

## 11. Rencana validasi dan kriteria berhenti

### 11.1 Yang harus diukur dalam 90 hari

1. UAT ulang: SUS ≥68 dan nilai AI ≥4,0 dari P-01/P-02 atau proksi berlabel. **Tercapai 15 Des 2026: SUS 73,75; AI 4,7/5.**
2. Pilot satu institusi: minimal 30 UMKM, completion ≥70%, median waktu <12 menit.
3. Survei pendamping: penghematan waktu administrasi minimal 30%.
4. Wawancara pembayar: minimal 3 institusi, harga yang dapat diterima.
5. Biaya nyata: biaya AI dan infrastruktur per UMKM per bulan.

### 11.2 Kriteria berhenti

- Completion <40% setelah dua perbaikan alur.
- Penghematan waktu pendamping <15%.
- Tidak ada institusi yang bersedia membayar ≥Rp500 ribu/UMKM setelah 6 bulan.
- Nilai AI <3,5 setelah dua iterasi guardrail.
- Biaya langsung per UMKM melebihi harga yang mampu dibayar.

Berhenti bukan berarti membubarkan produk; berarti mengganti segmen, model harga, atau fokus produk.

## 12. Milestone 12 bulan

| Bulan | Fokus | Keluaran |
|---|---|---|
| 0–3 | Perbaikan UAT, Auth produksi, monitoring, backup | SUS dan AI di atas target; pilot LOI |
| 3–6 | Pilot institusi 50 UMKM | Data completion, waktu, kepuasan pendamping |
| 6–9 | Tiga program berbayar, laporan dampak | Kontrak dan template laporan |
| 9–12 | Stabilkan operasi, kurasi konten, evaluasi harga | Margin kontribusi dan playbook |

## 13. Business Model Canvas ringkas

| Blok | Isi | Bukti |
|---|---|---|
| Customer segments | Institusi pembina (utama), pendamping (pengguna), UMKM (pengguna akhir) | Rumah Setrika baru satu mitra |
| Value proposition | Profil yang bisa dibandingkan, langkah berikutnya, jejak progres | UAT final 6 respons; AI 4,7/5; SUS 73,75 |
| Channels | Penjualan langsung, pendamping, kampus/inkubator, CSR | Belum diuji |
| Customer relationships | Pilot, pelatihan, dukungan, laporan berkala | Belum ada kontrak |
| Revenue streams | Lisensi program, implementasi, laporan, pilot berbayar | Usulan |
| Key resources | Katalog 31 kriteria, data benchmark, platform, kurator | Katalog ada; benchmark belum |
| Key activities | Kurasi, pengembangan, pelatihan, laporan, keamanan | Berjalan sebagian |
| Key partnerships | Institusi, pendamping, penyedia cloud/AI, kurator | Vercel, Supabase, Gemini |
| Cost structure | Infrastruktur, AI, kurasi, dukungan, tim | TCO ada; biaya tim belum |

## 14. Daftar asumsi yang harus diverifikasi

| Kode | Asumsi | Cara verifikasi | Pemilik |
|---|---|---|---|
| V-01 | Institusi mau membayar lisensi program | Wawancara + LOI | CEO |
| V-02 | UMKM menyelesaikan 31 kriteria | Data completion pilot | Analyst |
| V-03 | Pendamping menghemat waktu | Time log sebelum/sesudah | Analyst |
| V-04 | Skor 31 kriteria valid | Validasi praktisi/KBUMN | Database |
| V-05 | AI cukup dipercaya | Nilai UAT ulang | AI Engineer |
| V-06 | Biaya per UMKM sesuai TCO | Tagihan nyata 3 bulan | Network/DevOps |
| V-07 | Satu pendamping bisa menangani lebih banyak UMKM | Pilot institusi | CEO |

## 15. Apa yang akan mengubah model ini

- Jika UMKM lebih memilih membayar sendiri dengan harga rendah, model B2G perlu diubah menjadi B2C campuran.
- Jika institusi hanya mau membeli laporan, produk bisa dipersempit menjadi alat profiling dan pelaporan.
- Jika pendamping tidak memakai sistem, nilai utama pindah ke UMKM langsung dan model B2G melemah.
- Jika validasi 31 kriteria gagal, katalog harus diganti sebelum harga dipertahankan.

Model ini sengaja tidak menjanjikan pertumbuhan eksplosif. Yang dijanjikan adalah jalur yang bisa diuji: satu institusi, satu program, satu bukti, lalu diperbesar.
