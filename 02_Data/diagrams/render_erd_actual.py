"""Render satu ERD aktual Growpath dari introspeksi database.

Jalankan dari root repo:
    python 02_Data/diagrams/render_erd_actual.py

Sumber koneksi: env DATABASE_URL, atau 08_Source/backend/.env.
Keluaran: 02_Data/diagrams/erd-actual.png
"""

from __future__ import annotations

import argparse
import math
import os
from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
import psycopg
from matplotlib.patches import FancyArrowPatch, FancyBboxPatch

ROOT = Path(__file__).resolve().parents[2]
DEFAULT_ENV = ROOT / "08_Source" / "backend" / ".env"
OUTPUT = Path(__file__).resolve().parent / "erd-actual.png"

GROUP = {
    "plan": "identitas",
    "tenant": "identitas",
    "user": "identitas",
    "umkm_profile": "identitas",
    "segment": "asesmen",
    "dimension": "asesmen",
    "criterion": "asesmen",
    "assessment": "asesmen",
    "assessment_answer": "asesmen",
    "dimension_score": "asesmen",
    "roadmap": "rekomendasi",
    "milestone": "rekomendasi",
    "progress_log": "rekomendasi",
    "knowledge_document": "ai",
    "knowledge_chunk": "ai",
    "consultation": "ai",
    "ai_answer_log": "ai",
    "audit_log": "tata-kelola",
    "notification": "tata-kelola",
    "subscription": "fase2",
    "invoice": "fase2",
    "mentor_session": "fase2",
    "report": "fase2",
}

GROUP_STYLE = {
    "identitas": ("#e4f3ec", "#087f5b"),
    "asesmen": ("#eef2fb", "#4c6ef5"),
    "rekomendasi": ("#fdf4e3", "#b7791f"),
    "ai": ("#f3ecfa", "#7048a8"),
    "tata-kelola": ("#f1f3f5", "#5c6770"),
    "fase2": ("#ffffff", "#adb5bd"),
}

GROUP_LABEL = {
    "identitas": "IDENTITAS & AKUN",
    "asesmen": "ASESMEN & SKOR",
    "rekomendasi": "REKOMENDASI",
    "ai": "AI & PENGETAHUAN",
    "tata-kelola": "TATA KELOLA",
    "fase2": "FASE 2 · BELUM DIPAKAI MVP",
}

# Lima kolom; urutan tabel dalam kolom mengikuti alur data.
COLUMNS = [
    ["plan", "tenant", "user", "umkm_profile", "audit_log", "notification"],
    ["segment", "dimension", "criterion", "assessment", "assessment_answer", "dimension_score"],
    ["roadmap", "milestone", "progress_log"],
    ["knowledge_document", "knowledge_chunk", "consultation", "ai_answer_log"],
    ["subscription", "invoice", "mentor_session", "report"],
]

TYPE = {
    "character varying": "varchar",
    "timestamp with time zone": "timestamptz",
    "double precision": "float8",
    "USER-DEFINED": "enum",
    "ARRAY": "array",
}


def connection_url() -> str:
    url = os.environ.get("DATABASE_URL")
    if url:
        return url
    for line in DEFAULT_ENV.read_text(encoding="utf-8").splitlines():
        if line.startswith("DATABASE_URL="):
            return line.split("=", 1)[1].strip().strip('"').strip("'")
    raise SystemExit("DATABASE_URL tidak ditemukan.")


def read_schema() -> tuple[list[dict], list[tuple]]:
    with psycopg.connect(connection_url(), connect_timeout=30) as conn:
        conn.read_only = True
        tables = [
            row[0]
            for row in conn.execute(
                "select tablename from pg_tables where schemaname='public' order by tablename"
            )
        ]
        columns = conn.execute(
            """
            select c.table_name, c.column_name, c.data_type, c.is_nullable, c.udt_name,
                   exists (
                     select 1
                     from information_schema.table_constraints tc
                     join information_schema.key_column_usage k
                       on tc.constraint_name = k.constraint_name
                      and tc.table_schema = k.table_schema
                     where tc.constraint_type = 'PRIMARY KEY'
                       and tc.table_schema = 'public'
                       and tc.table_name = c.table_name
                       and k.column_name = c.column_name
                   ) as is_pk
            from information_schema.columns c
            where c.table_schema = 'public'
            order by c.table_name, c.ordinal_position
            """
        ).fetchall()
        fks = conn.execute(
            """
            select tc.table_name, kcu.column_name, ccu.table_name, ccu.column_name
            from information_schema.table_constraints tc
            join information_schema.key_column_usage kcu
              on tc.constraint_name = kcu.constraint_name
             and tc.table_schema = kcu.table_schema
            join information_schema.constraint_column_usage ccu
              on ccu.constraint_name = tc.constraint_name
             and ccu.table_schema = tc.table_schema
            where tc.constraint_type = 'FOREIGN KEY' and tc.table_schema = 'public'
            order by tc.table_name, tc.constraint_name
            """
        ).fetchall()

    by_table: dict[str, list[dict]] = {}
    for table, name, data_type, nullable, udt, is_pk in columns:
        by_table.setdefault(table, []).append(
            {
                "name": name,
                "type": TYPE.get(data_type, data_type),
                "udt": udt,
                "nullable": nullable == "YES",
                "pk": is_pk,
            }
        )
    return [{"name": name, "columns": by_table[name]} for name in tables], fks


def box_height(table: dict) -> float:
    return 0.42 + 0.185 * len(table["columns"]) + 0.12


def layout(tables: list[dict]):
    col_width = 4.35
    gap_x = 0.9
    x0 = 0.7
    top = 1.65
    gap_y = 0.55
    boxes = {}
    for col_index, names in enumerate(COLUMNS):
        y = top
        for name in names:
            table = next(t for t in tables if t["name"] == name)
            height = box_height(table)
            boxes[name] = {
                "x": x0 + col_index * (col_width + gap_x),
                "y": y,
                "w": col_width,
                "h": height,
                "table": table,
            }
            y += height + gap_y
    return boxes


def anchor(box: dict, other: dict) -> tuple[float, float]:
    """Titik potong garis pusat-pusat dengan tepi kotak."""
    cx, cy = box["x"] + box["w"] / 2, box["y"] + box["h"] / 2
    ox, oy = other["x"] + other["w"] / 2, other["y"] + other["h"] / 2
    dx, dy = ox - cx, oy - cy
    if dx == 0 and dy == 0:
        return cx, cy
    scale_x = (box["w"] / 2) / abs(dx) if dx else float("inf")
    scale_y = (box["h"] / 2) / abs(dy) if dy else float("inf")
    scale = min(scale_x, scale_y)
    return cx + dx * scale, cy + dy * scale


def crow_foot(ax, tip: tuple[float, float], toward: tuple[float, float], color: str):
    tx, ty = tip
    ux, uy = toward
    length = ((ux - tx) ** 2 + (uy - ty) ** 2) ** 0.5 or 1
    ux, uy = (ux - tx) / length, (uy - ty) / length
    for angle in (-0.42, 0.0, 0.42):
        ca, sa = math.cos(angle), math.sin(angle)
        vx, vy = ux * ca - uy * sa, ux * sa + uy * ca
        ax.plot(
            [tx, tx + vx * 0.16],
            [ty, ty + vy * 0.16],
            color=color,
            linewidth=0.8,
            zorder=2,
            solid_capstyle="round",
        )


def one_tick(ax, point: tuple[float, float], toward: tuple[float, float], color: str):
    px, py = point
    ux, uy = toward
    length = ((ux - px) ** 2 + (uy - py) ** 2) ** 0.5 or 1
    ux, uy = (ux - px) / length, (uy - py) / length
    for sign in (-1, 1):
        ax.plot(
            [px + sign * uy * 0.12, px - sign * uy * 0.12],
            [py - sign * ux * 0.12, py + sign * ux * 0.12],
            color=color,
            linewidth=0.8,
            zorder=2,
        )


def render(tables: list[dict], fks: list[tuple], output: Path = OUTPUT):
    boxes = layout(tables)
    width = 0.7 + 5 * 4.35 + 4 * 0.9 + 0.7
    height = max(b["y"] + b["h"] for b in boxes.values()) + 1.7
    fig, ax = plt.subplots(figsize=(width, height), dpi=200)
    ax.set_xlim(0, width)
    ax.set_ylim(height, 0)
    ax.axis("off")
    fig.patch.set_facecolor("white")

    fk_columns = {(source, column) for source, column, _, _ in fks}

    # Relasi digambar lebih dulu, kotak tabel menutup bagian yang menyeberang.
    for source, _column, target, _target_column in fks:
        child = boxes[source]
        parent = boxes[target]
        child_anchor = anchor(child, parent)
        parent_anchor = anchor(parent, child)
        group = GROUP.get(source, "fase2")
        color = GROUP_STYLE[group][1]
        ax.add_patch(
            FancyArrowPatch(
                parent_anchor,
                child_anchor,
                arrowstyle="-",
                connectionstyle="arc3,rad=0.06",
                linewidth=0.7,
                color=color,
                alpha=0.55,
                zorder=1,
            )
        )
        crow_foot(ax, child_anchor, parent_anchor, color)
        one_tick(ax, parent_anchor, child_anchor, color)

    for name, box in boxes.items():
        table = box["table"]
        group = GROUP.get(name, "fase2")
        fill, stroke = GROUP_STYLE[group]
        dashed = group == "fase2"
        ax.add_patch(
            FancyBboxPatch(
                (box["x"], box["y"]),
                box["w"],
                box["h"],
                boxstyle="round,pad=0.02,rounding_size=0.08",
                linewidth=1.0,
                edgecolor=stroke,
                facecolor=fill,
                linestyle=(0, (3, 2)) if dashed else "solid",
                zorder=3,
            )
        )
        ax.text(
            box["x"] + 0.12,
            box["y"] + 0.25,
            name,
            fontsize=9.2,
            fontweight="bold",
            color="#16211b",
            va="center",
            zorder=4,
        )
        ax.text(
            box["x"] + box["w"] - 0.12,
            box["y"] + 0.25,
            f"{len(table['columns'])} kolom",
            fontsize=6.2,
            color="#6b756d",
            ha="right",
            va="center",
            zorder=4,
        )
        ax.plot(
            [box["x"], box["x"] + box["w"]],
            [box["y"] + 0.4, box["y"] + 0.4],
            color=stroke,
            linewidth=0.6,
            alpha=0.6,
            zorder=4,
        )
        for index, column in enumerate(table["columns"]):
            y = box["y"] + 0.55 + index * 0.185
            is_fk = (name, column["name"]) in fk_columns
            label = column["name"]
            ax.text(
                box["x"] + 0.14,
                y,
                label,
                fontsize=6.6,
                fontweight="bold" if column["pk"] else "normal",
                color="#16211b" if not dashed else "#5c6770",
                va="center",
                zorder=4,
            )
            ax.text(
                box["x"] + box["w"] - 0.72,
                y,
                column["type"] + ("?" if column["nullable"] and not column["pk"] else ""),
                fontsize=5.9,
                color="#7b857e",
                ha="right",
                va="center",
                style="italic",
                zorder=4,
            )
            badge = "PK" if column["pk"] else ("FK" if is_fk else "")
            if badge:
                ax.text(
                    box["x"] + box["w"] - 0.14,
                    y,
                    badge,
                    fontsize=5.4,
                    color=stroke,
                    ha="right",
                    va="center",
                    fontweight="bold",
                    zorder=5,
                )

    # Judul dan legenda.
    ax.text(0.7, 0.45, "ERD AKTUAL GROWPATH", fontsize=17, fontweight="bold", color="#16211b")
    ax.text(
        0.7,
        0.78,
        "23 tabel · PostgreSQL 17 (Supabase Seoul) · dibaca dari information_schema pada 13 Desember 2026",
        fontsize=8.6,
        color="#58645c",
    )
    ax.text(
        width - 0.7,
        0.45,
        "1 — N  ·  garis = foreign key  ·  ? = nullable",
        fontsize=7.2,
        color="#58645c",
        ha="right",
    )
    ax.text(
        width - 0.7,
        0.72,
        "Tabel garis putus-putus adalah skema fase 2 yang sudah ada di database, belum dipakai MVP.",
        fontsize=6.8,
        color="#7b857e",
        ha="right",
    )
    for index, key in enumerate(["identitas", "asesmen", "rekomendasi", "ai", "tata-kelola", "fase2"]):
        x = 0.7 + index * 3.1
        fill, stroke = GROUP_STYLE[key]
        ax.add_patch(
            FancyBboxPatch(
                (x, 1.02),
                0.28,
                0.12,
                boxstyle="round,pad=0.01,rounding_size=0.03",
                facecolor=fill,
                edgecolor=stroke,
                linewidth=0.8,
                zorder=4,
            )
        )
        ax.text(x + 0.36, 1.08, GROUP_LABEL[key], fontsize=6.4, color="#58645c", va="center")

    ax.text(
        0.7,
        height - 0.45,
        "Sumber skema: 08_Source/db/migrations/001_init.sql, 002_p14.sql, 003_p15_numeric_value.sql. "
        "Render ulang: python 02_Data/diagrams/render_erd_actual.py",
        fontsize=6.2,
        color="#8a938c",
    )
    fig.subplots_adjust(left=0, right=1, top=1, bottom=0)
    fig.savefig(output, dpi=200, facecolor="white", bbox_inches="tight", pad_inches=0.15)
    print(f"Wrote {output} ({output.stat().st_size // 1024} KB)")


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--out", default=str(OUTPUT))
    args = parser.parse_args()
    tables, fks = read_schema()
    render(tables, fks, Path(args.out))


if __name__ == "__main__":
    main()
