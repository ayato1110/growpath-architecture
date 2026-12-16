# A · Unit Test Backend dan Pengecekan Statis

**Dijalankan ulang:** 16 Desember 2026.

## Hasil

| Pemeriksaan | Perintah | Hasil | File |
|---|---|---|---|
| Unit test backend | `python -m pytest -v -rs` (di `08_Source/backend`) | **98 passed, 5 skipped**, 103 item, 0 gagal | `pytest-output.txt` |
| Lint backend | `python -m ruff check app tests` | All checks passed | `ruff-output.txt` |
| Lint frontend | `npm run lint` | Bersih | `frontend-checks.txt` |
| Typecheck frontend | `npx tsc --noEmit` | Exit 0 | `frontend-checks.txt` |
| Build frontend | `npm run build` | Sukses | `frontend-checks.txt` |

## 5 tes yang di-skip

Semua berasal dari `test_roles_matrix.py`: pasangan peran yang sama (mis. `umkm` diuji terhadap `umkm`) dilewati karena sudah dicakup `test_require_role_allows_same_role`. Bukan kegagalan.

## Isi folder

- 13 file `test_*.py`, `conftest.py`, `pytest.ini` — salinan dari `08_Source/backend/tests/`.
- `pytest-output.txt` — log verbose lengkap (103 item).
- `ruff-output.txt`, `frontend-checks.txt` — hasil pengecekan statis.

## Catatan

Unit test memakai fungsi murni, `TestClient`, dan sesi tiruan untuk transaksi. Bukti terhadap database nyata ada di folder `B`, `D`, `E`, dan `F`.

Nilai akun di `conftest.py` adalah fixture uji lokal (bukan kredensial akun demo atau produksi).
