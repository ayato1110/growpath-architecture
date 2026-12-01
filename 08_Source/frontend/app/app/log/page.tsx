import Link from "next/link";
import { redirect } from "next/navigation";

import { listConsultations } from "@/lib/api";
import { getSessionToken } from "@/lib/auth";
import { formatDateTime } from "@/lib/format";

export const dynamic = "force-dynamic";

const STATUS_LABEL: Record<string, string> = {
  pending: "Menunggu",
  processing: "Diproses",
  completed: "Selesai",
  failed: "Gagal",
};

function parseDate(value: string | undefined, endOfDay: boolean): Date | null {
  if (!value) return null;
  const date = new Date(`${value}T${endOfDay ? "23:59:59.999" : "00:00:00"}`);
  return Number.isNaN(date.getTime()) ? null : date;
}

export default async function LogPage({
  searchParams,
}: {
  searchParams: Promise<{ from?: string; to?: string }>;
}) {
  const { from, to } = await searchParams;
  const token = await getSessionToken();
  if (!token) redirect("/login");

  const consultations = await listConsultations(token);
  const fromDate = parseDate(from, false);
  const toDate = parseDate(to, true);
  const hasFilter = fromDate !== null || toDate !== null;
  const items = consultations.items.filter((item) => {
    const created = new Date(item.created_at).getTime();
    if (fromDate && created < fromDate.getTime()) return false;
    if (toDate && created > toDate.getTime()) return false;
    return true;
  });

  return (
    <div className="grid gap-6">
      <header>
        <p className="eyebrow">Log jawaban</p>
        <h1 className="h1 mt-2">Apa yang pernah saya tanyakan?</h1>
        <p className="muted mt-2 max-w-[60ch]">
          {hasFilter
            ? `${items.length} dari ${consultations.total} pertanyaan pada rentang tanggal ini.`
            : `${consultations.total} pertanyaan tersimpan. Setiap jawaban punya status dan sumber yang bisa diperiksa.`}
        </p>
      </header>

      <form
        method="get"
        className="sheet grid gap-4 p-5 sm:grid-cols-[1fr_1fr_auto] sm:items-end"
        aria-label="Filter tanggal log"
      >
        <div className="field">
          <label className="label" htmlFor="from">
            Dari tanggal
          </label>
          <input
            className="input"
            id="from"
            name="from"
            type="date"
            defaultValue={from ?? ""}
          />
        </div>
        <div className="field">
          <label className="label" htmlFor="to">
            Sampai tanggal
          </label>
          <input
            className="input"
            id="to"
            name="to"
            type="date"
            defaultValue={to ?? ""}
          />
        </div>
        <div className="flex flex-col gap-2 sm:flex-row">
          <button className="button-secondary" type="submit">
            Terapkan
          </button>
          <Link className="button-secondary" href="/app/log">
            Reset
          </Link>
        </div>
      </form>

      {items.length === 0 ? (
        <section className="sheet p-6 sm:p-8">
          <p className="eyebrow">
            {hasFilter ? "Tidak ada hasil" : "Belum ada pertanyaan"}
          </p>
          <h2 className="h2 mt-2">
            {hasFilter
              ? "Tidak ada pertanyaan pada rentang ini"
              : "Mulai dari satu pertanyaan"}
          </h2>
          <p className="muted mt-2 max-w-[55ch]">
            {hasFilter
              ? "Ubah tanggal atau reset filter untuk melihat semua pertanyaan."
              : "Tanyakan hal yang paling menghambat usaha Anda. Jawaban akan tersimpan di sini."}
          </p>
          <Link
            className="button-secondary mt-6 sm:w-auto"
            href={hasFilter ? "/app/log" : "/app/konsultasi"}
          >
            {hasFilter ? "Reset filter" : "Buka konsultasi"}
          </Link>
        </section>
      ) : (
        <div className="grid gap-3">
          {items.map((item) => (
            <Link
              key={item.id}
              className="sheet block p-5 sm:p-6"
              href={`/app/konsultasi/${item.id}`}
            >
              <div className="flex flex-wrap items-baseline justify-between gap-2">
                <p className="label">{STATUS_LABEL[item.status] ?? item.status}</p>
                <p className="hint">{formatDateTime(item.created_at)}</p>
              </div>
              <p className="mt-2 line-clamp-2">{item.question}</p>
              {item.feedback ? (
                <p className="hint mt-2">
                  Umpan balik:{" "}
                  {item.feedback === "helpful" ? "berguna" : "tidak berguna"}
                </p>
              ) : null}
            </Link>
          ))}
        </div>
      )}

      <div className="flex flex-wrap gap-3">
        <Link className="button-secondary sm:w-auto" href="/app/konsultasi">
          Tanya lagi
        </Link>
      </div>
    </div>
  );
}
