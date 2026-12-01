import Link from "next/link";
import { redirect } from "next/navigation";

import { BottomNav } from "@/components/app/bottom-nav";
import { SideNav } from "@/components/app/side-nav";
import { getSession } from "@/lib/auth";

export const dynamic = "force-dynamic";
export const maxDuration = 60;

export default async function AppLayout({
  children,
}: Readonly<{ children: React.ReactNode }>) {
  const session = await getSession();

  if (session.status === "unauthenticated") redirect("/login");

  if (session.status === "unavailable") {
    return (
      <main className="flex min-h-dvh items-start justify-center px-5 py-8 sm:items-center sm:px-6 sm:py-12">
        <div className="sheet w-full max-w-[720px] p-6 sm:p-8">
          <p className="eyebrow">Sesi</p>
          <h1 className="h1 mt-2">Sesi tidak dapat diperiksa</h1>
          <p className="muted mt-2">
            Server tidak merespons. Sesi Anda tidak dihapus. Coba lagi setelah
            backend berjalan.
          </p>
          <a className="button-secondary mt-6" href="/app">
            Coba lagi
          </a>
        </div>
      </main>
    );
  }

  return (
    <div className="min-h-dvh sm:flex">
      <aside className="hidden border-r border-[var(--border)] bg-[var(--surface)] p-5 lg:sticky lg:top-0 lg:flex lg:h-dvh lg:w-[228px] lg:flex-col lg:self-start lg:overflow-y-auto">
        <Link className="brand px-3" href="/app">
          Growpath
        </Link>
        <SideNav />
        <form action="/api/logout" method="post" className="mt-auto pt-8">
          <button className="button-secondary w-full" type="submit">
            Keluar
          </button>
        </form>
      </aside>

      <div className="min-w-0 flex-1">
        <header className="flex h-12 items-center justify-between border-b border-[var(--border)] bg-[var(--surface)] px-5 lg:hidden">
          <Link className="brand flex min-h-[44px] items-center" href="/app">
            Growpath
          </Link>
          <form action="/api/logout" method="post">
            <button
              className="flex min-h-[44px] items-center px-2 text-[var(--muted)]"
              type="submit"
            >
              Keluar
            </button>
          </form>
        </header>
        <main className="mx-auto w-full max-w-[1120px] px-5 pb-24 pt-8 sm:px-8 lg:pb-10 lg:pt-10">
          {children}
        </main>
      </div>

      <BottomNav />
    </div>
  );
}
