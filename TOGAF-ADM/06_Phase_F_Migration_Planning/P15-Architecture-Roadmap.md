# P15 · Architecture Roadmap Growpath

**Disusun:** 4 Desember 2026 · **Diperbarui:** 19 Desember 2026 (final P16)  
**Status:** roadmap P15–P16 selesai untuk MVP; fase 2 dan fase 3 **belum dibangun**.  
**Sumber:** Vision v1.0, PRD, TRD, D-001 sampai D-050, hasil P14, tugas P15 halaman 32, laporan akhir P16 Bab 6.4 dan Bab 8.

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

Status final P16 (19 Desember 2026):

- Lima Must berjalan di produksi: login, data usaha, asesmen 31 kriteria, skor deterministik, rekomendasi, konsultasi AI + log, dan dashboard.
- Frontend dan backend production aktif di Vercel Functions region `icn1`; database Supabase PostgreSQL 17 Seoul.
- UAT final: 6 respons (2 awal, 2 penilaian ulang AI, 2 revisi SUS); nilai AI 4,7/5 dan SUS 73,75; 10/10 kasus dinyatakan lulus oleh peserta (bukan task success rate formal).
- Backup harian aktif; restore ke database baru terbukti 23 tabel, 0 selisih, 29,5 detik, dan restore artefak backup terjadwal 28,8 detik.
- Gate 3 dan feature freeze dinyatakan selesai setelah presentasi akhir direview dosen pengampu (17 Desember 2026).
- Tag v1.0 tidak dibuat di repositori ini.

Yang belum boleh dianggap selesai:

- Fase 2 (auth produksi, billing, mentor, notifikasi, mobile, RAG penuh) dan fase 3 (skala B2G) belum dibangun.
- Validasi harga, margin, dan willingness to pay institusi tetap agenda pilot.
- Bukti observasi UAT formal (waktu tugas, error per tugas, daftar hadir, persetujuan tertulis, foto/rekaman) tidak tercatat sehingga task success rate formal tidak diklaim.
- Sentry dan Supabase Auth belum aktif di produksi.

## 2. Prinsip roadmap

1. Lima Must dulu. Tidak ada Must keenam.
2. Skor tetap deterministik. AI tidak menghitung skor atau prioritas.
3. Fase 2 tidak masuk MVP meskipun terlihat menarik.
4. Setiap fase punya bukti, pemilik, dan kriteria keluar.
5. Jangan menjanjikan manfaat yang belum diukur. Model biaya dan manfaat harus ditandai sebagai asumsi sampai divalidasi.

## 3. Fase MVP · P15–P16

**Tujuan:** lima Must selesai, diuji pengguna, dan bisa didemokan.

| Area | Isi | Status final P16 (19 Desember 2026) |
|---|---|---|
| Data usaha | 10 field demografi, validasi, simpan | Live di produksi |
| Asesmen | 31 kriteria, lima aspek, draf, tinjau | Live di produksi |
| Skor | Deterministik, segmen, lima dimensi | Live; 31 kriteria, 5 dimensi |
| Rekomendasi | Tiga milestone dari kriteria terendah | Live; 3 milestone |
| Konsultasi AI | Gemini, guardrail, kuota, penafian, sumber | Live; prompt v2, responseSchema, retry |
| Log | Riwayat, detail, feedback, filter tanggal | Live |
| Dashboard | Langkah berikutnya, skor, progres, aktivitas | Live dan terverifikasi di produksi |
| UAT dan SUS | Dua UMKM, lima jawaban AI, SUS | 6 respons; AI 4,7/5; SUS 73,75; 10/10 kasus dinyatakan lulus peserta |
| Restore | Database baru, 15 menit | Terbukti: 23 tabel, 0 selisih, 29,5 detik |
| Backup terjadwal | Harian | Aktif; run pertama 5 Des 2026, restore artefak 28,8 detik |
| Gate 3 | Dry-run 7 menit, peer review | Selesai setelah presentasi akhir direview dosen pengampu (17 Des 2026) |
| Feature freeze | Setelah Gate 3 | Selesai bersama Gate 3 |
| Tag v1.0 | Setelah temuan Gate 3 diperbaiki | Tidak dibuat di repositori ini |

**Kriteria keluar MVP:**

- Lima Must bisa diselesaikan di staging.
- UAT tercatat dengan bukti dan SUS.
- Restore terbukti.
- Roadmap dan rencana migrasi tersedia.
- Gate 3 dry-run dan peer review tercatat. **Selesai setelah presentasi akhir direview dosen pengampu (17 Desember 2026).**
- Feature freeze di akhir P15. **Selesai bersama Gate 3.**
- Tag v1.0 setelah temuan Gate 3 diperbaiki. **Tidak dibuat di repositori ini; status gate dicatat di laporan dan bukti P16.**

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
