"""Impor profil UMKM anonim dari CSV ke database uji.

Skrip ini membuat satu user dan satu umkm_profile per baris. Gunakan database
uji atau database hasil restore, bukan database staging berisi data pengguna.

Contoh:
    python db/import_profiles.py contoh.csv --create-tenant --dry-run
    python db/import_profiles.py contoh.csv --create-tenant --tenant-slug impor-p15

DATABASE_URL dibaca dari environment.
"""

from __future__ import annotations

import argparse
import csv
import os
import re
import sys
from pathlib import Path
from uuid import uuid4

import psycopg

HEADER = [
    "business_name",
    "owner_name",
    "gender",
    "age",
    "whatsapp",
    "email",
    "address",
    "sector",
    "established_year",
    "operation_months",
    "business_description",
]
REQUIRED = (
    "business_name",
    "owner_name",
    "sector",
    "established_year",
    "operation_months",
)
SECTORS = {
    "kuliner",
    "fashion",
    "kriya",
    "pertanian",
    "perdagangan",
    "jasa",
    "teknologi",
    "kesehatan",
    "pendidikan",
    "lainnya",
}
GENDERS = {"male", "female", "undisclosed"}
EMAIL_RE = re.compile(r"^[^@\s]+@[^@\s]+\.[^@\s]+$")
WHATSAPP_RE = re.compile(r"^(?:\+62|0)8\d{8,13}$")
TENANT_SLUG_RE = re.compile(r"^[a-z0-9][a-z0-9-]{2,79}$")


def database_url() -> str:
    value = os.getenv("DATABASE_URL", "")
    if not value:
        raise SystemExit("DATABASE_URL tidak ditemukan.")
    return value


def read_rows(path: Path) -> list[dict[str, str]]:
    with path.open(encoding="utf-8-sig", newline="") as handle:
        reader = csv.DictReader(handle)
        if reader.fieldnames != HEADER:
            raise SystemExit(
                "Header CSV tidak sesuai. Header yang diminta: " + ", ".join(HEADER)
            )
        return list(reader)


def parse_int(value: str, label: str, minimum: int, maximum: int | None = None) -> int | None:
    text = value.strip()
    if text == "":
        return None
    try:
        number = int(text)
    except ValueError:
        raise ValueError(f"{label} harus angka.") from None
    if number < minimum or (maximum is not None and number > maximum):
        if maximum is None:
            raise ValueError(f"{label} minimal {minimum}.")
        raise ValueError(f"{label} harus di antara {minimum} dan {maximum}.")
    return number


def validate_row(row: dict[str, str], index: int, allow_contact: bool) -> dict[str, object]:
    cleaned = {key: (row.get(key) or "").strip() for key in HEADER}
    missing = [key for key in REQUIRED if cleaned[key] == ""]
    if missing:
        raise ValueError("Kolom wajib kosong: " + ", ".join(missing))

    if cleaned["sector"] not in SECTORS:
        raise ValueError("Sektor tidak dikenal: " + cleaned["sector"])
    if cleaned["gender"] and cleaned["gender"] not in GENDERS:
        raise ValueError("Gender harus male, female, undisclosed, atau kosong.")

    age = parse_int(cleaned["age"], "age", 15, 100)
    year = parse_int(cleaned["established_year"], "established_year", 1900, 2100)
    months = parse_int(cleaned["operation_months"], "operation_months", 0)
    assert year is not None and months is not None

    if cleaned["whatsapp"] and not WHATSAPP_RE.match(cleaned["whatsapp"]):
        raise ValueError("Nomor WhatsApp tidak valid.")
    if cleaned["email"] and not EMAIL_RE.match(cleaned["email"]):
        raise ValueError("Email tidak valid.")
    if not allow_contact and (cleaned["whatsapp"] or cleaned["email"]):
        raise ValueError(
            "Kontak harus kosong untuk impor anonim. Pakai --allow-contact bila sudah ada izin."
        )

    return {
        "row": index,
        "business_name": cleaned["business_name"],
        "owner_name": cleaned["owner_name"],
        "gender": cleaned["gender"] or None,
        "age": age,
        "whatsapp": cleaned["whatsapp"] or None,
        "email": cleaned["email"] or None,
        "address": cleaned["address"] or None,
        "sector": cleaned["sector"],
        "established_year": year,
        "operation_months": months,
        "business_description": cleaned["business_description"] or None,
    }


def completeness(profile: dict[str, object]) -> float:
    fields = (
        "business_name",
        "owner_name",
        "gender",
        "age",
        "whatsapp",
        "email",
        "address",
        "sector",
        "established_year",
        "operation_months",
    )
    filled = sum(1 for field in fields if profile.get(field) not in (None, ""))
    return round(filled * 10.0, 2)


def import_rows(
    connection: psycopg.Connection,
    rows: list[dict[str, object]],
    tenant_id,
    dry_run: bool,
) -> int:
    with connection.transaction():
        for profile in rows:
            user_id = uuid4()
            email = f"impor-{user_id.hex[:12]}@anon.invalid"
            connection.execute(
                """
                INSERT INTO "user" (id, tenant_id, email, full_name, role, status)
                VALUES (%s, %s, %s, %s, 'umkm', 'active')
                """,
                (user_id, tenant_id, email, profile["owner_name"]),
            )
            connection.execute(
                """
                INSERT INTO umkm_profile (
                  user_id, tenant_id, business_name, owner_name, gender, age,
                  whatsapp, email, address, sector, established_year,
                  operation_months, business_description, completeness_pct
                ) VALUES (
                  %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s
                )
                """,
                (
                    user_id,
                    tenant_id,
                    profile["business_name"],
                    profile["owner_name"],
                    profile["gender"],
                    profile["age"],
                    profile["whatsapp"],
                    profile["email"],
                    profile["address"],
                    profile["sector"],
                    profile["established_year"],
                    profile["operation_months"],
                    profile["business_description"],
                    completeness(profile),
                ),
            )
        if dry_run:
            raise _DryRun
    return len(rows)


class _DryRun(Exception):
    pass


def ensure_tenant(
    connection: psycopg.Connection,
    tenant_id: str | None,
    create_tenant: bool,
    slug: str | None,
) -> object:
    if tenant_id:
        row = connection.execute(
            "SELECT id FROM tenant WHERE id = %s", (tenant_id,)
        ).fetchone()
        if row is None:
            raise SystemExit("Tenant tidak ditemukan: " + tenant_id)
        return row[0]
    if not create_tenant:
        raise SystemExit("Isi --tenant-id atau --create-tenant.")
    target_slug = slug or f"impor-p15-{uuid4().hex[:8]}"
    if not TENANT_SLUG_RE.match(target_slug):
        raise SystemExit("Slug tenant tidak valid.")
    return connection.execute(
        """
        INSERT INTO tenant (name, slug, type, status)
        VALUES (%s, %s, 'partner', 'active')
        RETURNING id
        """,
        ("Impor Anonim P15", target_slug),
    ).fetchone()[0]


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("csv_file", type=Path)
    parser.add_argument("--tenant-id", default=None)
    parser.add_argument("--create-tenant", action="store_true")
    parser.add_argument("--tenant-slug", default=None)
    parser.add_argument("--allow-contact", action="store_true")
    parser.add_argument("--dry-run", action="store_true")
    args = parser.parse_args()

    raw_rows = read_rows(args.csv_file)
    if not raw_rows:
        raise SystemExit("CSV kosong.")

    validated = []
    errors = []
    seen = set()
    for index, row in enumerate(raw_rows, start=2):
        try:
            profile = validate_row(row, index, args.allow_contact)
        except ValueError as error:
            errors.append(f"baris {index}: {error}")
            continue
        key = (str(profile["business_name"]).casefold(), str(profile["owner_name"]).casefold())
        if key in seen:
            errors.append(f"baris {index}: nama usaha dan pemilik duplikat")
            continue
        seen.add(key)
        validated.append(profile)

    if errors:
        print("Validasi gagal:", file=sys.stderr)
        for error in errors:
            print("  - " + error, file=sys.stderr)
        return 1

    with psycopg.connect(database_url(), connect_timeout=20) as connection:
        tenant_id = ensure_tenant(
            connection, args.tenant_id, args.create_tenant, args.tenant_slug
        )
        print(f"Tenant: {tenant_id}")
        print(f"Baris valid: {len(validated)}")
        try:
            count = import_rows(connection, validated, tenant_id, args.dry_run)
        except _DryRun:
            connection.rollback()
            print(f"Dry-run: {len(validated)} baris akan diimpor, transaksi di-rollback.")
            return 0
        if args.dry_run:
            connection.rollback()
            print("Dry-run: tidak ada perubahan.")
            return 0
        connection.commit()
        print(f"Berhasil impor: {count} profil.")
        print("Rollback: hapus tenant impor atau pulihkan dari backup.")
        return 0


if __name__ == "__main__":
    raise SystemExit(main())
