# Architecture Repository Growpath

Repositori arsitektur Kelompok 6, Kelas R001, proyek Growpath: platform advisory UMKM berbasis AI. Repositori ini mengikuti TOGAF ADM dari Preliminary sampai Fase H dan menjadi lampiran laporan akhir P16.

> **Navigasi artefak per fase TOGAF ADM:** lihat [`TOGAF-ADM/README.md`](TOGAF-ADM/README.md) — salinan artefak dikelompokkan per fase (Preliminary sampai Fase H + Requirements Management) untuk kebutuhan presentasi P16.

## Status 13 Desember 2026

| Area | Status | Bukti |
|---|---|---|
| P13 Gate 1 | Hijau | `06_Governance/P13-Gate-1-Checklist.md` |
| P14/P15 MVP | Ter-deploy | <https://growpath-staging.vercel.app>, <https://growpath-api.vercel.app> |
| Lima Must | Ada | Data usaha, asesmen 31 kriteria, rekomendasi, konsultasi AI, log, dashboard |
| ERD | Satu gambar aktual | `02_Data/diagrams/erd-actual.png` |
| Deployment | Satu diagram final | `04_Technology/P15-Deployment-Diagram.png` |
| Model bisnis | v2, siap diuji | `01_Business/P15-Business-Model.md` |
| UAT | Form 2 respons; laporan lengkap belum | `07_Evidence/P15/UAT-RESULTS-20261213.md` |
| SUS | 65,0 (target 68) | Form UAT |
| Nilai AI | 1,8/5 (target 4,0); uji ulang teknis 5/5 menjawab | `07_Evidence/P15/AI-QUALITY-RETEST-20261213.md` |
| Gate 3, feature freeze, v1.0 | Belum diklaim | `07_Evidence/P15/GATE-3-CHECKLIST.md` |

Jangan menyebut UAT, Gate 3, atau v1.0 selesai sebelum nilai peserta dan bukti laporan lengkap ada.

## Struktur

| Folder | Isi | Artefak kunci |
|---|---|---|
| `00_Vision` | Visi, MoSCoW, dokumen sumber | `P13-Vision-v1.0.md` |
| `01_Business` | BMC, model bisnis, use case, BPMN | `P15-Business-Model.md`, `P13-Business-Model-Canvas.md` |
| `02_Data` | ERD aktual, kamus data, 31 kriteria | `diagrams/erd-actual.png`, `erd-3nf.md`, `kamus-data-p13.md` |
| `03_Application` | Struktur aplikasi, API, AI, UX | `openapi.yaml`, `P13-App-Structure.md`, `ai/` |
| `04_Technology` | Deployment, NFR, keamanan, TCO | `P15-Deployment.md`, `P15-Deployment-Diagram.png`, `P15-TCO.md` |
| `05_Opportunities` | Roadmap dan migrasi | `P15-Architecture-Roadmap.md`, `P15-Data-Migration-Plan.md` |
| `06_Governance` | ADR, charter, traceability, change request | `ADR-001-tech-stack.md`, `P13-Traceability-Matrix.md` |
| `07_Evidence` | Bukti per tahap dan UAT | `P15/`, `P14/`, `P13-*` |
| `08_Source` | Kode, migrasi, seed, dokumentasi | `backend/`, `frontend/`, `db/` |
| `09_Pitch` | Materi P16 | menyusul |

## Tiga perbaikan dari catatan ASP

1. **ERD satu gambar.** `02_Data/diagrams/erd-actual.png` dibuat dari `information_schema` database produksi, bukan dari dokumen lama. Skrip render ulang ada di `02_Data/diagrams/render_erd_actual.py`.
2. **Deployment rinci.** `04_Technology/P15-Deployment.md` menjelaskan zona kepercayaan, frontend, backend, database, AI, backup, port, alur request, keamanan, dan risiko. Diagram final ada di `P15-Deployment-Diagram.png`.
3. **Model bisnis matang.** `01_Business/P15-Business-Model.md` memuat pembayar/pengguna, paket harga, unit economics, titik impas, go-to-market, moat, risiko, dan kriteria berhenti. Semua angka yang belum diuji ditandai asumsi.

## Menjalankan dan memverifikasi

- Kode dan perintah: `08_Source/README.md`.
- Deployment: `04_Technology/P15-Deployment.md`.
- UAT: `07_Evidence/P15/UAT-PLAN.md`, `UAT-RESULTS-20261213.md`.
- Backup/restore: `07_Evidence/P15/RESTORE-DRILL.md`, `BACKUP-RUN-20261205.txt`.

## Aturan

- Setiap artefak mencantumkan penyusun dan status bukti.
- Perubahan lingkup lewat `06_Governance/CHANGE-REQUEST-LOG.md`.
- Keputusan teknologi dicatat sebagai ADR.
- Jangan push langsung ke `main` atau `dev`; gunakan pull request.
- Jangan commit `.env` atau rahasia.

## Sumber

- `00_Vision/Skenario_Project ASP R001.pdf`
- `00_Vision/Progress Pertemuan 12 Kelompok 6 - Growpath.docx`
- `00_Vision/Ringkasan Proyek Growpath - Kelompok 6.docx`

> **Bukti pengujian P16:** lihat [`BUKTI-PENGUJIAN/README.md`](BUKTI-PENGUJIAN/README.md) — kumpulan file uji asli dan ringkasan untuk pertanyaan pengujian yang mendalam.
