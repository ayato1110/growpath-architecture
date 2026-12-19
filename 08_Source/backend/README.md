# Backend

Backend Growpath memakai FastAPI, Pydantic v2, SQLAlchemy 2, dan psycopg 3. Struktur final ada di [`../../03_Application/P13-App-Structure.md`](../../03_Application/P13-App-Structure.md).

Aturan utama:

- `api/` hanya menangani HTTP.
- `services/` memuat aturan bisnis, skor, rekomendasi, dan AI.
- `repositories/` adalah satu-satunya lapisan yang mengakses database.
- `models/` memakai SQLAlchemy 2.x.
- Migrasi SQL ada di `../db/migrations/`.
- `tenant_id` dan `user_id` diambil dari JWT.

Status final P16: login/role, data usaha, asesmen 31 kriteria, skor deterministik, rekomendasi, konsultasi AI + guardrail, log, dan dashboard tersedia. 98 unit test lulus, 5 skip. Lihat `../README.md`.
