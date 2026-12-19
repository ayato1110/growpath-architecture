# DEPLOYMENT GROWPATH · P15 FINAL

**Tanggal verifikasi:** 16 Desember 2026 (region final diverifikasi 15 Desember 2026)
**Status:** produksi aktif. Frontend, backend, database, dan AI sudah dipakai UAT.
**Diagram:** `P15-Deployment-Diagram.png` (sumber: `.drawio`)
**Rujukan keputusan:** ADR-001, D-048, D-049, D-050.

![Deployment Growpath](P15-Deployment-Diagram.png)

## 1. Prinsip deployment

1. Browser tidak pernah menghubungi database. Semua mutasi lewat FastAPI.
2. Kunci database dan kunci AI hanya ada di backend, tidak di frontend dan tidak di repo.
3. Frontend dan backend berada di platform yang sama, tetapi tetap dua proyek Vercel terpisah.
4. Backend dilindungi Vercel Authentication. Frontend server mengirim header bypass saat memanggil backend.
5. Tabel fase 2 sudah ada di skema, tetapi belum dipakai alur MVP. Diagram menandainya dengan garis putus-putus.

## 2. Zona kepercayaan

| Zona | Isi | Batas |
|---|---|---|
| Publik | Browser UMKM dan pendamping | Hanya HTTPS 443, tanpa kredensial database |
| Vercel | Vercel Edge, Next.js frontend, FastAPI backend | Satu akun Vercel, dua proyek; edge sin1, fungsi backend & frontend region icn1 (Seoul) |
| Supabase | PostgreSQL 17 + pgvector | Seoul ap-northeast-2, pooler TLS 5432 |
| Layanan eksternal | Gemini API, GitHub, Sentry | HTTPS 443, keluar dari backend atau runner |

## 3. Komponen dan hubungan

### 3.1 Vercel Edge

- Menerima koneksi browser lewat HTTPS 443.
- Menangani DNS, TLS 1.3, CDN, dan routing ke proyek Vercel.
- Vercel Authentication melindungi deployment backend.
- Tidak menyimpan data aplikasi.

### 3.2 Frontend Next.js 16

| Butir | Nilai |
|---|---|
| Proyek | `growpath-staging` |
| URL | <https://growpath-staging.vercel.app> |
| Root | `08_Source/frontend` |
| Pola | App Router, Server Components, Server Actions |
| Login | Route handler `/api/login`, cookie sesi HttpOnly |
| Variabel | `BACKEND_URL`, `VERCEL_BYPASS_SECRET` |
| Hubungan ke backend | REST/JSON lewat HTTPS, menyertakan header bypass |

Frontend tidak menyimpan `DATABASE_URL`, `GEMINI_API_KEY`, atau service role key.

### 3.3 Backend FastAPI

| Butir | Nilai |
|---|---|
| Proyek | `growpath-api` |
| URL | <https://growpath-api.vercel.app> |
| Root | `08_Source/backend` |
| Runtime | Python 3.12, Vercel Functions |
| Lapisan | `api` → `services` → `repositories` → `models` |
| Auth | JWT lokal HS256, umur 60 menit, `AUTH_MODE=local` |
| Batas | Kuota AI 10/hari, burst 6/menit, timeout AI 20 detik |
| Kontrak | OpenAPI 15 path bisnis + auth/health |
| Variabel | `DATABASE_URL`, `GEMINI_API_KEY`, `LOCAL_USERS`, `LOCAL_AUTH_SECRET`, `AI_*` |

Backend adalah satu-satunya pihak yang boleh membaca atau menulis database dan memanggil Gemini.

### 3.4 Supabase PostgreSQL

| Butir | Nilai |
|---|---|
| Layanan | Supabase PostgreSQL 17 + pgvector |
| Region | Seoul, ap-northeast-2 |
| Koneksi | Session pooler, port 5432, TLS |
| Skema | 23 tabel, 38 foreign key |
| Kontrol | RLS, trigger append-only, view laporan dari `002_p14.sql` |
| Isi utama | tenant, user, profil UMKM, asesmen, skor, roadmap, konsultasi, log AI, katalog 31 kriteria |

ERD final P16 ada di `../02_Data/diagrams/P16-ERD-Growpath.png` (23 tabel, 38 foreign key, 271 kolom).

### 3.5 Gemini API

| Butir | Nilai |
|---|---|
| Model | `gemini-3.5-flash-lite` |
| Protokol | HTTPS 443 dari backend |
| Keluaran | JSON dengan `responseSchema` |
| Ketahanan | Retry 429/5xx maksimal 3 percobaan, lalu `503 AI_PROVIDER_BUSY` |
| Guardrail | Pertanyaan diskrining, PII diredaksi, sumber dibatasi, skor tidak dihitung AI |

### 3.6 GitHub dan backup

- Repository menjadi sumber kode dan pull request.
- Push ke `main` memicu deploy otomatis Vercel.
- GitHub Actions menjalankan `pg_dump` logis setiap 02.00 WIB.
- Artefak backup disimpan 7 hari.
- Backup tidak memberi High Availability; ini cadangan logis harian.

### 3.7 Sentry

- Direncanakan, belum aktif.
- Pada diagram digambar putus-putus agar tidak diklaim sebagai monitoring berjalan.

## 4. Alur request

1. Browser membuka `https://growpath-staging.vercel.app` lewat HTTPS 443.
2. Vercel Edge menyelesaikan TLS dan meneruskan request ke Next.js.
3. Next.js merender halaman atau menjalankan Server Action.
4. Untuk data, server Next.js memanggil `https://growpath-api.vercel.app` dengan JWT pengguna dan header bypass.
5. FastAPI memvalidasi JWT, memeriksa peran dan kuota, lalu memanggil service.
6. Service membaca atau menulis PostgreSQL lewat pooler TLS 5432.
7. Untuk konsultasi, service memanggil Gemini lewat HTTPS 443, memeriksa guardrail, lalu menyimpan jawaban dan log.
8. Respons kembali ke Next.js, lalu ke browser. Browser tidak pernah melihat kredensial database atau AI.

## 5. Alur non-request

| Alur | Pemicu | Jalur | Bukti |
|---|---|---|---|
| Deploy | Push ke `main` | GitHub → Vercel build → produksi | Riwayat deployment Vercel |
| Backup | Jadwal 02.00 WIB | GitHub Actions → Supabase pooler → artefak | `07_Evidence/P15/BACKUP-RUN-*.txt` |
| Restore | Manual | Artefak → database baru | `07_Evidence/P15/RESTORE-DRILL.md` |
| Monitoring | Rencana | Backend → Sentry | Belum aktif |

## 6. Port dan protokol

| Dari | Ke | Port | Protokol | Isi |
|---|---|---:|---|---|
| Browser | Vercel Edge | 443 | HTTPS/TLS 1.3 | Halaman, Server Action |
| Next.js server | FastAPI | 443 | HTTPS | REST/JSON, JWT, header bypass |
| FastAPI | Supabase pooler | 5432 | PostgreSQL TLS | SQL, transaksi |
| FastAPI | Gemini API | 443 | HTTPS | Prompt dan JSON |
| GitHub Actions | Supabase pooler | 5432 | PostgreSQL TLS | `pg_dump` |
| Backend | Sentry (rencana) | 443 | HTTPS | Error |

## 7. Kontrol keamanan

| Kontrol | Status | Catatan |
|---|---|---|
| TLS di semua jalur publik | Aktif | Vercel dan Supabase |
| Rahasia hanya di dashboard | Aktif | `.env` tidak masuk repo |
| Vercel Authentication di backend | Aktif | Frontend mengirim header bypass dari server |
| JWT 60 menit | Aktif | `LOCAL_TOKEN_TTL_MINUTES=60` |
| CORS hanya origin frontend | Aktif | Diisi di environment |
| RLS dan trigger append-only | Aktif | Lapisan kedua setelah backend |
| Redaksi PII di AI | Aktif | Email, telepon, NIK, rekening |
| Rate limit AI | Aktif | 10/hari, 6/menit |
| Backup harian | Aktif | GitHub Actions, retensi 7 hari |
| Monitoring error | Belum | Sentry direncanakan |

## 8. Batas dan risiko

| Risiko | Dampak | Mitigasi |
|---|---|---|
| Supabase Free pause setelah idle | Aplikasi gagal sampai bangun | Buka `/health` sebelum demo; naik ke Pro untuk produksi |
| Kuota Gemini | Jawaban gagal sementara | Retry, pesan 503, kuota harian |
| Vercel Hobby non-komersial | Tidak layak untuk lisensi institusi | Naik ke Vercel Pro saat komersial |
| Tanpa IP statis | Tidak bisa allowlist IP | Akses lewat token, TLS, dan RLS |
| Tanpa Sentry | Error pengguna tidak terpantau | Aktifkan sebelum pilot institusi |
| Backup hanya logis | Kehilangan data sejak backup terakhir | Backup harian + restore drill |

## 9. Bukti

- Diagram: `P15-Deployment-Diagram.png`, sumber `P15-Deployment-Diagram.drawio`, vektor `P15-Deployment-Diagram.svg`.
- Health produksi: `GET https://growpath-api.vercel.app/health` → `{"status":"ok"}`.
- Login produksi: `https://growpath-staging.vercel.app/login` → HTTP 200.
- Uji 31 kriteria, 5 dimensi, 3 milestone, dan konsultasi AI: `07_Evidence/P15/`.
- Backup dan restore: `07_Evidence/P15/BACKUP-RUN-20261205.txt`, `RESTORE-DRILL.md`.
