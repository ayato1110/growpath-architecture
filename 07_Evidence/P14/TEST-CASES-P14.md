# P14 · 15 Test Case Black-Box

**Sumber:** user story P13 dan aturan skor `P13-31-KRITERIA.md`.  
**Lingkup:** data usaha, asesmen Psikografi + Pasar, skor, segmen, rekomendasi.  
**Dijalankan:** 27 November 2026 di lokal (`http://127.0.0.1:8001`) dan staging (`https://growpath-api.vercel.app`).  
**Hasil:** 14 lulus, 1 lulus sebagian, 0 gagal. Bukti: `smoke-report.json`, `smoke-report-staging.json`, dan tangkapan layar di `screenshots/`.  
**Uji manual terakhir:** 1 Desember 2026, lokal, memakai akun uji kedua yang belum punya profil.

## Prasyarat

- `001_init.sql`, `seed.sql`, dan `002_p14.sql` sudah dijalankan.
- Backend dan frontend berjalan.
- Akun `umkm@growpath.id` bisa masuk.

## Test case

| ID | Judul | Prasyarat | Langkah | Hasil yang diharapkan | Status |
|---|---|---|---|---|---|
| TC-01 | Masuk sebagai UMKM | Akun uji ada | Buka `/login`, isi email dan kata sandi UMKM | Diarahkan ke `/app`, nama akun tampil | Lulus · smoke TC-01 |
| TC-02 | Peran non-UMKM ditolak | Akun pendamping ada | Masuk, buka `/app/data-usaha` | Halaman menampilkan penolakan atau diarahkan; endpoint data menjawab 403 | Lulus · smoke TC-02 (403) |
| TC-03 | Data usaha kosong | Belum pernah mengisi profil | Buka `/app/data-usaha` | Form kosong, tanpa pesan galat, tombol simpan tersedia | Lulus · manual 1 Des 2026 · `screenshots/08-data-usaha-kosong.jpg` |
| TC-04 | Simpan data usaha lengkap | Login UMKM | Isi 10 field, simpan | Data tersimpan, kelengkapan 100%, diarahkan ke asesmen | Lulus · smoke TC-04 · `screenshots/02-data-usaha.jpg` |
| TC-05 | WhatsApp tidak valid | Login UMKM | Isi WhatsApp `abc`, simpan | Pesan galat pada field WhatsApp, data tidak tersimpan | Lulus · smoke TC-05 (422) |
| TC-06 | Sektor tidak valid | Login UMKM | Kirim sektor di luar daftar | Ditolak 422, pesan validasi tampil | Lulus · smoke TC-06 (422) |
| TC-07 | Asesmen tanpa profil | Profil dihapus atau akun baru | Buka `/app/asesmen` | Diarahkan ke data usaha, bukan membuat asesmen | Lulus · manual 1 Des 2026 · URL berubah ke `/app/data-usaha`, tidak ada form asesmen |
| TC-08 | Draf asesmen berisi 12 kriteria | Profil lengkap | Buka `/app/asesmen` | Dua aspek: Psikografi 3, Pasar 9 | Lulus · smoke TC-08 (3 + 9 kriteria) |
| TC-09 | Simpan jawaban aspek | Draf ada | Jawab 3 kriteria Psikografi, simpan | Jawaban tersimpan, lanjut ke Pasar, progres bertambah | Lulus · smoke TC-09 |
| TC-10 | Opsi jawaban tidak dikenal | Draf ada | Kirim `option` yang tidak ada di katalog | Ditolak 422, jawaban lama tidak berubah | Lulus · smoke TC-10 (422) |
| TC-11 | Kirim asesmen belum lengkap | Baru 3 dari 12 terjawab | Tekan hitung skor | Ditolak 422, daftar kriteria yang belum dijawab disebut | Lulus · smoke TC-11 (422 + daftar kriteria kurang) |
| TC-12 | Skor deterministik | 12 jawaban sama | Kirim dua kali dengan jawaban identik | Skor total dan segmen sama pada kedua hasil | Lulus · smoke TC-12 (skor dan segmen sama) |
| TC-13 | Batas segmen | 12 jawaban dengan skor total 30, 55, 80 | Hitung skor | 30 masuk segmen 2, 55 segmen 3, 80 segmen 4 | Lulus sebagian · skor 47,92 masuk segmen 2; ambang 55 dan 80 belum diuji |
| TC-14 | Cakupan hasil | Asesmen selesai | Buka `/app/hasil/{id}` | Skor, segmen, dua dimensi, dan teks "12 dari 31 kriteria dinilai" tampil | Lulus · smoke TC-14 · `screenshots/04-hasil.jpg` |
| TC-15 | Rekomendasi dan status | Asesmen selesai | Buka `/app/rencana/{id}`, tandai satu langkah selesai | Tiga langkah dari tiga kriteria terendah; status selesai tersimpan setelah muat ulang | Lulus · smoke TC-15 dan TC-15b · `screenshots/05-rencana.jpg` |

## Catatan eksekusi

- Dijalankan dua kali: 27 November 2026 pukul 07.42 UTC di lokal dan 08.35 UTC di staging. Keduanya 15 lulus, 2 skip, 0 gagal; rincian per kasus ada di `smoke-report.json` dan `smoke-report-staging.json`.
- Hasil di kolom status berasal dari smoke test API. Lapisan UI diperiksa lewat tangkapan layar di `screenshots/`, bukan E2E otomatis.
- TC-03 dan TC-07 ditutup 1 Desember 2026 dengan akun uji kedua `umkm2@growpath.id` yang belum punya profil. Pengujian dilakukan di lokal, bukan staging, karena `LOCAL_USERS` staging tidak diubah.
- Akun kedua hanya ada di `08_Source/backend/.env` lokal dan tidak di-commit. Isinya: email `umkm2@growpath.id`, peran `umkm`, tenant `22222222-2222-4222-8222-222222222222`.
- Saat login, backend membuat baris tenant dan user di database lewat `ensure_identity`, tanpa membuat profil usaha. Itu yang membuat state kosong bisa diuji.
- TC-13 baru diuji pada satu titik: skor 47,92 jatuh di segmen 2. Ambang 55 (batas segmen 2 ke 3) dan 80 (batas segmen 3 ke 4) belum diuji.
- Untuk TC-07, bukti yang sah adalah perubahan URL dari `/app/asesmen` ke `/app/data-usaha`. Tangkapan layar tidak dipakai karena halaman tujuan sama dengan TC-03 sehingga gambarnya identik dan tidak membuktikan apa pun.
- TC-12 memakai jawaban yang sama persis; perbedaan hasil berarti skor tidak deterministik.
- Jangan menulis hasil UAT atau SUS dari test case ini.
