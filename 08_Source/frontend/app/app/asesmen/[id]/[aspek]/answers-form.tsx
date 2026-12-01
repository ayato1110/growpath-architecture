"use client";

import { useActionState, useEffect, useRef, useState, useTransition } from "react";

import type { Criterion } from "@/types/api";

import {
  autosaveAnswersAction,
  saveAnswersAction,
  type FormState,
} from "../../../actions";

const initialState: FormState = {};

type Answers = Record<string, Record<string, unknown>>;
type SaveState = "idle" | "saving" | "saved" | "error";

export function AnswersForm({
  assessmentId,
  dimensionCode,
  nextLabel,
  criteria,
  answers,
}: {
  assessmentId: string;
  dimensionCode: string;
  nextLabel: string;
  criteria: Criterion[];
  answers: Answers;
}) {
  const [state, action, pending] = useActionState(
    saveAnswersAction.bind(null, assessmentId, dimensionCode),
    initialState,
  );
  const [saveState, setSaveState] = useState<SaveState>("idle");
  const [savedAt, setSavedAt] = useState("");
  const formRef = useRef<HTMLFormElement>(null);
  const timer = useRef<ReturnType<typeof setTimeout> | null>(null);
  const [, startTransition] = useTransition();

  useEffect(() => {
    return () => {
      if (timer.current) clearTimeout(timer.current);
    };
  }, []);

  function scheduleSave() {
    if (timer.current) clearTimeout(timer.current);
    setSaveState("saving");
    timer.current = setTimeout(() => {
      const form = formRef.current;
      if (!form) return;
      const formData = new FormData(form);
      startTransition(async () => {
        const result = await autosaveAnswersAction(assessmentId, formData);
        if (result.error) {
          setSaveState("error");
          return;
        }
        setSavedAt(
          new Date().toLocaleTimeString("id-ID", {
            hour: "2-digit",
            minute: "2-digit",
          }),
        );
        setSaveState("saved");
      });
    }, 800);
  }

  return (
    <form
      ref={formRef}
      action={action}
      onChange={scheduleSave}
      className="grid gap-4"
    >
      <p
        role={saveState === "error" ? "alert" : "status"}
        aria-live="polite"
        className={saveState === "error" ? "error-text" : "hint"}
      >
        {saveState === "idle"
          ? "Jawaban tersimpan otomatis saat Anda mengubahnya."
          : null}
        {saveState === "saving" ? "Menyimpan…" : null}
        {saveState === "saved" ? `Tersimpan ${savedAt}` : null}
        {saveState === "error"
          ? "Gagal menyimpan. Jawaban tetap di halaman ini. Ubah lagi setelah koneksi pulih."
          : null}
      </p>

      {criteria.map((criterion) => {
        const answer = answers[String(criterion.id)] ?? {};
        return (
          <div
            key={criterion.id}
            role="group"
            aria-labelledby={`criterion-${criterion.id}-label`}
            className="sheet p-6 sm:p-7"
          >
            <p
              id={`criterion-${criterion.id}-label`}
              className="text-[16px] font-medium leading-[22px]"
            >
              {criterion.question}
            </p>
            <input
              type="hidden"
              name="criterion_id"
              value={criterion.id}
            />
            <input
              type="hidden"
              name={`type_${criterion.id}`}
              value={criterion.input_type}
            />

            {criterion.input_type === "multi_select" ? (
              <>
                <p className="hint mt-1">Pilih semua yang sesuai.</p>
                <div className="mt-3 grid gap-1">
                  {criterion.options.map((option) => {
                    const selected = Array.isArray(answer.options)
                      ? (answer.options as string[])
                      : [];
                    return (
                      <label
                        key={option.code}
                        className="flex min-h-[44px] cursor-pointer items-center gap-3"
                      >
                        <input
                          type="checkbox"
                          name={`c_${criterion.id}`}
                          value={option.code}
                          defaultChecked={selected.includes(option.code)}
                        />
                        <span>{option.label}</span>
                      </label>
                    );
                  })}
                </div>
              </>
            ) : null}

            {criterion.input_type === "enum" || criterion.input_type === "scale" ? (
              <div className="mt-3 grid gap-1">
                {criterion.options.map((option) => (
                  <label
                    key={option.code}
                    className="flex min-h-[44px] cursor-pointer items-center gap-3"
                  >
                    <input
                      type="radio"
                      name={`c_${criterion.id}`}
                      value={option.code}
                      defaultChecked={
                        answer.option === option.code ||
                        answer.value === option.code
                      }
                      required
                    />
                    <span>{option.label}</span>
                  </label>
                ))}
              </div>
            ) : null}

            {criterion.input_type === "number" ? (
              <div className="mt-3">
                <input
                  className="input max-w-[240px]"
                  type="number"
                  min={0}
                  name={`c_${criterion.id}`}
                  defaultValue={
                    typeof answer.value === "number" ? answer.value : ""
                  }
                  required
                />
                {criterion.unit ? (
                  <p className="hint mt-1">Satuan: {criterion.unit}</p>
                ) : null}
              </div>
            ) : null}

            {criterion.input_type === "boolean" ? (
              <div className="mt-3 grid gap-1">
                {[
                  { value: "true", label: "Ya" },
                  { value: "false", label: "Tidak" },
                ].map((option) => (
                  <label
                    key={option.value}
                    className="flex min-h-[44px] cursor-pointer items-center gap-3"
                  >
                    <input
                      type="radio"
                      name={`c_${criterion.id}`}
                      value={option.value}
                      defaultChecked={
                        answer.value === (option.value === "true")
                      }
                      required
                    />
                    <span>{option.label}</span>
                  </label>
                ))}
              </div>
            ) : null}
          </div>
        );
      })}

      {state.error ? (
        <p className="error-text" role="alert">
          {state.error}
        </p>
      ) : null}

      <div className="flex justify-end">
        <button
          className="button-primary sm:w-auto"
          type="submit"
          disabled={pending}
          aria-busy={pending}
        >
          {pending ? "Menyimpan…" : nextLabel}
        </button>
      </div>
    </form>
  );
}
