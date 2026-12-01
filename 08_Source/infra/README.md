# Infra

Folder ini disiapkan untuk konfigurasi deploy dan script operasional. Panduan staging ada di `../../04_Technology/P14-Staging-Deployment.md`; `render.yaml` disimpan sebagai riwayat rencana awal dan tidak dipakai deploy.

Struktur final ada di [`../../03_Application/P13-App-Structure.md`](../../03_Application/P13-App-Structure.md).

Aturan utama:

- Rahasia disimpan di dashboard Vercel dan Supabase, bukan di repo.
- `.env.example` hanya memuat nama variabel.
- Script operasional tidak boleh menulis data produksi tanpa persetujuan.
- Deployment mengikuti `04_Technology/` dan `P13-Hosting-Options.md`.

Implementasi dimulai P14: frontend dan backend Vercel Hobby (backend memakai Vercel Functions), database Supabase Seoul.
