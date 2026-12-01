# P14 · Deployment Staging Final

**Tanggal:** 27 November 2026  
**Status:** rencana awal sudah dieksekusi. Realisasi ada di §0; §1 sampai §7 disimpan sebagai catatan rencana dan rujukan langkah deploy.  
**Rujukan:** ADR-001 (Accepted), D-046, `P13-Hosting-Options.md`.

## 0. Realisasi 27 November 2026

| Komponen | Realisasi | Catatan |
|---|---|---|
| Frontend | https://growpath-staging.vercel.app | Vercel Hobby, root `08_Source/frontend`, deploy dari branch `staging` |
| Backend | https://growpath-api.vercel.app | Vercel Functions Python 3.12, root `08_Source/backend`, entrypoint `app/main.py` |
| Database | Supabase PostgreSQL 17.12, Seoul | Sama dengan database verifikasi P14 |
| Protection | Vercel Authentication aktif di backend; frontend memakai shareable link | Frontend server mengirim `x-vercel-protection-bypass` ke backend |
| Render | Tidak dipakai | Render meminta verifikasi kartu kredit; keputusan dicatat D-049 |

Deploy dilakukan lewat Vercel CLI dari branch `staging`, bukan dari `main`, agar kode P14 yang dipakai. Dependency backend memakai `requirements.txt`; `pyproject.toml` dihapus agar Vercel tidak mengabaikan requirements.

## 1. Rencana awal (digantikan §0)

Tabel ini adalah rencana sebelum eksekusi. Yang benar-benar dipakai: frontend Vercel, backend Vercel Functions Python 3.12, database Supabase Seoul, dan Gemini 3.5 Flash-Lite dengan DeepSeek sebagai cadangan. Baris Render dan baris AI di bawah tidak berlaku.

| Komponen | Layanan | Region | Catatan |
|---|---|---|---|
| Frontend | Vercel Hobby | Singapore (fra1 terdekat) | Proyek akademik non-komersial |
| Backend | ~~Render Free, Python 3.12~~ | Singapore | Tidak dipakai. Digantikan Vercel Functions, lihat D-049 |
| Database | Supabase PostgreSQL 17 + pgvector | Northeast Asia (Seoul), ap-northeast-2 | Session pooler port 5432; region mengikuti pilihan Asia-Pacific saat provisioning |
| AI | ~~DeepSeek API~~ | - | Tidak dipakai P14. Di P15: Gemini 3.5 Flash-Lite utama, DeepSeek cadangan |
| Observability | Sentry | - | Ditambahkan setelah staging hidup |

Alur rencana awal: browser → Vercel (Next.js server) → Render (FastAPI) → Supabase (PostgreSQL). Alur yang berjalan: browser → Vercel (Next.js server) → Vercel Functions (FastAPI) → Supabase. Browser tidak pernah menghubungi database langsung.

## 2. Variabel lingkungan

### Backend (Vercel Functions)

Variabel di bawah dibaca dari dashboard Vercel project `growpath-api`.

| Variabel | Nilai staging |
|---|---|
| `APP_ENV` | `staging` |
| `AUTH_MODE` | `local` sampai Supabase Auth siap |
| `LOCAL_AUTH_SECRET` | disimpan di environment Vercel, bukan repo |
| `LOCAL_USERS` | JSON akun uji, disimpan di dashboard |
| `DATABASE_URL` | connection string Session pooler + `sslmode=require` |
| `CORS_ORIGINS` | URL produksi Vercel, tanpa garis miring di akhir |
| `DB_POOL_SIZE` | `5` |
| `DB_MAX_OVERFLOW` | `5` |
| `GEMINI_API_KEY` | diisi di P15; tidak pernah masuk repo |
| `DEEPSEEK_API_KEY` | cadangan P15; tidak pernah masuk repo |

`APP_ENV=production` menolak `AUTH_MODE=local`; karena itu staging memakai `APP_ENV=staging`.

### Vercel (frontend)

| Variabel | Nilai staging |
|---|---|
| `BACKEND_URL` | `https://growpath-api.vercel.app` |
| `AUTH_MODE` | `local` |

Jangan menaruh `DATABASE_URL`, service role key, atau API key DeepSeek di frontend.

## 3. Langkah deploy

1. **Database**
   - Project Supabase `growpath` sudah dibuat pada 27 November 2026 (ref `xckzrccbxxkisrbtrdmx`, region Seoul).
   - Jalankan `001_init.sql`, `seed.sql`, `002_p14.sql` lewat SQL Editor atau `psql`.
   - Verifikasi dengan `db/verify_p14.sql`.
2. **Backend**
   - Vercel → Add New Project → root directory `08_Source/backend`.
   - Deploy dari branch `staging` lewat CLI, bukan dari `main`, agar kode P14 yang dipakai.
   - Isi variabel environment dari tabel §2 di dashboard Vercel.
   - Deploy, lalu cek `GET /health` mengembalikan `status: ok`.
3. **Frontend**
   - Vercel → Add New Project → root directory `08_Source/frontend`.
   - Isi `BACKEND_URL`.
   - Deploy, lalu buka `/login`.
4. **CORS**
   - Setelah URL frontend didapat, perbarui `CORS_ORIGINS` di Vercel (backend) dan redeploy.
5. **Bukti**
   - Simpan tangkapan layar health check, login, data usaha, hasil, dan rencana di `07_Evidence/P14/screenshots/`.

## 4. IP plan

Frontend dan backend berjalan di Vercel; database Supabase di Seoul. Ketiganya memakai egress bersama dan **tidak memberi IP statis** pada paket gratis. Karena itu:

- Tidak ada allowlist IP untuk mitra atau kampus.
- Akses database dibatasi connection string, TLS, dan RLS, bukan IP.
- Bila institusi mensyaratkan IP tetap, opsi lanjutan adalah Cloudflare Tunnel atau paket berbayar dengan static egress. Itu di luar P14.

## 5. Checklist keamanan staging

| Kontrol | Status |
|---|---|
| HTTPS di semua domain | Bawaan Vercel |
| Rahasia hanya di dashboard, bukan repo | Wajib |
| `.env` tidak di-commit | `.gitignore` sudah menutup |
| `DATABASE_URL` memakai TLS | `sslmode=require` |
| CORS hanya origin frontend | Diisi setelah URL Vercel ada |
| Token lokal berumur 60 menit | `LOCAL_TOKEN_TTL_MINUTES=60` |
| RLS aktif di tabel | Sudah ada di `001_init.sql`; backend memakai role owner, RLS menjadi lapisan kedua |
| Tanpa service role key di browser | Wajib |
| Log tidak memuat kata sandi atau token | Periksa sebelum demo |
| Backup database | Supabase gratis tidak menyediakan backup harian; skrip backup P15 wajib sebelum UAT |

## 6. Risiko dan mitigasi

| Risiko | Mitigasi |
|---|---|
| Cold start Vercel Functions | Buka `/health` dan halaman login 1–2 menit sebelum demo |
| Koneksi pooler menolak prepared statement | `prepare_threshold=None` sudah diset di `core/db.py` |
| Database gratis tanpa backup | Jalankan backup manual sebelum UAT; jangan pakai data nyata |
| Kuota Vercel Hobby | Proyek non-komersial; upgrade bila dikomersialkan |
| Satu role database | Buat role aplikasi terbatas di P15 bila diperlukan |

## 7. Rollback

- Frontend: Vercel → Deployments → Promote deployment sebelumnya.
- Backend: Vercel → Deployments → Promote deployment stabil terakhir.
- Database: migrasi bersifat maju; `001_init.sql` menghapus tabel, jadi jangan dijalankan di database berisi data tanpa backup.
