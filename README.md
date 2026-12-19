# Architecture Repository Growpath

Repositori arsitektur Kelompok 6, Kelas R001, proyek **Growpath**: platform advisory UMKM berbasis AI. Repositori ini memuat artefak TOGAF ADM dari Preliminary sampai Fase H, kode prototipe, bukti pengujian, serta materi presentasi P16.

## Status final — 19 Desember 2026

| Area | Status final | Bukti |
|---|---|---|
| P13 Gate 1 | Hijau | `06_Governance/P13-Gate-1-Checklist.md` |
| P14/P15/P16 MVP | Ter-deploy dan live | <https://growpath-staging.vercel.app>, <https://growpath-api.vercel.app> |
| Lima Must | Selesai dan berjalan | Data usaha, asesmen 31 kriteria, rekomendasi, konsultasi AI + log, dashboard |
| ERD terbaru | ERD logis P16 | `02_Data/diagrams/P16-ERD-Growpath.png` (editable: `.drawio`) |
| Deployment final | Region `icn1` (Seoul) | `04_Technology/P15-Deployment.md`, `P15-Deployment-Diagram.png` |
| UAT final | 6 respons; 10/10 kasus dinyatakan lulus peserta | `07_Evidence/P15/UAT-RESULTS-FINAL-20261215.md` |
| Nilai AI | 1,8/5 (awal) → **4,7/5** (penilaian ulang) | `07_Evidence/P15/UAT-RESULTS-FINAL-20261215.md` |
| SUS | 65,0 (awal) → **73,75** (revisi) | `07_Evidence/P15/UAT-RESULTS-FINAL-20261215.md` |
| Gate 3 dan feature freeze | **Selesai** setelah presentasi akhir direview dosen pengampu (17 Des 2026) | `07_Evidence/P16/FINAL-STATUS-20261219.md` |
| Materi P16 | Deck final 10 slide, naskah, dan panduan Q&A | `09_Pitch/` |
| Repository final | Dirapikan 19 Des 2026 | Dokumen ini, `MANIFEST.md`, `07_Evidence/P16/FINAL-STATUS-20261219.md` |

Tag `v1.0` tidak dibuat di repositori ini; status gate dan feature freeze dicatat selesai dalam laporan dan `07_Evidence/P16/FINAL-STATUS-20261219.md`.

## Navigasi cepat

| Kebutuhan | Lokasi |
|---|---|
| Artefak per fase TOGAF ADM | [`TOGAF-ADM/README.md`](TOGAF-ADM/README.md) |
| Bukti pengujian (unit, smoke, UAT, SUS, AI, DB, backup) | [`BUKTI-PENGUJIAN/README.md`](BUKTI-PENGUJIAN/README.md) |
| Status final P16 | `07_Evidence/P16/FINAL-STATUS-20261219.md` |
| ERD terbaru | `02_Data/diagrams/P16-ERD-Growpath.png`, `.drawio` |
| Deployment final | `04_Technology/P15-Deployment.md`, `P15-Deployment-Diagram.png` |
| Model bisnis | `01_Business/P15-Business-Model.md`, `P13-Business-Model-Canvas.md` |
| Roadmap dan migrasi | `05_Opportunities/P15-Architecture-Roadmap.md`, `P15-Data-Migration-Plan.md` |
| Traceability | `06_Governance/P13-Traceability-Matrix.md` |
| TCO | `04_Technology/P15-TCO.md` |
| Deck final P16 | `09_Pitch/Growpath-P16-Demo-Day.pdf`, `.pptx` |
| Naskah & panduan Q&A P16 | `09_Pitch/Naskah-Presentasi-dan-Panduan-QA-Growpath-P16.pdf`, `.docx` |

## Struktur repositori

| Folder | Isi |
|---|---|
| `00_Vision` | Visi, MoSCoW, dokumen sumber |
| `01_Business` | BMC, model bisnis, use case, BPMN |
| `02_Data` | ERD P16, kamus data, 31 kriteria, seed |
| `03_Application` | Struktur aplikasi, API, arsitektur AI, UX |
| `04_Technology` | Deployment, NFR, keamanan, TCO |
| `05_Opportunities` | Roadmap dan rencana migrasi |
| `06_Governance` | ADR, charter, traceability, log perubahan, compliance |
| `07_Evidence` | Bukti P13–P16; status final dan arsip historis |
| `08_Source` | Backend FastAPI, frontend Next.js, migrasi, seed, smoke test, docs |
| `09_Pitch` | Deck demo day final dan naskah presentasi P16 |
| `TOGAF-ADM` | Salinan artefak disusun per fase ADM + README navigasi |
| `BUKTI-PENGUJIAN` | Paket bukti pengujian dan ringkasan QA |

## Pembersihan 19 Desember 2026

- Menambahkan artefak final P16 yang sebelumnya belum masuk: ERD `P16-ERD-Growpath`, deck `Growpath-P16-Demo-Day`, dan naskah `Naskah-Presentasi-dan-Panduan-QA-Growpath-P16`.
- Menghapus artefak basi: `02_Data/diagrams/erd-actual.png`, `02_Data/diagrams/render_erd_actual.py`, dan `09_Pitch/P15-Dry-Run-Outline.md`. Semua rujukan diarahkan ke ERD P16 dan materi P16 final.
- Memperbarui status README, manifest, indeks bukti, dan dokumen yang masih menyebut UAT lama; angka awal 13 Desember tetap diarsipkan di `07_Evidence/P15/UAT-RESULTS-20261213.md`.
- Dokumen rencana/templat P15 yang sudah dilaksanakan diberi penanda **arsip historis** agar tidak terbaca sebagai status terkini.

## Aturan repositori

- Setiap perubahan melewati branch dan pull request; jangan push langsung ke `main` atau `dev`.
- Jangan commit `.env`, token, password, connection string, atau data pribadi.
- Skor Growpath deterministik; AI hanya memberi narasi dengan guardrail, sumber, dan log.
- Bukti rencana dan bukti pelaksanaan dibedakan; angka UAT dan pengujian harus merujuk sumbernya.
