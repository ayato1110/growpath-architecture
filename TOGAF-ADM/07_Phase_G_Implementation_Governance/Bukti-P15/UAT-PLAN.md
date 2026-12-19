# P15 · Rencana UAT

> **Arsip historis (status per tanggal dokumen).** Hasil UAT final: 6 respons, nilai AI 4,7/5, SUS 73,75, dan 10/10 kasus dinyatakan lulus peserta. Gate 3 dan feature freeze dinyatakan selesai setelah presentasi akhir direview dosen pengampu (17 Desember 2026). Status final: [UAT-RESULTS-FINAL-20261215.md](UAT-RESULTS-FINAL-20261215.md) dan [FINAL-STATUS-20261219.md](../../08_Phase_H_Architecture_Change_Management/FINAL-STATUS-20261219.md).


**Mitra:** Rumah Setrika  
**Tanggal:** dijadwalkan ulang ke 6–7 Desember 2026. Tanggal dan jam final menunggu konfirmasi mitra. Jadwal awal 5 Desember 2026 pukul 10.00 WIB tidak dipakai lagi.  
**Status:** belum dijalankan. Dokumen ini rencana, bukan hasil. Build final sudah ter-deploy 5 Desember 2026.  
**Ruang lingkup:** lima Must, 31 kriteria, konsultasi AI, log, dan dashboard UMKM.

## 1. Tujuan

1. Membuktikan pelaku UMKM dapat mengisi data usaha, menyelesaikan 31 kriteria, dan membaca hasil tanpa pendampingan teknis.
2. Mengukur pemahaman pengguna terhadap skor, segmen, rekomendasi, dan langkah berikutnya.
3. Meminta dua pelaku UMKM menilai lima jawaban AI dengan skala 1–5.
4. Mengumpulkan skor SUS, waktu tugas, kesalahan, dan komentar sebelum Gate 3.
5. Menemukan bug prioritas sebelum feature freeze P15.

## 2. Peserta dan peran

| Peran | Orang | Tugas |
|---|---|---|
| Fasilitator | Ripa | Membacakan tugas, menjaga waktu, tidak membantu mengisi |
| Pencatat | Farras | Mencatat langkah, kesalahan, kutipan, dan waktu |
| Dukungan teknis | Bagas | Menjaga aplikasi, jaringan, dan akun |
| Data dan backup | Wisnu | Menjaga data uji dan bukti |
| Dokumentasi | Haikal | Foto, daftar hadir, dan bukti |
| Peserta utama | minimal 2 pelaku UMKM | Mengerjakan tugas dengan akun dan profil sendiri |
| Peserta proksi | minimal 3 bila mitra berhalangan | Profil proksi harus ditulis jelas |

Setiap peserta memakai akun dan profil sendiri. Jangan memakai satu profil Puding Coklat untuk semua peserta. Bila peserta proksi dipakai, tulis status proksi, latar usaha, dan alasannya di laporan. Jangan menyebut proksi sebagai mitra asli.

Akun staging yang disiapkan:
- `umkm@growpath.id` untuk peserta pertama.
- `umkm2@growpath.id` untuk peserta kedua. Login kedua akun sudah diuji di produksi pada 5 Desember 2026. Profil ujinya terpisah.

## 3. Prasyarat

- Build dengan 31 kriteria dan dashboard sudah merge ke `main` dan ter-deploy.
- Dua akun UMKM bisa login dan saling terisolasi.
- Data usaha peserta tidak memakai data pribadi sensitif.
- Kuota AI cukup. Kuota 10 pertanyaan per pengguna per hari; lima pertanyaan penilaian per peserta masih dalam batas.
- Formulir persetujuan, daftar hadir, lembar tugas, lembar penilaian AI, dan SUS sudah dicetak.
- Koneksi cadangan berupa tethering sudah dicoba.
- Pengingat untuk tanggal baru sudah dikirim ke mitra. Status pengiriman dicatat di `07_Evidence/P14-01/balasan/`.

## 4. Agenda 110 menit

| Waktu | Kegiatan |
|---|---|
| 10.00–10.10 | Pembukaan, tujuan, persetujuan, dan penjelasan bahwa ini bukan ujian |
| 10.10–10.20 | Peserta mengisi data usaha masing-masing |
| 10.20–10.50 | Asesmen 31 kriteria, satu aspek per layar |
| 10.50–11.00 | Tinjau jawaban, hitung skor, baca hasil dan segmen |
| 11.00–11.10 | Buka rencana aksi dan tandai satu langkah selesai |
| 11.10–11.30 | Konsultasi AI: lima pertanyaan dan penilaian lima jawaban |
| 11.30–11.40 | Buka log, filter tanggal, dan periksa sumber |
| 11.40–11.50 | Baca dashboard dan langkah berikutnya |
| 11.50–12.00 | Kuesioner SUS |
| 12.00–12.10 | Wawancara singkat dan penutup |

Jika waktu mepet, prioritaskan asesmen, hasil, rencana, lima jawaban AI, dan SUS. Tugas yang dilewati dicatat, bukan dianggap berhasil.

## 5. Skenario berbasis tugas

| ID | Tugas | Kriteria berhasil | Target waktu |
|---|---|---|---|
| T1 | Isi 10 field data usaha lalu simpan | Data tersimpan, kelengkapan 100% | 5 menit |
| T2 | Selesaikan lima aspek, total 31 pertanyaan | 31 jawaban tersimpan, progres 100% | 20 menit |
| T3 | Tinjau jawaban lalu hitung skor | Skor, segmen, dan lima dimensi tampil | 5 menit |
| T4 | Jelaskan hasil dengan kata sendiri | Peserta menyebut skor, segmen, dan satu aspek terendah | 3 menit |
| T5 | Buka rencana aksi dan tandai satu langkah selesai | Status selesai bertahan setelah muat ulang | 4 menit |
| T6 | Ajukan lima pertanyaan AI dari data usaha sendiri | Lima jawaban tersimpan di log | 10 menit |
| T7 | Nilai lima jawaban AI pada skala 1–5 | Lima nilai dan komentar tercatat | 8 menit |
| T8 | Buka log dan filter tanggal | Daftar berubah sesuai rentang tanggal | 4 menit |
| T9 | Baca dashboard | Langkah berikutnya, skor, segmen, dan aktivitas terlihat | 3 menit |
| T10 | Isi WhatsApp tidak valid lalu perbaiki | Pesan galat muncul dan peserta tahu cara memperbaiki | 3 menit |

## 6. Penilaian lima jawaban AI

Dua pelaku UMKM menilai lima jawaban AI. Setiap jawaban diberi satu nilai keseluruhan 1–5.

| Nilai | Arti |
|---:|---|
| 1 | Tidak menjawab pertanyaan atau menyesatkan |
| 2 | Sedikit relevan, sulit dipakai |
| 3 | Cukup relevan, masih perlu banyak perbaikan |
| 4 | Relevan dan bisa dipakai dengan sedikit penyesuaian |
| 5 | Relevan, jelas, dan langsung bisa dijalankan |

Lima pertanyaan yang dipakai:

1. Bagaimana cara menaikkan penjualan produk saya di marketplace?
2. Kemasan seperti apa yang cocok untuk pengiriman jarak jauh?
3. Bagaimana menentukan harga jual yang masuk akal untuk pelanggan sekitar?
4. Bagaimana membuat pelanggan membeli lagi?
5. Promosi lokal apa yang paling masuk akal dengan anggaran kecil?

Pencatat menyimpan `consultation_id` setiap jawaban. Nilai 1–5 dan komentar dicatat di `UAT-FORMS.md`. Jangan mengisi nilai sebelum peserta benar-benar membaca jawaban.

Catatan mutu:
- Satu jawaban yang dibatasi guardrail dicatat sebagai `blocked`, bukan sebagai jawaban substantif.
- Jika AI gagal menjawab karena kuota atau koneksi, catat sebagai kegagalan teknis, bukan nilai 1.
- Jangan memakai jawaban lama yang tidak dibuat dari data peserta sebagai pengganti.

## 7. Yang diukur

| Metrik | Cara | Target awal |
|---|---|---|
| Task success rate | Jumlah tugas berhasil dibagi total tugas | ≥ 80% |
| Waktu tugas | Stopwatch per tugas | Rata-rata ≤ 6 menit |
| Error kritis | Jumlah error yang menghentikan tugas | 0 |
| Pemahaman hasil | Peserta menyebut skor dan segmen benar | 2 dari 2 peserta |
| Nilai AI | Rata-rata lima jawaban per peserta | ≥ 4,0 |
| SUS | Kuesioner 10 butir | ≥ 68 |
| Kutipan | Catatan verbatim | Minimal 5 kutipan |

Angka di atas adalah target, bukan hasil. Jangan menulis skor SUS atau nilai AI sebelum formulir benar-benar diisi.

## 8. Alat dan bukti

- Dua laptop atau tablet, satu untuk setiap peserta bila tersedia.
- Satu lembar tugas per peserta.
- Satu lembar penilaian lima jawaban AI per peserta.
- Satu kuesioner SUS per peserta.
- Satu lembar catatan pencatat.
- Daftar hadir dan formulir persetujuan.
- Koneksi cadangan: tethering.
- Foto, rekaman, atau tangkapan layar hanya dengan izin peserta.

## 9. Etika dan data

- Minta izin sebelum mengambil foto atau merekam.
- Jangan menampilkan nama, nomor WhatsApp, atau alamat asli di bukti publik.
- Data uji dihapus atau dianonimkan setelah UAT.
- Peserta boleh berhenti kapan saja.
- Data yang dikirim ke Gemini free tier dapat dipakai Google. Gunakan data yang dianonimkan atau setujui billing bila data sensitif.
- Jangan memakai data peserta untuk mengisi profil akun lain.

## 10. Risiko

| Risiko | Mitigasi |
|---|---|
| Mitra belum mengonfirmasi tanggal baru | Konfirmasi ulang; siapkan opsi proksi dengan profil jelas |
| Internet mitra tidak stabil | Siapkan tethering dan catat kegagalan |
| Peserta tidak terbiasa perangkat | Pendamping hanya membantu perangkat, bukan mengisi |
| 31 pertanyaan melebihi waktu | Prioritaskan asesmen, hasil, AI, dan SUS; catat tugas yang dilewati |
| Akun peserta bermasalah saat hari H | Uji login H-1 dan siapkan akun cadangan |
| AI free tier membatasi atau gagal | Catat kegagalan; jangan mengarang jawaban |
| Data peserta sensitif | Anonimkan dan minta izin tertulis |

## 11. Output yang harus ada setelah UAT

1. Daftar hadir dan formulir persetujuan.
2. Lembar tugas terisi per peserta.
3. Lembar penilaian lima jawaban AI per peserta.
4. Kuesioner SUS terisi dan skor per peserta.
5. Catatan pencatat dan kutipan.
6. Foto kegiatan yang sudah diizinkan.
7. Laporan UAT singkat: temuan, tingkat keparahan, dan rencana perbaikan.
8. Tautan bukti di `07_Evidence/P15/`.

## 12. Status

Belum dijalankan. Jangan mengisi hasil, nilai AI, skor SUS, atau kutipan sebelum sesi benar-benar dilakukan.
