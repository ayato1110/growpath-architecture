import Link from "next/link";
import { redirect } from "next/navigation";

import {
  getAssessment,
  getProfileOrNull,
  getRoadmap,
  getScores,
  listAssessments,
  listConsultations,
} from "@/lib/api";
import { getSessionToken } from "@/lib/auth";
import { clampPercent, formatDateTime, formatScore } from "@/lib/format";
import { ProgressPath } from "@/components/app/progress-path";

export const dynamic = "force-dynamic";

export default async function AppHomePage() {
  const token = await getSessionToken();
  if (!token) redirect("/login");

  const [profile, assessments, consultations] = await Promise.all([
    getProfileOrNull(token),
    listAssessments(token).catch(() => ({ items: [] })),
    listConsultations(token, 1).catch(() => null),
  ]);
  if (!profile) redirect("/app/data-usaha");
  const latestDraft =
    assessments.items.find((item) => item.status === "draft") ?? null;
  const latestScored =
    assessments.items.find((item) => item.status === "scored") ?? null;
  const [detail, scores, roadmap] = await Promise.all([
    latestDraft ? getAssessment(token, latestDraft.id) : Promise.resolve(null),
    latestScored ? getScores(token, latestScored.id) : Promise.resolve(null),
    latestScored
      ? getRoadmap(token, latestScored.id).catch(() => null)
      : Promise.resolve(null),
  ]);
  const milestonesDone =
    roadmap?.milestones.filter((item) => item.status === "done").length ?? 0;
  const milestonesTotal = roadmap?.milestones.length ?? 0;
  const assessmentDone = latestScored !== null;
  const latestConsultation = consultations?.items[0] ?? null;
  const latestMilestone = roadmap?.milestones
    .filter((item) => item.status === "done" && item.completed_at)
    .sort(
      (left, right) =>
        new Date(right.completed_at ?? "").getTime() -
        new Date(left.completed_at ?? "").getTime(),
    )[0];
  const activities = [
    latestConsultation
      ? {
          label: "Konsultasi terakhir",
          detail: latestConsultation.question,
          at: latestConsultation.created_at,
          href: `/app/konsultasi/${latestConsultation.id}`,
        }
      : null,
    latestMilestone
      ? {
          label: "Langkah selesai",
          detail: latestMilestone.title,
          at: latestMilestone.completed_at ?? "",
          href: `/app/rencana/${latestScored?.id ?? ""}`,
        }
      : null,
    latestScored?.scored_at
      ? {
          label: "Asesmen dinilai",
          detail: scores
            ? `Skor ${formatScore(scores.total_score)} pada segmen ${scores.segment.name}.`
            : "Hasil asesmen sudah tersedia.",
          at: latestScored.scored_at,
          href: `/app/hasil/${latestScored.id}`,
        }
      : null,
  ].filter((item) => item !== null);
  const lastActivity = activities.sort(
    (left, right) => new Date(right.at).getTime() - new Date(left.at).getTime(),
  )[0];
  const planDone = milestonesTotal > 0 && milestonesDone === milestonesTotal;
  const progressSteps = [
    {
      label: "Asesmen",
      state: assessmentDone ? ("done" as const) : ("current" as const),
    },
    {
      label: "Rencana",
      state: !assessmentDone
        ? ("upcoming" as const)
        : planDone
          ? ("done" as const)
          : ("current" as const),
    },
    {
      label: "Progres",
      state: planDone
        ? ("done" as const)
        : milestonesDone > 0
          ? ("current" as const)
          : ("upcoming" as const),
    },
  ];

  let stepTitle = "Lengkapi data usaha";
  let stepBody =
    "Growpath membutuhkan data dasar usaha sebelum asesmen dimulai.";
  let stepHref = "/app/data-usaha";
  let stepLabel = "Isi data usaha";

  if (profile && detail) {
    stepTitle = "Lanjutkan asesmen";
    stepBody = `${detail.answers.length} dari ${detail.criteria.length} pertanyaan sudah dijawab.`;
    stepHref = "/app/asesmen";
    stepLabel = "Lanjutkan";
  } else if (profile && scores) {
    stepTitle = "Baca hasil dan rencana";
    stepBody = `Skor ${formatScore(scores.total_score)} pada segmen ${scores.segment.name}. Langkah prioritas sudah tersedia.`;
    stepHref = `/app/hasil/${scores.assessment_id}`;
    stepLabel = "Lihat hasil";
  } else if (profile) {
    stepTitle = "Mulai asesmen";
    stepBody =
      "Lima aspek, 31 pertanyaan. Skor dihitung dari jawaban Anda, bukan oleh AI.";
    stepHref = "/app/asesmen";
    stepLabel = "Mulai asesmen";
  }

  return (
    <div className="grid gap-6">
      <header>
        <p className="eyebrow">Ruang kerja</p>
        <h1 className="h1 mt-2">
          {profile ? profile.business_name : "Mulai dari data usaha"}
        </h1>
        {profile ? (
          <p className="muted mt-2">
            {profile.owner_name} · Data {profile.completeness_pct}% lengkap
          </p>
        ) : (
          <p className="muted mt-2">
            Satu kali pengisian, dipakai untuk asesmen dan rencana.
          </p>
        )}
      </header>

      <section className="sheet p-6 sm:p-8">
        <p className="eyebrow">Langkah berikutnya</p>
        <h2 className="h2 mt-2">{stepTitle}</h2>
        <p className="muted mt-2 max-w-[52ch]">{stepBody}</p>
        <Link className="button-primary mt-6 sm:w-auto" href={stepHref}>
          {stepLabel}
        </Link>

        <div className="mt-8 border-t border-[var(--rule)] pt-5">
          <ProgressPath steps={progressSteps} />
        </div>
      </section>

      {scores ? (
        <section className="grid gap-4 sm:grid-cols-3">
          <div>
            <p className="eyebrow">Skor total</p>
            <p className="mt-1 text-[32px] font-semibold leading-[38px]">
              {formatScore(scores.total_score)}
            </p>
            <p className="muted">{scores.segment.name}</p>
          </div>
          {scores.dimensions.map((dimension) => (
            <div key={dimension.dimension_id}>
              <p className="eyebrow">{dimension.dimension_name}</p>
              <div className="mt-2 h-2 w-full rounded-full bg-[var(--rule)]">
                <div
                  className="h-2 rounded-full bg-[var(--chart-1)]"
                  style={{ width: `${clampPercent(dimension.weighted_score)}%` }}
                />
              </div>
              <p className="mono mt-1 text-[var(--muted)]">
                {formatScore(dimension.weighted_score)}
              </p>
            </div>
          ))}
        </section>
      ) : null}

      <section className="sheet p-5 sm:p-6">
        <div className="flex flex-wrap items-baseline justify-between gap-2">
          <p className="eyebrow">Aktivitas terakhir</p>
          {lastActivity ? (
            <p className="hint">{formatDateTime(lastActivity.at)}</p>
          ) : null}
        </div>
        {lastActivity ? (
          <Link className="mt-2 block" href={lastActivity.href}>
            <p className="label">{lastActivity.label}</p>
            <p className="muted mt-1">{lastActivity.detail}</p>
          </Link>
        ) : (
          <p className="muted mt-2">
            Aktivitas muncul setelah Anda memulai asesmen atau konsultasi.
          </p>
        )}
      </section>

      <section className="grid gap-3">
        <Link className="sheet block p-5" href="/app/data-usaha">
          <p className="label">Data usaha</p>
          <p className="muted mt-1">
            {profile
              ? "Perbarui identitas, kontak, dan usia usaha."
              : "Isi sepuluh data dasar usaha."}
          </p>
        </Link>
        <Link className="sheet block p-5" href="/app/asesmen">
          <p className="label">Asesmen</p>
          <p className="muted mt-1">Lima aspek, 31 kriteria.</p>
        </Link>
        <Link className="sheet block p-5" href="/app/konsultasi">
          <p className="label">Konsultasi</p>
          <p className="muted mt-1">
            Tanya dari data usaha dan hasil asesmen Anda.
          </p>
        </Link>
        <Link className="sheet block p-5" href="/app/log">
          <p className="label">Log jawaban</p>
          <p className="muted mt-1">Pertanyaan, jawaban, dan sumbernya.</p>
        </Link>
        {latestScored ? (
          <Link className="sheet block p-5" href={`/app/rencana/${latestScored.id}`}>
            <p className="label">Rencana aksi</p>
            <p className="muted mt-1">Tiga langkah prioritas dan statusnya.</p>
          </Link>
        ) : null}
      </section>

      <p className="hint">
        Skor dihitung dengan aturan tetap dari jawaban Anda. AI tidak menghitung
        skor.
      </p>
    </div>
  );
}
