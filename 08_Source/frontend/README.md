# Frontend

Frontend Growpath memakai Next.js App Router, React, TypeScript, dan Tailwind CSS. Struktur final ada di [`../../03_Application/P13-App-Structure.md`](../../03_Application/P13-App-Structure.md).

Aturan utama:

- `app/` hanya untuk routing, layout, dan komposisi.
- Komponen dasar dan domain mengikuti desain Growpath.
- Semua akses data melewati FastAPI.
- Browser tidak mengakses tabel Supabase langsung.

Status final P16: halaman login, Beranda, data usaha, asesmen 31 kriteria, tinjau, hasil, rencana aksi, konsultasi AI, log, dan dashboard sudah tersedia. Lint, typecheck, dan build sukses. Lihat `../README.md`.
