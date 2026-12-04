# P15 · Architecture Roadmap Growpath

**Tanggal:** 4 Desember 2026  
**Status:** rancangan roadmap P15. Bukan klaim bahwa fase 2 atau fase 3 sudah dibangun.  
**Sumber:** Vision v1.0, PRD, TRD, D-001 sampai D-050, hasil P14, dan tugas P15 halaman 32.

## 1. Posisi sekarang

Growpath berada di akhir P15. Fokus MVP adalah satu alur untuk pelaku UMKM:

```text
Login
→ data usaha
→ asesmen 31 kriteria
→ skor deterministik dan segmen
→ rekomendasi berbasis aturan
→ konsultasi AI
→ log jawaban
→ dashboard UMKM
```

Yang sudah ada:

- Login lokal, data usaha, asesmen, skor, segmen, dan rekomendasi.
- Konsultasi AI dengan Gemini 3.5 Flash-Lite, guardrail, kuota, dan log.
- Dashboard UMKM dengan langkah berikutnya, skor, progres, dan aktivitas terakhir.
- 31 kriteria di kode aplikasi melalui PR #62.
- Staging Vercel dan Supabase Seoul.
- Restore ke database baru dalam 29,5 detik.

Yang belum boleh dianggap selesai:

- UAT dan SUS dengan manusia.
- Deploy final setelah PR #62 merge.
- Backup terjadwal yang benar-benar berjalan.
- Roadmap ini dan rencana migrasi belum divalidasi mitra.
- Gate 3, feature freeze, dan tag v1.0.

## 2. Prinsip roadmap

1. Lima Must dulu. Tidak ada Must keenam.
2. Skor tetap deterministik. AI tidak menghitung skor atau prioritas.
3. Fase 2 tidak masuk MVP meskipun terlihat menarik.
4. Setiap fase punya bukti, pemilik, dan kriteria keluar.
5. Jangan menjanjikan manfaat yang belum diukur. Model biaya dan manfaat harus ditandai sebagai asumsi sampai divalidasi.

## 3. Fase MVP · P15–P16

**Tujuan:** lima Must selesai, diuji pengguna, dan bisa didemokan.

| Area | Isi | Status 4 Desember |
|---|---|---|
| Data usaha | 10 field demografi, validasi, simpan | Ada |
| Asesmen | 31 kriteria, lima aspek, draf, tinjau | Kode di PR #62 |
| Skor | Deterministik, segmen, lima dimensi | Ada; 31 kriteria setelah PR #62 |
| Rekomendasi | Tiga milestone dari kriteria terendah | Ada; teks 31 kriteria setelah PR #62 |
| Konsultasi AI | Gemini, guardrail, kuota, penafian, sumber | Ada |
| Log | Riwayat, detail, feedback, filter tanggal | Ada |
| Dashboard | Langkah berikutnya, skor, progres, aktivitas | Ada; perlu verifikasi staging |
| UAT dan SUS | Dua UMKM, lima jawaban AI, SUS | Belum dijalankan |
| Restore | Database baru, 15 menit | Lulus 29,5 detik |
| Backup terjadwal | Harian | Workflow ada; secret belum diisi |
| Gate 3 | Dry-run 7 menit, peer review | Belum |

**Kriteria keluar MVP:**

- Lima Must bisa diselesaikan di staging.
- UAT tercatat dengan bukti dan SUS.
- Restore terbukti.
- Roadmap dan rencana migrasi tersedia.
- Gate 3 dry-run dan peer review tercatat.
- Feature freeze di akhir P15.
- Tag v1.0 setelah temuan Gate 3 diperbaiki.

## 4. Fase 2 · Produksi awal

**Tujuan:** dari demo akademik menjadi layanan yang aman untuk mitra terbatas. Fase ini **belum dibangun**.

| Prioritas | Kapabilitas | Alasan | Dependensi |
|---:|---|---|---|
| 1 | Supabase Auth dan reset kata sandi | Login produksi, bukan mode local | Kredensial Supabase, uji migrasi akun |
| 2 | Backup harian dan monitoring | Operasi dasar sebelum mitra nyata | Supabase Pro atau object storage, Sentry |
| 3 | Audit log dan kontrol akses | Jejak perubahan dan isolasi tenant | RLS, peran, kebijakan retensi |
| 4 | Kuota dan biaya AI berbasis paket | Menahan biaya saat pengguna bertambah | Billing atau kuota manual |
| 5 | Notifikasi WhatsApp atau email | Pengingat langkah dan asesmen | Penyedia pesan, template, opt-in |
| 6 | Mentor dan pendamping | Pendampingan manusia di luar AI | Marketplace mentor, jadwal, pembayaran |
| 7 | Billing dan langganan | Model B2G | Gateway pembayaran, invoice, pajak |
| 8 | Mobile | Pengguna sering memakai ponsel | PWA dulu, aplikasi native kemudian |
| 9 | RAG penuh | Jawaban dari dokumen terkurasi | Kurasi dokumen, embedding, evaluasi |
| 10 | Analitik lanjutan | Laporan agregat untuk mitra | Data bersih, definisi metrik, privasi |
| 11 | Multi-tenant penuh dan white-label | Banyak institusi | Isolasi tenant, branding, SLA |
| 12 | SAML institusi | Login kampus atau dinas | Identitas institusi, kebijakan keamanan |

Urutan ini sengaja menaruh keamanan, backup, dan biaya sebelum fitur yang terlihat. Fase 2 tidak boleh dimulai sebelum MVP stabil dan UAT selesai.

## 5. Fase 3 · Skala B2G

**Tujuan:** Growpath dipakai beberapa institusi pembina. Fase ini **belum dibangun** dan berada di luar MVP.

- Dashboard agregat untuk institusi, bukan dashboard B2G di MVP.
- Laporan program pembinaan per wilayah atau sektor.
- Integrasi API dengan sistem institusi.
- Manajemen beberapa tenant dan peran institusi.
- SLA, audit, dan kebijakan retensi data.
- Evaluasi dampak program dengan metrik yang disepakati.

## 6. Model biaya dan manfaat mitra

Model ini adalah **kerangka kerja**, bukan hasil pengukuran. Angka harus diisi dengan data mitra sebelum dipakai dalam pitch.

### 6.1 Biaya

| Komponen | Sumber | Catatan |
|---|---|---|
| Infrastruktur | `04_Technology/P15-TCO.md` | Skenario B sekitar $73,92/bulan sebelum kontingensi |
| Operasional | Asumsi jam staf | Pendampingan, kurasi, dukungan |
| AI | Pemakaian per konsultasi | Kuota 10 per pengguna per hari |
| Kepatuhan | Asumsi | Privasi, audit, pelatihan |

### 6.2 Manfaat

| Manfaat | Cara mengukur | Status |
|---|---|---|
| Waktu persiapan asesmen berkurang | Menit per UMKM sebelum dan sesudah | Belum diukur |
| Cakupan UMKM yang dilayani bertambah | Jumlah UMKM per pendamping per bulan | Belum diukur |
| Laporan program lebih cepat | Jam penyusunan laporan | Belum diukur |
| Kualitas rekomendasi lebih konsisten | Kesamaan hasil untuk input sama | Bisa diuji deterministik |

### 6.3 Rumus sederhana

```text
Manfaat bersih per bulan =
  (waktu pendampingan yang dihemat × biaya jam pendamping)
  + (tambahan UMKM terlayani × nilai layanan per UMKM)
  - biaya infrastruktur
  - biaya operasional
```

Jangan mengisi angka manfaat tanpa data mitra. Untuk pitch, gunakan skenario "jika" dan sebut asumsinya.

## 7. Risiko roadmap

| Risiko | Dampak | Mitigasi |
|---|---|---|
| Fase 2 dikejar sebelum MVP stabil | MVP tidak selesai | Feature freeze dan gate |
| Biaya AI naik | Kuota dan biaya membengkak | Kuota, pemantauan, kontrak |
| Data pribadi masuk log | Risiko privasi | Redaksi, retensi, audit |
| Mitra hanya satu | Bukti manfaat lemah | Tambah proksi dengan profil jelas |
| Auth local dipakai di produksi | Risiko keamanan | Supabase Auth sebelum mitra nyata |
| Backup tidak berjalan | Kehilangan data | Workflow dan bukti run |

## 8. Keputusan yang dibutuhkan

1. Apakah fase 2 dimulai setelah P16 atau menunggu validasi mitra.
2. Siapa pemilik operasi backup dan monitoring.
3. Apakah billing memakai penyedia lokal atau internasional.
4. Apakah mobile dimulai dari PWA atau native.
5. Kapan Supabase Auth menggantikan mode local.

Roadmap ini tidak mengubah keputusan yang sudah dikunci. Perubahan besar harus lewat Change Request dan dicatat di `DECISIONS.md`.
