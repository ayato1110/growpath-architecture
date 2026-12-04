# P15 · Outline Dry-run Pitch 7 Menit

**Status:** kerangka. Angka UAT, SUS, dan nilai AI wajib diisi setelah sesi nyata. Jangan memakai angka contoh sebagai hasil.

## 1. Aturan

- Maksimal 10 slide.
- Durasi 7 menit, latihan dengan stopwatch.
- Demo dari database nyata, bukan slide atau prototipe.
- Setiap angka punya sumber.
- Jangan menampilkan testimoni atau klaim tanpa bukti.
- Siapkan video cadangan bila demo live gagal.

## 2. Susunan slide

| Slide | Waktu | Isi | Bukti |
|---:|---:|---|---|
| 1 | 0.00–0.40 | Masalah UMKM dan mitra Rumah Setrika | Konfirmasi mitra |
| 2 | 0.40–1.05 | Growpath dan lima Must | PRD, visi |
| 3 | 1.05–1.45 | Data usaha dan 31 kriteria | Demo atau screenshot |
| 4 | 1.45–2.30 | Skor deterministik, segmen, lima aspek | Hasil asesmen |
| 5 | 2.30–3.05 | Rekomendasi berbasis aturan | Rencana aksi |
| 6 | 3.05–3.50 | Konsultasi AI, guardrail, log | Demo konsultasi |
| 7 | 3.50–4.25 | Dashboard dan langkah berikutnya | Demo beranda |
| 8 | 4.25–5.30 | UAT, SUS, dan lima jawaban AI | Laporan UAT asli |
| 9 | 5.30–6.20 | Arsitektur, keamanan, dan restore | Diagram, bukti restore |
| 10 | 6.20–7.00 | Roadmap, biaya/manfaat, penutup | Roadmap P15 |

## 3. Naskah ringkas

### Slide 1 · Masalah

“Banyak UMKM punya data usaha dan catatan, tetapi tidak tahu langkah berikutnya. Pendamping juga terbatas. Growpath membantu menilai kondisi usaha, menyusun prioritas, dan menjawab pertanyaan dengan konteks usaha.”

Sebut mitra dan izin data. Jangan menyebut testimoni yang belum ada.

### Slide 2 · Growpath dan lima Must

“MVP Growpath punya lima fitur: data usaha, konsultasi AI, rekomendasi, log jawaban AI, dan dashboard UMKM. Tidak ada fitur Must keenam.”

### Slide 3 · Data dan asesmen

“Pengguna mengisi 10 data usaha, lalu 31 kriteria dalam lima aspek. Asesmen disimpan sebagai draf dan bisa dilanjutkan.”

### Slide 4 · Skor

“Skor dihitung dengan aturan tetap, bukan oleh AI. Hasil menampilkan skor total, segmen, dan lima aspek. Input yang sama menghasilkan skor yang sama.”

### Slide 5 · Rekomendasi

“Tiga kriteria terendah menjadi tiga langkah prioritas. Rekomendasi berasal dari aturan, bukan keputusan model.”

### Slide 6 · Konsultasi dan log

“AI hanya menarasikan dan menjawab. Setiap jawaban punya sumber, penafian, kuota, dan log. Pertanyaan yang meminta skor, kepastian hukum, atau data sensitif dibatasi.”

### Slide 7 · Dashboard

“Beranda menjawab satu pertanyaan: apa langkah berikutnya. Ada skor, progres lima aspek, aktivitas terakhir, dan tautan ke asesmen, rencana, konsultasi, serta log.”

### Slide 8 · UAT dan SUS

Isi dengan hasil asli:

- jumlah peserta dan status mitra/proksi;
- task success rate;
- rata-rata nilai lima jawaban AI;
- skor SUS;
- temuan utama.

Jika UAT belum dijalankan, jangan tampilkan slide ini sebagai hasil. Tulis “belum dijalankan” dan jelaskan rencananya.

### Slide 9 · Arsitektur dan restore

“Frontend dan backend di Vercel, database Supabase Seoul. Restore ke database baru berhasil dalam 29,5 detik dengan 23 tabel dan 0 perbedaan pada drill 4 Desember 2026.”

### Slide 10 · Roadmap dan penutup

“MVP selesai di P15–P16. Fase 2 mencakup auth produksi, backup dan monitoring, mentor, billing, serta mobile. Fase 3 mencakup skala B2G. Kami tidak membangun fase 2 sebelum MVP stabil.”

## 4. Pertanyaan yang mungkin diajukan

| Pertanyaan | Jawaban singkat |
|---|---|
| Apakah AI menghitung skor? | Tidak. Skor deterministik di service skor. |
| Bagaimana data pribadi dilindungi? | Minimalisasi, redaksi, isolasi akun, dan data UAT dianonimkan. |
| Mengapa baru 31 kriteria? | 31 adalah katalog KBUMN yang dipakai sebagai mesin rekomendasi. |
| Apa bukti UAT? | Formulir, catatan, SUS, dan bukti yang disimpan di `07_Evidence/P15/`. |
| Apa risiko terbesar? | Kualitas jawaban AI dan adopsi pengguna. Keduanya diuji lewat UAT. |
| Kapan fase 2? | Setelah MVP stabil dan temuan Gate 3 diperbaiki. |

## 5. Checklist sebelum latihan

- [ ] Semua angka UAT asli.
- [ ] Semua tautan bukti hidup.
- [ ] Demo memakai akun dan data yang diuji.
- [ ] Waktu 7 menit diukur.
- [ ] Video cadangan siap.
- [ ] Tidak ada klaim fase 2 sudah dibangun.
- [ ] Tidak ada data pribadi di slide.
