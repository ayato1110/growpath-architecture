# TOGAF ADM — Artefak per Fase (Growpath P16)

Folder ini adalah **kumpulan artefak Growpath yang disusun per fase TOGAF ADM**. Tujuannya satu: kalau dosen bertanya “artefak Fase X apa?” atau “mana buktinya?”, kita bisa langsung membuka folder fase dan menunjukkan file aslinya, bukan hanya menunjuk laporan.

> **Branch:** `docs/p16-togaf-adm-phase-artifacts`  
> **Basis:** `main` per 16 Desember 2026. Folder asli `00_Vision` sampai `09_Pitch` tidak diubah; folder `TOGAF-ADM/` ini adalah salinan kerja per fase agar mudah dinavigasi saat presentasi.

## Cara pakai saat dosen bertanya

1. Dengar nama fasenya: Preliminary, A, B, C, D, E, F, G, H, atau Requirements Management.
2. Buka folder fase yang sesuai.
3. Baca `README.md` di folder itu: ada **jawaban 30 detik**, **daftar artefak**, dan **status bukti**.
4. Klik file artefaknya. File `.md` bisa dibaca langsung di GitHub; gambar `.png` bisa diklik; `.drawio` bisa diunduh/dibuka di draw.io.
5. Kalau dosen minta konteks laporan, sebutkan babnya (lihat tabel di bawah), lalu tunjukkan halaman laporan yang sesuai.

## Peta folder per fase

| Fase TOGAF | Folder | Artefak kunci | Bab laporan |
|---|---|---|---|
| Preliminary | [`00_Preliminary`](00_Preliminary/README.md) | Tim Charter, notulen, RACI, Definition of Done | Bab 1 |
| A — Architecture Vision | [`01_Phase_A_Architecture_Vision`](01_Phase_A_Architecture_Vision/README.md) | Visi v1.0, MoSCoW, BMC, stakeholder & motivation, konfirmasi mitra | Bab 2 |
| B — Business Architecture | [`02_Phase_B_Business_Architecture`](02_Phase_B_Business_Architecture/README.md) | BPMN as-is & to-be, use case, user story, model bisnis, peta kapabilitas | Bab 3 |
| C — Information Systems Architecture | [`03_Phase_C_Information_Systems_Architecture`](03_Phase_C_Information_Systems_Architecture/README.md) | ERD aktual, kamus data, 31 kriteria, DDL/seed; Application Cooperation, OpenAPI, AI, UX | Bab 4 |
| D — Technology Architecture | [`04_Phase_D_Technology_Architecture`](04_Phase_D_Technology_Architecture/README.md) | Deployment final, diagram deployment, NFR, keamanan, TCO, topologi, bukti region icn1 | Bab 5 |
| E — Opportunities & Solutions | [`05_Phase_E_Opportunities_and_Solutions`](05_Phase_E_Opportunities_and_Solutions/README.md) | Gap analysis G-01–G-06, arsitektur transisi | Bab 6 |
| F — Migration Planning | [`06_Phase_F_Migration_Planning`](06_Phase_F_Migration_Planning/README.md) | Rencana migrasi data, contoh impor anonim, roadmap implementasi | Bab 6 |
| G — Implementation Governance | [`07_Phase_G_Implementation_Governance`](07_Phase_G_Implementation_Governance/README.md) | ADR, compliance, Gate 3 checklist, seluruh bukti P15 | Bab 7 & 8 |
| H — Architecture Change Management | [`08_Phase_H_Architecture_Change_Management`](08_Phase_H_Architecture_Change_Management/README.md) | Change request log, kesiapan P16, bukti perbaikan region | Bab 7 & 8 |
| Requirements Management | [`09_Requirements_Management`](09_Requirements_Management/README.md) | Traceability matrix, use case, user story, cross-review, UAT plan & form | Bab 3, 6 |

## Kalau hanya punya 60 detik

1. **Bilang:** “Artefak kami dikelompokkan per fase TOGAF di folder `TOGAF-ADM/`; tiap folder berisi file asli dan README yang menjelaskan statusnya.”
2. **Buka** folder fase yang ditanya, lalu tunjukkan **1 file utama**:
   - Business → `02_Phase_B.../diagrams/BPMN-AS-IS-Growpath.drawio` atau `bpmn-p01-asesmen-rekomendasi.png`
   - Data → `03_Phase_C.../Data_Architecture/diagrams/erd-actual.png`
   - Application → `03_Phase_C.../Application_Architecture/ai/P13-AI-Architecture.md`
   - Technology → `04_Phase_D.../P15-Deployment-Diagram.png`
   - E/F → `05_Phase_E.../GAP-ANALYSIS.md`, `06_Phase_F.../P15-Data-Migration-Plan.md`
   - G/H → `07_Phase_G.../COMPLIANCE.md`, `08_Phase_H.../CHANGE-REQUEST-LOG.md`
3. **Tutup dengan status jujur:** Gate 1 Hijau; lima Must sudah live; UAT awal 13 Des 2 respons lalu penilaian ulang 15 Des 6 respons dengan AI 4,7/5 dan SUS 73,75; **Gate 3, feature freeze, dan tag v1.0 belum diklaim** karena bukti observasi UAT lengkap belum terkumpul.

## Catatan status per 16 Desember 2026

- **Bukan semua artefak di folder ini sudah “lulus gate”.** Setiap README fase memisahkan artefak yang ada dari status bukti.
- **File `.md` di folder fase adalah salinan.** Sumber asli tetap di folder `00_Vision`–`09_Requirements` di root repo; jalur sumber dicantumkan di README fase.
- **File `LAPORAN/` dan gambar laporan** ditambahkan ke folder fase sebagai diagram pendukung (mis. BPMN as-is, ArchiMate motivation, network topology); diagram yang sudah ada di repo tetap dipertahankan.
- **Jangan menampilkan `.env`, kata sandi, atau token** saat presentasi. File rahasia tidak disalin ke folder ini.
- **Kalau ditanya angka terbaru UAT:** rujuk laporan akhir Bab 6.4 dan panduan P16; folder `07_Phase_G.../Bukti-P15/UAT-RESULTS-20261213.md` adalah arsip respons awal 13 Desember (2 respons), bukan angka penilaian ulang 15 Desember.
- **Laporan akhir** tetap ada di `LAPORAN/LaporanAkhir_R001_Growpath.pdf` (di luar folder `TOGAF-ADM/`).

## Bukti pengujian mendalam

Kalau dosen bertanya detail pengujian (unit test, smoke test, UAT/SUS, kualitas AI, RLS, trigger, backup/restore, impor anonim, performa), buka paket khusus:

- [`../BUKTI-PENGUJIAN/README.md`](../BUKTI-PENGUJIAN/README.md) — indeks file uji asli + ringkasan.
- `../BUKTI-PENGUJIAN/Bank-Bukti-Pengujian-Growpath-P16.pdf` — ringkasan 7 halaman siap tunjuk.
- `../BUKTI-PENGUJIAN/01_QA-Pengujian-Mendalam.md` — tanya-jawab dosen.
- `../BUKTI-PENGUJIAN/02_Batas-Bukti-dan-Yang-Belum-Diuji.md` — batas klaim.

## Aturan navigasi cepat

- **Mau bukti visual?** Cari folder `diagrams/` di tiap fase.
- **Mau dokumen keputusan?** Cari `ADR-001`, `ADR-002`, `CHANGE-REQUEST-LOG.md`, `COMPLIANCE.md`.
- **Mau bukti UAT/backup?** Buka `07_Phase_G_Implementation_Governance/Bukti-P15/`.
- **Mau data/ERD?** Buka `03_Phase_C_Information_Systems_Architecture/Data_Architecture/`.
