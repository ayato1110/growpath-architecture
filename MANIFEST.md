# Manifest Artefak Final Growpath P16

**Status:** final per 19 Desember 2026. Manifest ini menggantikan manifest P13 dan manifest 13 Desember 2026.

| Folder | Artefak final | Status |
|---|---|---|
| `00_Vision` | Visi v1.0, MoSCoW, dokumen sumber | Final P13; arsip historis terpelihara |
| `01_Business` | BMC, model bisnis v2, use case, user story, BPMN as-is/to-be | Final; model bisnis diperkuat, harga tetap asumsi pilot |
| `02_Data` | ERD P16 (`P16-ERD-Growpath.png/.drawio`), kamus data, 31 kriteria, seed | Final; 23 tabel, 38 FK, 271 kolom |
| `03_Application` | Struktur aplikasi, OpenAPI, arsitektur AI, guardrail, UX | Final |
| `04_Technology` | Deployment final (`icn1`), diagram, NFR, keamanan, TCO | Final; Sentry belum aktif |
| `05_Opportunities` | Roadmap dan rencana migrasi | Final; angka biaya/pendapatan sebagai skenario |
| `06_Governance` | ADR, charter, traceability, Change Request CR-001–CR-007, compliance | Final |
| `07_Evidence` | Bukti P13–P16, UAT final, backup/restore, status final P16 | Final; dokumen arsip diberi penanda historis |
| `08_Source` | Backend FastAPI, frontend Next.js, migrasi, seed, smoke test, docs | Final; 98 unit test lulus, 5 skip |
| `09_Pitch` | Deck final 10 slide dan naskah + panduan Q&A P16 | Final |
| `TOGAF-ADM` | Salinan artefak per fase ADM Prelim–H + Requirements Management | Final; navigasi dosen |
| `BUKTI-PENGUJIAN` | Paket bukti pengujian asli + ringkasan, QA, batas bukti, XLSX UAT | Final |

## Artefak yang paling sering diminta

| Kebutuhan | File |
|---|---|
| ERD terbaru | `02_Data/diagrams/P16-ERD-Growpath.png` / `.drawio` |
| Diagram deployment detail | `04_Technology/P15-Deployment-Diagram.png` |
| Penjelasan deployment | `04_Technology/P15-Deployment.md` |
| Model bisnis | `01_Business/P15-Business-Model.md` |
| Business Model Canvas | `01_Business/P13-Business-Model-Canvas.md` |
| Traceability | `06_Governance/P13-Traceability-Matrix.md` |
| Roadmap | `05_Opportunities/P15-Architecture-Roadmap.md` |
| UAT final | `07_Evidence/P15/UAT-RESULTS-FINAL-20261215.md` |
| TCO | `04_Technology/P15-TCO.md` |
| Deck final P16 | `09_Pitch/Growpath-P16-Demo-Day.pdf` / `.pptx` |
| Naskah dan panduan Q&A P16 | `09_Pitch/Naskah-Presentasi-dan-Panduan-QA-Growpath-P16.pdf` / `.docx` |
| Status final P16 | `07_Evidence/P16/FINAL-STATUS-20261219.md` |

## Catatan

- File sumber dosen tetap disimpan di `00_Vision/`.
- Artefak basi `erd-actual.png`, `render_erd_actual.py`, dan `P15-Dry-Run-Outline.md` sudah dihapus pada pembersihan 19 Desember 2026.
- Angka UAT 2 respons (AI 1,8/5; SUS 65,0) tetap diarsipkan di `07_Evidence/P15/UAT-RESULTS-20261213.md` sebagai baseline awal.
- Status Gate 3 dan feature freeze dinyatakan selesai setelah presentasi akhir direview dosen pengampu; tag v1.0 tidak dibuat di repositori ini.
