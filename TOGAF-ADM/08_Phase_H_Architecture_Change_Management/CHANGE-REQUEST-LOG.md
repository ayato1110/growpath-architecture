# Log Permintaan Perubahan

**Diperbarui:** 19 Desember 2026

| ID | Tanggal | Pemohon | Permintaan / pemicu | Dampak | Keputusan | Alasan | Pemutus |
|---|---|---|---|---|---|---|---|
| CR-001 | 18 Nov 2026 | Tim | Struktur repositori 00_Vision sampai 09_Pitch | Tidak mengubah fitur; struktur folder dan dokumen | Diterima | Memenuhi standar repository | Tim |
| CR-002 | 27 Nov 2026 | Tim | Render Free meminta kartu kredit | Hosting backend beralih ke Vercel Functions; deployment dan variabel lingkungan (D-049) | Diterima | Menjaga staging tetap hidup tanpa kartu kredit | CEO |
| CR-003 | 28 Nov 2026 | Tim | Kuota dan ketersediaan model DeepSeek | Provider AI beralih ke Gemini 3.5 Flash-Lite; ADR-001 revisi 2 (D-050) | Diterima | Model tersedia pada free tier dan cukup untuk UAT | CEO |
| CR-004 | 4 Des 2026 | Tim | Jadwal mitra berubah | UAT digeser dan memakai dua akun peserta (D-053) | Diterima | Menyesuaikan jadwal mitra | CEO |
| CR-005 | 13 Des 2026 | Tim | Temuan kritis UAT pada nilai rupiah dan validasi WhatsApp | `numeric_value` menjadi `numeric(18,2)`; validasi nomor WhatsApp (PR #100) | Diterima | Memperbaiki bug kritis temuan peserta UAT | CEO dan Database Architect |
| CR-006 | 13 Des 2026 | Tim | Jawaban AI rendah dan JSON tidak valid | Prompt `growpath-consult-v2`, `responseSchema` JSON, retry 429/5xx, burst 6 per menit (PR #104, #106, ADR-004) | Diterima | Meningkatkan kualitas jawaban AI tanpa melemahkan guardrail | CEO |
| CR-007 | 15 Des 2026 | Tim | Revisi tampilan dan kelengkapan bukti laporan akhir | Pembaruan diagram ArchiMate, BPMN as-is, tabel MoSCoW, Lampiran D, dan log perubahan tanpa mengubah fitur | Diterima | Menyelaraskan laporan dengan bukti akhir P16 | Tim |
