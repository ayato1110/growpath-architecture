# Phase H — Architecture Change Management — Artefak

**Tujuan fase:** mengelola perubahan arsitektur setelah implementasi berjalan: change request, keputusan, pemantauan, perbaikan, dan pelajaran untuk fase berikutnya.

## Jawaban 30 detik

“Fase H mengelola perubahan lewat change request dan ADR. Di repo ada CHANGE-REQUEST-LOG dan template, bukti kesiapan P16, serta bukti perbaikan region icn1. Di laporan akhir, CR-001–CR-007 tercatat lengkap, termasuk perubahan hosting ke Vercel Functions, provider AI ke Gemini 3.5 Flash-Lite, prompt v2, numeric(18,2), dan validasi WhatsApp.”

## Artefak di folder ini

| Artefak | File | Kegunaan saat ditanya |
|---|---|---|
| Change request log | [`CHANGE-REQUEST-LOG.md`](CHANGE-REQUEST-LOG.md) | Log perubahan CR-001–CR-007 yang tercatat di repo dan laporan akhir Bab 7.2. |
| Template CR | [`CHANGE-REQUEST-TEMPLATE.md`](CHANGE-REQUEST-TEMPLATE.md) | Format baku permintaan perubahan: pemicu, dampak, keputusan, pemilik. |
| Status final P16 | [`FINAL-STATUS-20261219.md`](FINAL-STATUS-20261219.md) | Status final 19 Des 2026: UAT final, ERD P16, Gate 3 & feature freeze selesai, artefak yang dibersihkan. |
| Kesiapan P16 (arsip) | [`READINESS-20261214.md`](READINESS-20261214.md) | Arsip snapshot kesiapan demo/app 14 Des. |
| Bukti perbaikan region | [`REGION-FIX-20261215.md`](REGION-FIX-20261215.md) | Masalah latency iad1 → perpindahan ke icn1 → hasil ukur setelah deploy. |

## Ringkasan perubahan yang sering ditanya (dari laporan Bab 7.2)

| CR | Perubahan | Alasan |
|---|---|---|
| CR-001 | Struktur repository 00–09 | Memenuhi standar repository |
| CR-002 | Backend pindah ke Vercel Functions | Render Free meminta kartu kredit |
| CR-003 | Provider AI ke Gemini 3.5 Flash-Lite | Kuota & ketersediaan DeepSeek |
| CR-004 | Jadwal UAT digeser, dua akun peserta | Jadwal mitra berubah |
| CR-005 | numeric(18,2) & validasi WhatsApp | Temuan kritis UAT 13 Des |
| CR-007 | Revisi tampilan & kelengkapan bukti laporan akhir | Kelengkapan bukti P16; fitur tidak berubah |
| CR-006 | Prompt v2, responseSchema, retry, burst 6/menit | Jawaban AI rendah/JSON tidak valid |
| CR-007 | Revisi tampilan & bukti laporan | Kelengkapan laporan akhir; fitur tidak berubah |

## Kalau dosen bertanya

- **Bagaimana perubahan arsitektur dikelola?** Lewat change request (CR) dan ADR; setiap keputusan penting dicatat pemicu, dampak, keputusan, dan pemilik.
- **Contoh perubahan nyata?** Hosting backend ke Vercel Functions (CR-002), provider AI ke Gemini 3.5 Flash-Lite (CR-003), prompt v2 + JSON schema + retry (CR-006), `numeric_value` menjadi numeric(18,2) lewat migrasi 003 (CR-005).
- **Apa bukti perbaikan operasional?** `REGION-FIX-20261215.md`: backend/frontend dipindah ke icn1, respons `/app` turun dari ~10 detik menjadi ~1 detik.
- **Apa yang belum ditutup?** Tag v1.0 tidak dibuat di repo, bukti observasi UAT formal lengkap tidak tercatat (task success rate formal tidak diklaim), video demo cadangan tidak diperlukan, Sentry belum aktif, dan auth live belum Supabase Auth.
- **Apa pelajaran utama?** Uji manusia harus direncanakan lebih awal; setiap perubahan provider/prompt dicatat sebagai CR; jangan mengejar fitur fase 2 sebelum MVP stabil.

## Status jujur

Gate 3 dan feature freeze dinyatakan selesai setelah presentasi akhir direview dosen pengampu (17 Desember 2026); tag v1.0 tidak dibuat di repo ini. Region fix sudah diverifikasi 15 Des 2026. Deck dan naskah final P16 tersedia di `09_Pitch/`.

## Sumber asli di repo

`06_Governance/CHANGE-REQUEST-LOG.md`, `06_Governance/CHANGE-REQUEST-TEMPLATE.md`, `06_Governance/ADR-001-tech-stack.md`, `06_Governance/ADR-002-application-structure.md`, `07_Evidence/P16/`.
