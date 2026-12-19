# Uji Ulang Kualitas Jawaban AI · 13 Desember 2026

> **Arsip historis (status per tanggal dokumen).** Hasil UAT final: 6 respons, nilai AI 4,7/5, SUS 73,75, dan 10/10 kasus dinyatakan lulus peserta. Gate 3 dan feature freeze dinyatakan selesai setelah presentasi akhir direview dosen pengampu (17 Desember 2026). Status final: [UAT-RESULTS-FINAL-20261215.md](UAT-RESULTS-FINAL-20261215.md) dan [FINAL-STATUS-20261219.md](../../08_Phase_H_Architecture_Change_Management/FINAL-STATUS-20261219.md).


**Sumber masalah:** `UAT-RESULTS-20261213.md`. Nilai AI 1,8 dari 5 karena prompt v1 menolak menjawab saat dokumen rujukan tidak cukup.

**Perbaikan yang diuji:**

- Prompt `growpath-consult-v2`: tetap memberi saran umum yang aman saat dokumen rujukan kosong, dengan awalan `Saran umum:` dan tanpa mengklaim sumber.
- Provider Gemini mengulang otomatis saat HTTP 429 atau 5xx, maksimal 3 percobaan.
- Keluaran model memakai `responseSchema` dan `responseMimeType: application/json` agar selalu JSON valid; provider juga mengulang bila JSON tidak valid.
- Batas burst konsultasi naik dari 3 menjadi 6 per menit agar satu sesi lima pertanyaan tidak terpotong.

## 1. Metode

- Backend lokal dengan kode prompt v2.
- Akun `umkm2@growpath.id`, profil Rumah Setrika, sektor jasa, 60 bulan.
- Asesmen 31 kriteria disubmit, lalu lima pertanyaan UAT dikirim berurutan dengan jeda 12 detik.
- Data uji dihapus setelah pengujian.

## 2. Hasil

| No | Pertanyaan | Status | Sumber | Isi jawaban (ringkas) |
|---:|---|---|---|---|
| 1 | Kenaikan penjualan di marketplace | Succeeded | Skor aspek Pasar | Skor Pasar 10,0; saran perbarui foto/deskripsi, promo, layanan cepat |
| 2 | Kemasan untuk pengiriman jauh | Succeeded | Tidak ada | Saran umum: pelindung berlapis, plastik kedap air, bubble wrap, label alamat |
| 3 | Harga jual untuk pelanggan sekitar | Succeeded | Skor aspek Pasar | Hitung biaya, survei harga sekitar, tetapkan margin wajar |
| 4 | Membuat pelanggan membeli lagi | Succeeded | Skor aspek Pasar | Catat pelanggan, kirim pengingat WhatsApp, beri insentif kunjungan |
| 5 | Promosi lokal dengan anggaran kecil | Succeeded | Tidak ada | Promosi mulut ke mulut, brosur sekitar, grup WhatsApp warga, daftar di peta digital |

Hasil: **5 dari 5 pertanyaan dijawab**, tidak ada `Informasi belum tersedia`. Empat jawaban memakai konteks skor asesmen; dua jawaban memakai jalur saran umum yang diberi label.

### 2.1 Uji produksi setelah deploy

Kode yang sama diuji di `https://growpath-api.vercel.app` pada 13 Desember 2026, lima pertanyaan dengan jeda 15 detik.

| No | HTTP | Waktu | Status | Sumber |
|---:|---:|---:|---|---|
| 1 | 201 | 7,2 s | Succeeded | Skor aspek Pasar, tiga prioritas |
| 2 | 201 | 7,1 s | Succeeded | Tidak ada |
| 3 | 201 | 7,0 s | Succeeded | Catat transaksi harian |
| 4 | 201 | 7,0 s | Succeeded | Skor aspek Pasar |
| 5 | 201 | 7,0 s | Succeeded | Skor aspek Pasar |

Hasil produksi: **5/5 succeeded**, tanpa `502`. Data uji dihapus setelah pengujian.

## 3. Perbandingan dengan UAT

| Butir | Sebelum (v1) | Sesudah (v2) |
|---|---|---|
| Jawaban berisi `Informasi belum tersedia` | 4/5 pada P-01, 2/5 pada P-02 | 0/5 |
| Jawaban yang menjawab pertanyaan | 1/5 pada P-01, 3/5 pada P-02 | 5/5 |
| Nilai peserta | 1,8 | Belum diukur ulang |

## 4. Uji khusus pertanyaan harga

Pertanyaan 3 sempat gagal `502` karena model mengembalikan JSON tidak valid. Setelah `responseSchema` dipakai, pertanyaan yang sama diuji tiga kali: **3/3 berhasil** (201, status `succeeded`, panjang 604, 535, dan 339 karakter).

## 5. Batas pengujian

- Ini uji teknis, **bukan** penilaian peserta. Nilai 1,8 belum bisa diganti sebelum P-01 dan P-02 atau proksi berlabel menilai ulang.
- Dokumen pengetahuan masih satu chunk draft. Jawaban yang tidak memakai sumber diberi label saran umum, bukan rujukan.
- Kuota Gemini dapat membatasi permintaan beruntun. Provider sekarang mengulang, lalu mengembalikan `503 AI_PROVIDER_BUSY` dengan pesan yang bisa ditindaklanjuti, bukan `502` tanpa penjelasan.

## 6. Tindak lanjut

1. ~~Deploy backend dan frontend ke produksi.~~ Selesai 13 Desember 2026; produksi 5/5.
2. Minta P-01 dan P-02 menilai ulang lima jawaban yang sama lewat template chat, tanpa membuat formulir kedua.
3. Catat nilai baru di `UAT-RESULTS-20261213.md`; jangan menghapus nilai lama.
