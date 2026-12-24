# Phase A — Architecture Vision — Artefak

**Tujuan fase:** merumuskan masalah, visi, nilai, KPI, pemangku kepentingan, model bisnis, dan lingkup MVP yang disepakati.

## Jawaban 30 detik

“Fase A menghasilkan visi Growpath, tiga KPI, prioritas MoSCoW lima Must, model bisnis B2G, serta bukti mitra Rumah Setrika. Semua dirangkum di Vision v1.0, MoSCoW, BMC, stakeholder grid, motivation viewpoint, dan surat konfirmasi mitra.”

## Artefak di folder ini

| Artefak | File | Kegunaan saat ditanya |
|---|---|---|
| Visi v1.0 | [`P13-Vision-v1.0.md`](P13-Vision-v1.0.md) | Problem, nilai, lingkup, tiga KPI, prinsip, dan batasan. |
| Prioritas MoSCoW | [`P13-MoSCoW-Backlog.md`](P13-MoSCoW-Backlog.md) | Lima Must dan fitur yang ditunda ke fase 2. |
| Business Model Canvas | [`P13-Business-Model-Canvas.md`](P13-Business-Model-Canvas.md) · [PNG](P13-Business-Model-Canvas.png) · [drawio](P13-Business-Model-Canvas.drawio) | Sembilan blok model bisnis B2G. |
| Stakeholder grid | [`diagrams/fig2-1-stakeholder-grid.png`](diagrams/fig2-1-stakeholder-grid.png) | Peta pengaruh–kepentingan pemangku kepentingan. |
| Motivation viewpoint | [`diagrams/fig2-2-motivation-archimate.png`](diagrams/fig2-2-motivation-archimate.png) | Rantai stakeholder → driver → goal → requirement (ArchiMate). |
| Konfirmasi mitra | [`P13-Partner-Confirmation.md`](P13-Partner-Confirmation.md) · [`PR14-01-Surat-Konfirmasi-Rumah-Setrika.pdf`](PR14-01-Surat-Konfirmasi-Rumah-Setrika.pdf) | Bukti mitra Rumah Setrika dan komitmen UAT. |
| Gate 1 checklist | [`P13-Gate-1-Checklist.md`](P13-Gate-1-Checklist.md) | Status Definition of Done Gate 1 Design Review (Hijau). |

## Kalau dosen bertanya

- **Apa masalah yang diselesaikan?** Data pembinaan UMKM tersebar, penilaian tidak konsisten, saran tidak tercatat, laporan manual; Growpath menyatukan alur profil → asesmen → skor → rekomendasi → konsultasi AI → log → dashboard.
- **Apa 3 KPI?** 70% asesmen selesai; median waktu <12 menit; 4 dari 5 pengguna paham langkah berikutnya. Status: belum terukur penuh; SUS 73,75 dan 10/10 kasus UAT jadi proksi.
- **Mengapa model bisnis B2G?** Institusi pembina membayar lisensi program; UMKM memakai layanan inti gratis; pendamping menjadi champion.
- **Apa lingkup MVP?** Lima Must: data usaha, konsultasi AI, rekomendasi, log jawaban AI, dashboard UMKM. Tidak ada Must keenam.
- **Apa bukti mitra?** Surat konfirmasi Rumah Setrika dan dokumen konfirmasi.

## Status jujur

Gate 1 **Hijau (23 November 2026)** untuk Definition of Done. Angka KPI manfaat belum diukur penuh; model bisnis dan harga masih usulan yang harus diuji di pilot.

## Sumber asli di repo

`00_Vision/`, `01_Business/P13-Business-Model-Canvas.md`, `01_Business/diagrams/`, `06_Governance/P13-Gate-1-Checklist.md`, `07_Evidence/P13-Partner-Confirmation.md`, `07_Evidence/P14-01/`. Diagram stakeholder dan motivation disalin dari `LAPORAN/report-assets/`.
