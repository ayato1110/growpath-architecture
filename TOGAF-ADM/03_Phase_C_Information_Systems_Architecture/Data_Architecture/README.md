# Data Architecture — Artefak Fase C

**Status:** final P16 (19 Desember 2026).

- `P16-ERD-Growpath.png` — satu ERD final P16: 23 tabel, 38 foreign key, 271 kolom (251 kolom tabel dasar + 20 kolom view), dari database aktif 16 Desember 2026.
- `diagrams/P16-ERD-Growpath.png` dan `.drawio` — salinan ERD final P16 (PNG untuk baca, drawio sumber editable).
- `erd-3nf.md` — ERD konseptual ke logis dan bukti 3NF; rujukan gambar final P16.
- `P13-31-Kriteria.md` — katalog 31 kriteria.
- `P13-31-Kriteria-Asumsi.md` — asumsi bobot, poin, segmen, dan rencana validasi.
- `kamus-data-p13.md` — kamus data 23 entitas.
- `seed-data.md` — penjelasan data uji.
- `db/` — migrasi `001_init.sql`, `002_p14.sql`, `003_p15_numeric_value.sql`, dan `seed.sql`.

Sumber kanonik di root repo: `02_Data/` dan `08_Source/db/`. File basi `erd-actual.png` dan `render_erd_actual.py` sudah dihapus pada pembersihan 19 Desember 2026.

Data uji adalah data sintetis. Skor dihitung Scoring Service, bukan AI.
