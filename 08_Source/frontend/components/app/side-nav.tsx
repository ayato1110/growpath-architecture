"use client";

import Link from "next/link";
import { usePathname } from "next/navigation";

const ITEMS = [
  { href: "/app", label: "Beranda", exact: true },
  { href: "/app/data-usaha", label: "Data usaha", exact: false },
  { href: "/app/asesmen", label: "Asesmen", exact: false },
  { href: "/app/konsultasi", label: "Konsultasi", exact: false },
  { href: "/app/log", label: "Log", exact: false },
];

export function SideNav() {
  const pathname = usePathname();

  return (
    <nav aria-label="Navigasi utama" className="mt-8 grid gap-1">
      {ITEMS.map(({ href, label, exact }) => {
        const active = exact
          ? pathname === href
          : pathname === href || pathname.startsWith(`${href}/`);
        return (
          <Link
            key={href}
            href={href}
            aria-current={active ? "page" : undefined}
            className={`flex min-h-[44px] items-center rounded-[var(--radius-control)] px-3 text-[var(--text)] ${
              active
                ? "bg-[var(--accent-soft)] font-medium text-[var(--accent)]"
                : "hover:bg-[var(--raised)]"
            }`}
          >
            {label}
          </Link>
        );
      })}
    </nav>
  );
}
