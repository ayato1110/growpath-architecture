# 08_Source

Folder ini memuat kode aplikasi, struktur kerja, changelog, dan panduan menjalankan.

Status final 19 Desember 2026: lima Must berjalan di produksi. Backend 98 tes lulus, 5 skip; frontend lint, typecheck, dan build lulus; UAT final 6 respons (nilai AI 4,7/5; SUS 73,75; 10/10 kasus dinyatakan lulus peserta). Lihat `../07_Evidence/P16/FINAL-STATUS-20261219.md`.

## Struktur

```text
08_Source/
  frontend/       Next.js App Router dan TypeScript
  backend/        FastAPI, Pydantic v2
  db/             Migrasi, seed, backup, restore, impor anonim
  tests/          Smoke test live P14
  docs/           Catatan implementasi
  README.md
  CHANGELOG.md
```

Dokumen lengkap: [`../03_Application/P13-App-Structure.md`](../03_Application/P13-App-Structure.md).

Folder `tests/` berisi smoke test live, bukan unit test backend. Unit test ada di `backend/tests/`. Folder `docs/` memuat panduan pengguna dan daftar route. Folder `db/` memuat migrasi 001–003, seed, backup, restore, dan impor; rincian di [`db/README.md`](db/README.md).

## Branch

- `main` untuk rilis, gate, demo, dan submission.
- `dev` untuk integrasi harian. Semua pull request mengarah ke `dev`.
- `feature/<topik>` untuk fitur aplikasi.
- `docs/<topik>` untuk dokumen dan struktur.
- `hotfix/<topik>` untuk perbaikan mendesak dari `main`, lalu kembali ke `dev`.

Jangan push langsung ke `main` atau `dev`. Aturan lengkap ada di [`../CONTRIBUTING.md`](../CONTRIBUTING.md).

## Batas P13 dan implementasi lokal

P13 menetapkan pola, struktur folder, kontrak API, dan branch. P14–P15 mengisi implementasi: data usaha, asesmen 31 kriteria, skor, rekomendasi, konsultasi AI, log, dan dashboard. Deploy final ada di Vercel dan Supabase.

## Menjalankan aplikasi

Bagian ini menjelaskan cara menjalankan aplikasi lokal dan produksi. Lima Must sudah ada di folder ini.

| Folder | Isi | Port lokal |
|---|---|---|
| `frontend/` | Next.js App Router, TypeScript, Tailwind, token DESIGN.md | 3000 |
| `backend/` | FastAPI, Pydantic v2, verifikasi JWT, CORS | 8000 |

### Prasyarat

- Node.js 20.9 atau lebih baru dan npm. Diuji pada Node 24.14.1 dan npm 11.11.0.
- Python 3.12 dan pip. Diuji pada Python 3.12.5.
- Git dan akses ke repositori ini.

### Clone

```bash
git clone https://github.com/ayato1110/growpath-architecture.git
cd growpath-architecture
git checkout dev
```

### 1. Siapkan backend

Windows (PowerShell atau Command Prompt):

```bat
cd 08_Source\backend
python -m venv .venv
.venv\Scripts\activate
pip install -r requirements.txt
copy .env.example .env
```

macOS atau Linux:

```bash
cd 08_Source/backend
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
cp .env.example .env
```

Jalankan backend:

```bat
.venv\Scripts\python -m uvicorn app.main:app --host 127.0.0.1 --port 8000 --reload
```

macOS atau Linux memakai `.venv/bin/python`.

Backend berhenti dengan pesan jelas bila `AUTH_MODE=local` dipakai tanpa `LOCAL_AUTH_SECRET`, tanpa `LOCAL_USERS`, atau bila `LOCAL_AUTH_SECRET` kurang dari 32 karakter. Nilainya sudah terisi di `.env.example`.

### 2. Siapkan frontend

```bat
cd 08_Source\frontend
npm install
copy .env.example .env.local
npm run dev
```

macOS atau Linux memakai `cp .env.example .env.local`.

Buka `http://localhost:3000`. Halaman `/` mengarah ke `/app`, dan `/app` mengarah ke `/login` selama belum ada sesi.

## Database

Skema, seed, dan view laporan ada di `db/`:

```bash
psql "$DATABASE_URL" -f 08_Source/db/migrations/001_init.sql
psql "$DATABASE_URL" -f 08_Source/db/seed/seed.sql
psql "$DATABASE_URL" -f 08_Source/db/migrations/002_p14.sql
```

`001_init.sql` menghapus objek Growpath yang ada. Jalankan hanya di database kosong atau database uji. Seed memuat data uji, bukan data produksi. Bukti eksekusi ada di `07_Evidence/DDL.png`, `07_Evidence/SEED.png`, dan uji RLS di `07_Evidence/`. `002_p14.sql` menambah view `v_assessment_report` untuk laporan asesmen dan progres roadmap.

Supabase memakai connection string pooler dengan `sslmode=require`. Untuk lokal, isi `DATABASE_URL` di `backend/.env`; backend menolak endpoint data dengan 503 bila variabel ini kosong, tetapi login dan health check tetap berjalan.

## Alur P14

Dua fitur Must yang berjalan: data usaha dan rekomendasi.

1. Masuk, lalu isi `/app/data-usaha` (10 field demografi).
2. `/app/asesmen` membuat draf, menilai aspek Psikografi dan Pasar.
3. `/app/asesmen/{id}/tinjau` memeriksa jawaban sebelum menghitung.
4. `/app/hasil/{id}` menampilkan skor, segmen, dan cakupan kriteria.
5. `/app/rencana/{id}` menampilkan tiga langkah prioritas dan statusnya.

Skor dihitung di `backend/app/services/scoring.py` dengan aturan tetap. Rekomendasi dibuat di `backend/app/services/recommendation.py` dari tiga kriteria terendah. AI tidak dipanggil untuk skor maupun prioritas.

### Variabel lingkungan backend

| Variabel | Arti |
|---|---|
| `APP_ENV` | `development` saat lokal. Nilai `production` menolak `AUTH_MODE=local`. |
| `AUTH_MODE` | `local` atau `supabase`. |
| `CORS_ORIGINS` | Daftar origin dipisah koma. Hanya frontend lokal. |
| `SUPABASE_URL` | URL proyek Supabase, dipakai untuk JWKS dan login. |
| `SUPABASE_ANON_KEY` | Anon key, dipakai backend saat `AUTH_MODE=supabase`. |
| `SUPABASE_JWT_SECRET` | Opsional, cadangan HS256 untuk proyek Supabase lama. |
| `DATABASE_URL` | Connection string PostgreSQL/Supabase untuk data usaha, asesmen, skor, dan roadmap. |
| `DB_POOL_SIZE` | Jumlah koneksi tetap, bawaan 5. |
| `DB_MAX_OVERFLOW` | Koneksi tambahan di atas pool, bawaan 5. |
| `LOCAL_AUTH_SECRET` | Kunci HS256 token lokal. Ganti dengan nilai acak. |
| `LOCAL_TOKEN_TTL_MINUTES` | Umur token lokal dalam menit. |
| `LOCAL_USERS` | Daftar akun uji dalam JSON, satu objek per peran. |
| `GEMINI_API_KEY` | API key Gemini untuk backend. Jangan isi di frontend. |
| `GEMINI_BASE_URL` | Base URL Google Generative Language, bawaan `https://generativelanguage.googleapis.com/v1beta`. |
| `GEMINI_MODEL` | Model yang dipakai, `gemini-3.5-flash-lite`. |
| `AI_DAILY_QUOTA` | Kuota konsultasi per pengguna per hari, bawaan 10. |
| `AI_BURST_LIMIT` | Kuota konsultasi per pengguna per menit, bawaan 6. |

### Variabel lingkungan frontend

| Variabel | Arti |
|---|---|
| `AUTH_MODE` | Harus sama dengan `AUTH_MODE` backend. |
| `BACKEND_URL` | Alamat backend, bawaan `http://127.0.0.1:8000`. |
| `NEXT_PUBLIC_SUPABASE_URL` | URL proyek Supabase untuk jalur Supabase. |
| `NEXT_PUBLIC_SUPABASE_ANON_KEY` | Anon key Supabase. Ini kunci publik, bukan service role. |

### Mode local untuk pengembangan

Mode ini dipakai bila kredensial Supabase belum tersedia. Isi `AUTH_MODE=local` di kedua `.env`, lalu masuk dengan salah satu akun dari `LOCAL_USERS`. Setiap akun punya email, kata sandi, peran, tenant, dan nama sendiri. Backend menolak start bila `LOCAL_USERS` kosong, ada email ganda di dalamnya, atau `LOCAL_AUTH_SECRET` kurang dari 32 karakter. Token yang diterbitkan hanya HS256 lokal, bertanda `iss=growpath-local`, dan backend menolak membuatnya saat `APP_ENV=production`.

Akun bawaan di `.env.example`, semuanya dengan kata sandi `change-me-password`:

| Email | Peran |
|---|---|
| `umkm@growpath.id` | `umkm` |
| `pendamping@growpath.id` | `pendamping` |
| `mentor@growpath.id` | `mentor` |
| `admin.b2g@growpath.id` | `admin_b2g` |
| `admin.platform@growpath.id` | `admin_platform` |

Untuk mengganti atau menambah akun, sunting array JSON di `LOCAL_USERS` lalu restart backend. Semua akun memakai tenant yang sama selama pengujian. Peran yang berbeda belum mengubah isi layar, karena fitur per peran baru ada bersama asesmen dan konsultasi.

### Mode Supabase Auth

1. Isi `NEXT_PUBLIC_SUPABASE_URL` dan `NEXT_PUBLIC_SUPABASE_ANON_KEY` di `frontend/.env.local`.
2. Isi `SUPABASE_URL` dan `SUPABASE_ANON_KEY` di `backend/.env`.
3. Set `AUTH_MODE=supabase` di kedua file.
4. Buat pengguna di Supabase Auth, lalu isi `app_metadata` pengguna dengan `tenant_id` (UUID) dan `app_role` (misalnya `umkm`). Jangan memakai kunci `role`, karena Supabase memakainya untuk peran Postgres (`authenticated`).
5. Backend memverifikasi token lewat JWKS `{SUPABASE_URL}/auth/v1/.well-known/jwks.json`. Bila proyek memakai HS256 lama, isi `SUPABASE_JWT_SECRET`.

Jalur Supabase sudah ditulis tetapi belum diuji di mesin ini karena tidak ada kredensial. Yang terbukti berjalan adalah mode local, dan bukti di `07_Evidence/PR14-06/` berasal dari mode local.

### Cek endpoint

```bash
curl http://127.0.0.1:8000/health
curl -i http://127.0.0.1:8000/auth/me
curl -X POST http://127.0.0.1:8000/auth/login \
  -H "Content-Type: application/json" \
  -d '{"email":"umkm@growpath.id","password":"change-me-password"}'
```

- `/health` mengembalikan `status`, `version`, dan `dependencies`.
- `/auth/me` tanpa token mengembalikan 401 `application/problem+json` dengan `code`.
- `/auth/login` mengembalikan `access_token`, `expires_in`, dan `user` berisi `role` serta `tenant_id`.
- `/auth/me` dengan header `Authorization: Bearer <token>` mengembalikan identitas, tenant, dan peran.

### Lint, build, dan tes

Backend:

```bat
.venv\Scripts\python -m pytest -q
.venv\Scripts\python -m ruff check .
```

Frontend:

```bat
npm run lint
npm run build
```

Tes frontend otomatis (Vitest dan Playwright sesuai TRD) belum ada. Alur login diuji manual di browser dan lewat screenshot.

### Troubleshooting

| Gejala | Penyebab dan perbaikan |
|---|---|
| `LOCAL_USERS wajib berisi minimal satu akun` | `backend/.env` belum dibuat atau `LOCAL_USERS` kosong. Salin dari `.env.example`. |
| `LOCAL_USERS memuat email ganda` | Ada email yang sama dua kali di array JSON. Hapus salah satunya. |
| UI menampilkan `Tidak dapat menghubungi server` | Backend belum jalan atau `BACKEND_URL` salah. Cek `http://127.0.0.1:8000/health`. |
| `/app` selalu kembali ke `/login` | Cookie sesi tidak ada atau token kedaluwarsa. Masuk ulang. Periksa juga `LOCAL_AUTH_SECRET` yang berubah. |
| Browser menolak permintaan dengan pesan CORS | Frontend harus dibuka dari `http://localhost:3000` atau `http://127.0.0.1:3000`, sesuai `CORS_ORIGINS`. |
| `EADDRINUSE` pada port 3000 atau 8000 | Ada proses lain di port itu. Hentikan, atau jalankan dengan port lain dan sesuaikan `BACKEND_URL` serta `CORS_ORIGINS`. |
| Build frontend gagal saat mengunduh font | `next/font/google` butuh jaringan pada build pertama. Jalankan build dengan koneksi aktif. |
| `email` ditolak saat login | Alamat email harus berbentuk valid. Domain `.test` dan `.example` ditolak validator. |

### Catatan keamanan

- `.env` dan `.env.local` tidak pernah di-commit. Yang ada di repo hanya `.env.example` dengan nilai contoh.
- Service role key hanya boleh ada di backend, tidak pernah di `NEXT_PUBLIC_*` dan tidak pernah di browser.
- Mode local hanya untuk development. Backend menolak start bila `APP_ENV=production` dengan `AUTH_MODE=local`, dan token lokal ditolak di luar mode itu.
- Token disimpan di cookie `httpOnly`, jadi JavaScript halaman tidak bisa membacanya.
- Logout menghapus cookie sesi. Pencabutan refresh token Supabase belum diimplementasikan.
- Jangan mengarahkan `CORS_ORIGINS` ke domain publik untuk mode local.

### Batas scope

Aplikasi sudah mencakup login, data usaha, asesmen 31 kriteria, skor, rekomendasi, konsultasi AI, log, dan dashboard. UAT final mencatat 6 respons dengan nilai AI 4,7/5 dan SUS 73,75; Gate 3 dan feature freeze dinyatakan selesai setelah presentasi akhir direview dosen pengampu (17 Desember 2026). Tag v1.0 tidak dibuat di repositori ini.

Backend memakai dependency `require_role` untuk endpoint yang dibatasi per peran; endpoint auth/health tetap tersedia untuk pengecekan sesi dan kesehatan layanan.
