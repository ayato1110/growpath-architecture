type StepState = "done" | "current" | "upcoming";

export function ProgressPath({
  steps,
}: {
  steps: { label: string; state: StepState }[];
}) {
  return (
    <ol aria-label="Jalur progres" className="grid grid-cols-3 gap-3">
      {steps.map((step, index) => (
        <li key={step.label} className="grid gap-2">
          <div className="flex items-center gap-2">
            <span
              aria-hidden="true"
              className={`mono flex h-7 w-7 shrink-0 items-center justify-center rounded-full border text-[12px] ${
                step.state === "done"
                  ? "border-[var(--accent)] bg-[var(--accent)] text-white"
                  : step.state === "current"
                    ? "border-[var(--accent)] text-[var(--accent)]"
                    : "border-[var(--control)] text-[var(--muted)]"
              }`}
            >
              {step.state === "done" ? "✓" : index + 1}
            </span>
            {index < steps.length - 1 ? (
              <span
                aria-hidden="true"
                className="h-px flex-1 bg-[var(--border)]"
              />
            ) : null}
          </div>
          <span
            className={
              step.state === "current"
                ? "text-[12px] font-medium leading-[18px]"
                : "hint"
            }
          >
            {step.label}
          </span>
        </li>
      ))}
    </ol>
  );
}
