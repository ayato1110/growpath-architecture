# P15 · Rencana Migrasi dan Impor Data

**Tanggal:** 4 Desember 2026  
**Status:** rencana dan skrip impor tersedia. Uji 5 Desember 2026 memakai tiga baris anonim pada database drill; belum ada data mitra asli yang diimpor.  
**Pemilik:** Wisnu Nugroho, dengan review Ripa dan Farras.

## 1. Tujuan

Memindahkan data usaha dari spreadsheet, buku lama, atau formulir kertas ke Growpath tanpa:

- memasukkan data pribadi mentah ke repo;
- menggandakan profil;
- merusak data staging;
- mengklaim impor berhasil tanpa verifikasi.

## 2. Sumber data yang mungkin

| Sumber | Isi | Kualitas |
|---|---|---|
| Spreadsheet pendamping | Nama usaha, pemilik, kontak, sektor, omzet | Bervariasi |
| Buku catatan mitra | Penjualan, biaya, aset | Tidak seragam |
| Formulir asesmen kertas | Jawaban 31 kriteria | Perlu dipindai dan diverifikasi |
| Data program pembinaan | Daftar UMKM dan status | Perlu izin institusi |

Jangan memakai data dari sumber yang tidak memberi izin. Jangan mengambil data pribadi dari grup WhatsApp tanpa persetujuan.

## 3. Target data

Profil UMKM memakai 10 field demografi:

| Kolom database | Wajib | Contoh anonim |
|---|---|---|
| `business_name` | Ya | Usaha A |
| `owner_name` | Ya | Pemilik A |
| `gender` | Tidak | undisclosed |
| `age` | Tidak | 35 |
| `whatsapp` | Tidak | kosong |
| `email` | Tidak | kosong |
| `address` | Tidak | Kota A |
| `sector` | Ya | jasa |
| `established_year` | Ya | 2018 |
| `operation_months` | Ya | 60 |
| `business_description` | Tidak | Usaha jasa setrika |

Jawaban asesmen dipetakan memakai kode kriteria `PSY-01` sampai `KEU-09`. Jangan memetakan jawaban ke nomor urut tanpa mencocokkan kode.

## 4. Aturan anonimisasi

| Data | Tindakan |
|---|---|
| Nama orang | Ganti dengan `Pemilik A`, `Pemilik B` |
| Nama usaha | Ganti dengan `Usaha A`, `Usaha B` bila belum ada izin |
| Nomor WhatsApp | Kosongkan atau ganti dengan nomor uji yang disetujui |
| Email | Kosongkan atau ganti dengan email uji |
| Alamat | Turunkan ke tingkat kota atau kosongkan |
| Nama pelanggan atau supplier | Hapus |
| Data keuangan sensitif | Bulatkan atau kosongkan |

Simpan kunci anonim di luar repo. Jangan menyimpan pemetaan nama asli ke kode di repo publik.

## 5. Format CSV

```csv
business_name,owner_name,gender,age,whatsapp,email,address,sector,established_year,operation_months,business_description
Usaha A,Pemilik A,undisclosed,35,,,Kota A,jasa,2018,60,Usaha jasa setrika
Usaha B,Pemilik B,female,42,,,Kota B,kuliner,2020,36,Usaha makanan rumahan
Usaha C,Pemilik C,male,29,,,Kota C,perdagangan,2022,18,Usaha perdagangan kecil
```

Aturan:

- UTF-8, koma sebagai pemisah, satu baris satu usaha.
- Header wajib sama dengan daftar di atas.
- Jangan memakai rumus spreadsheet di dalam CSV.
- Jangan menyertakan nomor telepon asli.
- File contoh harus jelas diberi nama `contoh-impor-anonim.csv`.

## 6. Validasi sebelum impor

1. Semua kolom wajib terisi.
2. `sector` termasuk daftar yang didukung aplikasi.
3. `established_year` masuk akal dan tidak di masa depan.
4. `operation_months` konsisten dengan tahun berdiri.
5. `whatsapp` kosong atau format Indonesia yang valid.
6. Tidak ada nama usaha dan pemilik yang sama persis berulang.
7. Jumlah baris cocok dengan manifest sumber.
8. Tidak ada data pribadi yang lolos dari anonimisasi.

## 7. Langkah impor

1. Inventaris sumber dan minta izin.
2. Salin data ke CSV anonim.
3. Validasi CSV dengan skrip.
4. Backup database sebelum impor.
5. Uji impor di database hasil restore, bukan staging.
6. Periksa jumlah baris, kelengkapan, dan duplikat.
7. Impor ke staging hanya setelah ada persetujuan dan backup.
8. Catat jumlah berhasil, gagal, dan alasan gagal.
9. Hapus file sementara yang berisi data asli.
10. Simpan bukti di `07_Evidence/P15/`.

## 8. Rollback

- Sebelum impor, buat backup logis dan catat waktu.
- Impor batch uji ke tenant atau database terpisah agar bisa dihapus.
- Untuk impor ke staging, gunakan penanda batch yang disepakati. Skema saat ini belum punya kolom batch, jadi rollback massal harus lewat backup atau penghapusan tenant uji.
- Jangan menghapus data pengguna lain saat rollback.
- Jika ragu, hentikan impor dan pulihkan dari backup.

## 9. Batas MVP

- MVP adalah satu pengguna satu tenant. Impor massal banyak UMKM ke satu tenant bukan alur produk final.
- Untuk P15, impor anonim cukup dibuktikan pada database uji atau tenant uji.
- Impor produksi untuk banyak UMKM memerlukan keputusan multi-tenant dan onboarding, yang masuk fase 2.
- Jangan menambah fitur impor ke UI MVP tanpa Change Request.

## 10. Bukti yang harus ada

- CSV contoh anonim.
- Hasil validasi.
- Backup sebelum impor.
- Log jumlah baris sebelum dan sesudah.
- Bukti rollback atau pembersihan.
- Catatan izin dan sumber data.

## 11. Status

Skrip `08_Source/db/import_profiles.py` sudah dibuat dan diuji 5 Desember 2026 pada database drill. Hasil: tiga baris anonim, tiga user, tiga profil, tenant `impor-p15-20261205`, lalu database drill dihapus. Bukti ada di `07_Evidence/P15/IMPORT-ANONIM-20261205.txt`.

Belum ada data mitra asli yang diimpor ke staging. Jangan menulis "data mitra sudah dimigrasikan" sebelum ada CSV anonim yang disetujui, backup, log impor, dan verifikasi pada target yang disepakati.
