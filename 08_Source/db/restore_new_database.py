"""Restore backup logis ke database PostgreSQL baru.

Dipakai untuk simulasi pemulihan P15: database staging dianggap hilang,
backup dipulihkan ke database baru, lalu jumlah baris dibandingkan.

Contoh:
    python db/restore_new_database.py --source C:/Temp/growpath-backup --keep

DATABASE_URL dibaca dari environment. Skrip membuat database baru, menjalankan
skema dari db/migrations, menyalin data dari backup, menjalankan verify_p14.sql,
lalu menghapus database baru kecuali --keep diberikan.
"""

from __future__ import annotations

import argparse
import json
import os
import time
from datetime import UTC, datetime
from pathlib import Path

import pglast
import psycopg
from psycopg import conninfo

ROOT = Path(__file__).resolve().parent
SCHEMA_FILES = (ROOT / "migrations" / "001_init.sql", ROOT / "migrations" / "002_p14.sql")
VERIFY_FILE = ROOT / "verify_p14.sql"


def quote(identifier: str) -> str:
    return '"' + identifier.replace('"', '""') + '"'


def database_url() -> str:
    value = os.getenv("DATABASE_URL", "")
    if not value:
        raise SystemExit("DATABASE_URL tidak ditemukan.")
    return value


def connection_for(url: str, database: str) -> str:
    params = conninfo.conninfo_to_dict(url)
    params["dbname"] = database
    return conninfo.make_conninfo(**params)


def run_sql_file(connection: psycopg.Connection, path: Path) -> None:
    statements = [item for item in pglast.split(path.read_text(encoding="utf-8")) if item.strip()]
    for index, statement in enumerate(statements, start=1):
        try:
            connection.execute(statement)
        except psycopg.Error as error:
            raise RuntimeError(f"Gagal {path.name} statement {index}: {error}") from error
    print(f"  OK {path.name}: {len(statements)} statement")


def ordered_tables(connection: psycopg.Connection, tables: list[str]) -> list[str]:
    rows = connection.execute(
        """
        SELECT child.relname AS child, parent.relname AS parent
        FROM pg_constraint c
        JOIN pg_class child ON child.oid = c.conrelid
        JOIN pg_class parent ON parent.oid = c.confrelid
        JOIN pg_namespace n ON n.oid = child.relnamespace
        WHERE c.contype = 'f'
          AND n.nspname = 'public'
          AND child.relname = ANY(%s)
          AND parent.relname = ANY(%s)
        """,
        (tables, tables),
    ).fetchall()
    dependencies = {table: set() for table in tables}
    for child, parent in rows:
        if child != parent:
            dependencies[child].add(parent)

    ordered: list[str] = []
    remaining = set(tables)
    while remaining:
        ready = sorted(table for table in remaining if not dependencies[table] & remaining)
        if not ready:
            raise RuntimeError("Siklus foreign key terdeteksi: " + ", ".join(sorted(remaining)))
        for table in ready:
            ordered.append(table)
            remaining.remove(table)
    return ordered


def identity_columns(connection: psycopg.Connection) -> list[tuple[str, str]]:
    return [
        (row[0], row[1])
        for row in connection.execute(
            """
            SELECT table_name, column_name
            FROM information_schema.columns
            WHERE table_schema = 'public' AND is_identity = 'YES'
            ORDER BY table_name, column_name
            """
        ).fetchall()
    ]


def drop_database(url: str, name: str) -> None:
    for attempt in range(5):
        try:
            with psycopg.connect(url, autocommit=True, connect_timeout=30) as admin:
                admin.execute(
                    """
                    SELECT pg_terminate_backend(pid)
                    FROM pg_stat_activity
                    WHERE datname = %s AND pid <> pg_backend_pid()
                    """,
                    (name,),
                )
                admin.execute(f"DROP DATABASE IF EXISTS {quote(name)} WITH (FORCE)")
            return
        except psycopg.errors.ObjectInUse:
            if attempt == 4:
                raise
            time.sleep(2)


def restore(source: Path, keep: bool, database: str | None) -> int:
    manifest = json.loads((source / "manifest.json").read_text(encoding="utf-8"))
    tables = [item["name"] for item in manifest["tables"]]
    url = database_url()
    target = database or f"growpath_restore_{datetime.now(UTC):%Y%m%d_%H%M%S}"
    if not target.replace("_", "").isalnum():
        raise SystemExit("Nama database hanya boleh memuat huruf, angka, dan garis bawah.")

    started = time.perf_counter()
    print(f"Target database: {target}")
    print(f"Waktu mulai: {datetime.now(UTC).isoformat()}")
    print(f"Tabel sumber: {len(tables)}")

    with psycopg.connect(url, autocommit=True, connect_timeout=30) as admin:
        admin.execute(f"CREATE DATABASE {quote(target)}")
    print("  OK database baru dibuat")

    target_url = connection_for(url, target)
    try:
        with psycopg.connect(target_url, autocommit=True, connect_timeout=30) as connection:
            for path in SCHEMA_FILES:
                run_sql_file(connection, path)

            identity = identity_columns(connection)
            for table, column in identity:
                connection.execute(
                    f"ALTER TABLE public.{quote(table)} ALTER COLUMN {quote(column)} SET GENERATED BY DEFAULT"
                )

            for table in tables:
                connection.execute(f"ALTER TABLE public.{quote(table)} DISABLE TRIGGER USER")

            for table in ordered_tables(connection, tables):
                data = source / f"{table}.copy"
                with (
                    connection.cursor() as cursor,
                    cursor.copy(f"COPY public.{quote(table)} FROM STDIN") as copy,
                    data.open("rb") as handle,
                ):
                    while chunk := handle.read(65536):
                        copy.write(chunk)

            for table, column in identity:
                connection.execute(
                    f"ALTER TABLE public.{quote(table)} ALTER COLUMN {quote(column)} SET GENERATED ALWAYS"
                )
                sequence = connection.execute(
                    "SELECT pg_get_serial_sequence(%s, %s)", (f"public.{quote(table)}", column)
                ).fetchone()[0]
                if sequence:
                    connection.execute(
                        f'SELECT setval(%s, COALESCE(MAX({quote(column)}), 1), MAX({quote(column)}) IS NOT NULL) FROM public.{quote(table)}',
                        (sequence,),
                    )

            for table in tables:
                connection.execute(f"ALTER TABLE public.{quote(table)} ENABLE TRIGGER USER")

            mismatches = []
            print("  Perbandingan jumlah baris:")
            for item in manifest["tables"]:
                table = item["name"]
                actual = connection.execute(
                    f"SELECT count(*) FROM public.{quote(table)}"
                ).fetchone()[0]
                expected = int(item["rows"])
                status = "OK" if actual == expected else "BEDA"
                if actual != expected:
                    mismatches.append(f"{table}: {expected} -> {actual}")
                print(f"    {status:4} {table:24} {actual:>6}")

            print("  Verifikasi skema dan seed:")
            run_sql_file(connection, VERIFY_FILE)
            report_count = connection.execute(
                "SELECT count(*) FROM public.v_assessment_report"
            ).fetchone()[0]
            print(f"  OK v_assessment_report: {report_count} baris")

            elapsed = time.perf_counter() - started
            print(f"Tabel berbeda: {len(mismatches)}")
            for item in mismatches:
                print(f"  - {item}")
            print(f"Durasi restore: {elapsed:.1f} detik")
            print(f"Waktu selesai: {datetime.now(UTC).isoformat()}")
            if elapsed > 900:
                print("PERINGATAN: melewati batas 15 menit.")
                return_code = 1
            else:
                return_code = 0 if not mismatches else 1
    finally:
        if not keep:
            drop_database(url, target)
            print("Database drill dihapus.")
        else:
            print(f"Database drill disimpan: {target}")
    return return_code


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--source", required=True, help="Folder backup berisi manifest.json dan file .copy")
    parser.add_argument("--keep", action="store_true", help="Jangan hapus database setelah verifikasi")
    parser.add_argument("--database", default=None, help="Nama database target")
    args = parser.parse_args()
    return restore(Path(args.source), args.keep, args.database)


if __name__ == "__main__":
    raise SystemExit(main())
