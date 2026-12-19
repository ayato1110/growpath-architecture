# 02_Data

Folder ini memuat arsitektur data Growpath.

## Artefak data P13–P16

- `P13-31-Kriteria.md` — katalog 31 kriteria
- `P13-31-Kriteria-Asumsi.md` — asumsi bobot, poin, segmen, dan rencana validasi
- `erd-3nf.md` — ERD konseptual ke logis dan bukti 3NF
- `kamus-data-p13.md` — kamus data 23 entitas
- `seed-data.md` — penjelasan data uji
- `P13-Backup-Script-Wisnu-v01.sh` — backup dan verifikasi restore
- `diagrams/P16-ERD-Growpath.png` — ERD final P16: 23 tabel, 38 foreign key, 271 kolom (251 tabel dasar + 20 view), dari database aktif 16 Desember 2026
- `diagrams/P16-ERD-Growpath.drawio` — sumber editable ERD final P16

DDL: `../08_Source/db/migrations/001_init.sql`, `002_p14.sql`, `003_p15_numeric_value.sql`.
Seed: `../08_Source/db/seed/seed.sql`.

Data uji adalah data sintetis. Skor diisi Scoring Service, bukan AI. File `diagrams/erd-actual.png` dan `render_erd_actual.py` lama sudah dihapus pada pembersihan 19 Desember 2026; ERD final ada di `P16-ERD-Growpath.png/.drawio`.
