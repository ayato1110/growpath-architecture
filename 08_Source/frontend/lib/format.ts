export function formatScore(value: number): string {
  // Satu desimal di semua layar supaya skor tidak tampak lebih presisi dari datanya.
  return value.toFixed(1);
}

export function formatPercent(value: number): string {
  return value.toFixed(0);
}

export function clampPercent(value: number): number {
  return Math.max(0, Math.min(100, value));
}

export function formatDateTime(value: string): string {
  return new Date(value).toLocaleString("id-ID", {
    day: "numeric",
    month: "short",
    year: "numeric",
    hour: "2-digit",
    minute: "2-digit",
    timeZone: "Asia/Jakarta",
  });
}

export function formatDateOnly(value: string | null): string | null {
  if (!value) return null;
  return new Date(`${value}T00:00:00Z`).toLocaleDateString("id-ID", {
    day: "numeric",
    month: "long",
    year: "numeric",
    timeZone: "UTC",
  });
}
