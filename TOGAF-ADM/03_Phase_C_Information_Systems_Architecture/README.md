# Phase C — Information Systems Architecture — Artefak

**Tujuan fase:** merancang arsitektur data dan arsitektur aplikasi berdasarkan kebutuhan bisnis: model data 3NF, kamus data, 31 kriteria, kontrak API, arsitektur AI, guardrail, dan rancangan UX.

## Jawaban 30 detik

“Fase C terdiri dari dua bagian: Data Architecture dan Application Architecture. Di Data Architecture ada ERD aktual 23 tabel/38 foreign key yang sama dengan database produksi, kamus data, 31 kriteria, DDL dan seed. Di Application Architecture ada struktur Next.js + FastAPI, OpenAPI 15 endpoint, arsitektur AI dengan guardrail, dan wireframe/high-fidelity.”

## Subfolder 1 — Data Architecture

Folder: [`Data_Architecture/`](Data_Architecture/)

| Artefak | File | Kegunaan saat ditanya |
|---|---|---|
| ERD final P16 (3NF) | [`Data_Architecture/diagrams/P16-ERD-Growpath.png`](Data_Architecture/diagrams/P16-ERD-Growpath.png) · [`.drawio`](Data_Architecture/diagrams/P16-ERD-Growpath.drawio) | Satu gambar ERD final 23 tabel, 38 FK, 271 kolom dari database produksi; sumber editable `.drawio`. |
| ERD & bukti 3NF | [`Data_Architecture/erd-3nf.md`](Data_Architecture/erd-3nf.md) | Daftar 23 entitas, kardinalitas, bukti 1NF/2NF/3NF, denormalisasi yang disengaja. |
| Kamus data | [`Data_Architecture/kamus-data-p13.md`](Data_Architecture/kamus-data-p13.md) | Definisi entitas/atribut, tipe data, null, validasi, retensi. |
| Katalog 31 kriteria | [`Data_Architecture/P13-31-Kriteria.md`](Data_Architecture/P13-31-Kriteria.md) · [`P13-31-Kriteria-Asumsi.md`](Data_Architecture/P13-31-Kriteria-Asumsi.md) | 31 kriteria lima aspek scoring; Demografi non-scoring 10 field; asumsi bobot/segmen. |
| Seed data | [`Data_Architecture/seed-data.md`](Data_Architecture/seed-data.md) | Penjelasan data uji dan seed. |
| DDL & migrasi | [`Data_Architecture/db/001_init.sql`](Data_Architecture/db/001_init.sql) · [`002_p14.sql`](Data_Architecture/db/002_p14.sql) · [`003_p15_numeric_value.sql`](Data_Architecture/db/003_p15_numeric_value.sql) | Skema 23 tabel, view laporan, dan perbaikan numeric(18,2). |
| Seed SQL | [`Data_Architecture/db/seed.sql`](Data_Architecture/db/seed.sql) | Seed 31 kriteria, dimensi, segmen, plan. |
| Sumber editable ERD | [`Data_Architecture/diagrams/P16-ERD-Growpath.drawio`](Data_Architecture/diagrams/P16-ERD-Growpath.drawio) | Sumber draw.io untuk ERD final P16 (23 tabel, 38 FK, 271 kolom). |

**Poin yang sering ditanya:** 23 tabel, 38 foreign key, 3NF; `assessment_answer.numeric_value` = `numeric(18,2)` setelah migrasi 003; submit asesmen satu transaksi; RLS per tenant; trigger append-only pada `progress_log` & `audit_log`; `ai_answer_log` menyimpan jawaban + feedback; view `v_assessment_report`; lima tabel fase 2 (`mentor_session`, `subscription`, `invoice`, `report`, `notification`) ada tetapi belum dipakai. Verifikasi 16 Des 2026: ERD 23 tabel = database aktual 23 tabel; 38 FK = 38 FK; 271 kolom.

## Subfolder 2 — Application Architecture

Folder: [`Application_Architecture/`](Application_Architecture/)

| Artefak | File | Kegunaan saat ditanya |
|---|---|---|
| Struktur aplikasi | [`Application_Architecture/P13-App-Structure.md`](Application_Architecture/P13-App-Structure.md) | Monorepo `08_Source`, Next.js App Router, FastAPI berlapis `api/schemas/services/repositories/models`, Supabase. |
| Kontrak API | [`Application_Architecture/openapi.yaml`](Application_Architecture/openapi.yaml) | OpenAPI 3.1.0, 15 endpoint bisnis MVP + endpoint auth/health pendukung. |
| Arsitektur AI | [`Application_Architecture/ai/P13-AI-Architecture.md`](Application_Architecture/ai/P13-AI-Architecture.md) | Komponen AI, alur panggilan backend, RAG ringan, model, log. |
| Guardrail AI | [`Application_Architecture/ai/P13-AI-Guardrails.md`](Application_Architecture/ai/P13-AI-Guardrails.md) | Larangan skor oleh AI, precheck/postcheck, kuota, penafian, redaksi PII. |
| Skema log AI | [`Application_Architecture/ai/P13-AI-Log-Schema.md`](Application_Architecture/ai/P13-AI-Log-Schema.md) | Kolom log jawaban AI, metadata, umpan balik. |
| Diagram arsitektur AI | [`Application_Architecture/ai/diagrams/P13-AI-Architecture.png`](Application_Architecture/ai/diagrams/P13-AI-Architecture.png) · `.drawio` | Alur frontend → backend → guardrail → Gemini → log. |
| Application Cooperation | [`Application_Architecture/diagrams/fig4-2-app-cooperation-archimate.png`](Application_Architecture/diagrams/fig4-2-app-cooperation-archimate.png) | Pandangan kerja sama komponen aplikasi. |
| Komposit UI | [`Application_Architecture/diagrams/fig4-3-ui-composite.png`](Application_Architecture/diagrams/fig4-3-ui-composite.png) | Ringkasan rancangan antarmuka. |
| Wireframe & UX | [`Application_Architecture/ux/P13-Wireframe.md`](Application_Architecture/ux/P13-Wireframe.md) · [`P13-UX-Review.md`](Application_Architecture/ux/P13-UX-Review.md) · folder [`ux/wireframe/`](Application_Architecture/ux/wireframe/) | Wireframe low-fidelity, alur layar, review UX. |
| High-fidelity | folder [`ux/high-fidelity/`](Application_Architecture/ux/high-fidelity/) · [`P13-High-Fidelity.figcraft`](Application_Architecture/ux/P13-High-Fidelity.figcraft) | 65 PNG high-fidelity dan file sumber FigCraft. |

**Poin yang sering ditanya:** lima Must dipetakan ke layar data usaha → asesmen 31 kriteria lima aspek → skor/segmen/lima dimensi → rekomendasi tiga milestone → konsultasi AI + log → dashboard; AI hanya dipanggil dari backend; skor deterministik; kuota 10 pertanyaan/hari, burst 6/menit; JSON schema; sumber + penafian; log dan feedback.

## Kalau dosen bertanya

- **Mana ERD terbaru?** `Data_Architecture/diagrams/P16-ERD-Growpath.png` (23 tabel, 38 FK, 271 kolom; sumber `.drawio`).
- **Apakah ERD sama dengan database?** Ya; verifikasi 16 Des 2026: 23 tabel = 23, 38 FK = 38, 271 kolom. Rincian tiap atribut dan tipe data ada di panduan naskah P16 Bagian 8.
- **Mana kontrak API?** `Application_Architecture/openapi.yaml`.
- **Bagaimana AI dijaga?** Lihat `P13-AI-Guardrails.md` dan `P13-AI-Architecture.md`.
- **Mana UX?** `Application_Architecture/ux/`.

## Status jujur

ERD aktual dan DDL sudah sesuai database produksi; `numeric_value` sudah `numeric(18,2)`. Beberapa tabel fase 2 ada di skema tetapi belum dipakai. Autentikasi live masih local; Supabase Auth masuk roadmap gelombang 1.

## Sumber asli di repo

`02_Data/`, `03_Application/`, `08_Source/db/`; diagram tambahan dari `LAPORAN/report-assets/`.
