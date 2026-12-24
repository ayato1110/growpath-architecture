# Phase B — Business Architecture — Artefak

**Tujuan fase:** menjelaskan proses bisnis baseline (as-is) dan target (to-be), aktor, kapabilitas, use case, kebutuhan pengguna, dan model bisnis yang mendukungnya.

## Jawaban 30 detik

“Di Fase B kami memetakan proses pembinaan manual Rumah Setrika dalam BPMN as-is, lalu merancang BPMN to-be dua alur: asesmen 31 kriteria sampai skor/segmen/rekomendasi, dan konsultasi AI sampai log. Artefaknya BPMN as-is dan to-be, use case, user story, peta kapabilitas, dan model bisnis.”

## Artefak di folder ini

| Artefak | File | Kegunaan saat ditanya |
|---|---|---|
| BPMN as-is | [`diagrams/BPMN-AS-IS-Growpath.drawio`](diagrams/BPMN-AS-IS-Growpath.drawio) · [PNG](diagrams/fig3-3-as-is-bpmn.png) | Proses manual: formulir kertas, wawancara, validasi, gateway “Data lengkap?”, rekap spreadsheet, nilai manual, saran lisan. |
| BPMN to-be — Alur 1 | [`diagrams/bpmn-p01-asesmen-rekomendasi.png`](diagrams/bpmn-p01-asesmen-rekomendasi.png) | Asesmen → 31 kriteria → submit → skor deterministik + segmen → roadmap tiga milestone. |
| BPMN to-be — Alur 2 | [`diagrams/bpmn-p02-konsultasi-log.png`](diagrams/bpmn-p02-konsultasi-log.png) | Pertanyaan → precheck guardrail → AI narasi → postcheck → log & umpan balik. |
| Penjelasan BPMN target | [`bpmn-target.md`](bpmn-target.md) | Narasi proses, aktor, dan keputusan desain BPMN. |
| Diagram BPMN drawio | [`diagrams/bpmn-target.drawio`](diagrams/bpmn-target.drawio) | Sumber editabel BPMN to-be. |
| Use case | [`use-cases.md`](use-cases.md) · [PNG](diagrams/usecase-mvp.png) · [drawio](diagrams/usecase-mvp.drawio) | 9 use case UC-01–UC-09 MVP. |
| User story | [`P13-User-Stories.md`](P13-User-Stories.md) | 8 user story beserta acceptance criteria. |
| Model bisnis v2 | [`P15-Business-Model.md`](P15-Business-Model.md) | Pelanggan, pembayar, harga, unit economics, go-to-market, risiko. |
| Struktur organisasi | [`diagrams/fig3-1-org.png`](diagrams/fig3-1-org.png) | Aktor dan hubungan tim/mitra. |
| Peta kapabilitas | [`diagrams/fig3-2-capability.png`](diagrams/fig3-2-capability.png) | Kapabilitas bisnis Growpath. |
| Business Process Cooperation | [`diagrams/fig3-6-bpc-archimate.png`](diagrams/fig3-6-bpc-archimate.png) · [`diagrams/fig3-7-bpc-archimate.png`](diagrams/fig3-7-bpc-archimate.png) | Pandangan kerja sama proses dalam ArchiMate. |

## Kalau dosen bertanya

- **Apa beda BPMN as-is dan to-be?** As-is: pembinaan manual dengan formulir kertas, wawancara, validasi, rekap spreadsheet, nilai manual, dan saran lisan; gateway “Data lengkap?” mengembalikan proses ke wawancara bila belum lengkap. To-be: dua alur—(1) asesmen 31 kriteria sampai skor, segmen, dan tiga milestone; (2) konsultasi AI dengan guardrail, log, dan umpan balik.
- **Apa yang dihapus/diotomasi/tetap manusiawi?** Dihapus: rekap ulang spreadsheet & penilaian manual tanpa standar. Diotomasi: skor, segmen, milestone, log, aktivitas terakhir. Tetap manusiawi: keputusan usaha, validasi konteks, tindak lanjut di luar aplikasi.
- **Berapa use case dan user story?** 9 use case dan 8 user story.
- **Siapa aktor utama?** UMKM, Pendamping, dan Institusi pembina; sistem Growpath mengotomasi bagian berulang.
- **Hubungan ke fase lain?** Use case dan BPMN menjadi sumber kebutuhan ERD/tabel (Fase C Data), layar/API (Fase C Application), dan pengujian (Requirements Management).

## Status jujur

BPMN dan use case adalah artefak desain MVP. Fitur fase 2 (mentor, billing, WhatsApp API, mobile native, white-label, multi-tenant penuh, SAML, RAG penuh, analitik lanjutan) tidak digambar sebagai fitur berjalan. Bukan semua nama file diagram ada di repo asli; diagram ArchiMate/PNG as-is disalin dari `LAPORAN/report-assets/` dan `LAPORAN/BPMN-AS-IS-Growpath.drawio`.

## Sumber asli di repo

`01_Business/`; gambar pelengkap: `LAPORAN/report-assets/` dan `LAPORAN/BPMN-AS-IS-Growpath.drawio`.
