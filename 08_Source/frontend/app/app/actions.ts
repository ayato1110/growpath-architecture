"use server";

import { revalidatePath } from "next/cache";
import { redirect } from "next/navigation";

import {
  ApiError,
  createAssessment,
  createConsultation,
  saveAnswers,
  saveProfile,
  sendFeedback,
  submitAssessment,
  updateMilestone,
} from "@/lib/api";
import { nextAspectByCode } from "@/lib/assessment-aspects";
import { getSessionToken } from "@/lib/auth";
import type {
  FeedbackValue,
  MilestoneStatus,
  ProfileInput,
} from "@/types/api";

export type FormState = { error?: string; ok?: boolean };

function messageOf(error: unknown): string {
  if (error instanceof ApiError) {
    return error.problem.detail ?? error.problem.title;
  }
  return "Tidak dapat menghubungi server. Coba lagi.";
}

async function requireToken(): Promise<string> {
  const token = await getSessionToken();
  if (!token) redirect("/login");
  return token;
}

function text(formData: FormData, name: string): string {
  return String(formData.get(name) ?? "").trim();
}

function optionalText(formData: FormData, name: string): string | null {
  const value = text(formData, name);
  return value === "" ? null : value;
}

function optionalNumber(formData: FormData, name: string): number | null {
  const value = text(formData, name);
  if (value === "") return null;
  const parsed = Number(value);
  return Number.isFinite(parsed) ? parsed : null;
}

export async function saveProfileAction(
  _state: FormState,
  formData: FormData,
): Promise<FormState> {
  const token = await requireToken();
  const gender = text(formData, "gender");
  const whatsapp =
    optionalText(formData, "whatsapp")?.replace(/[\s-]/g, "") ?? null;
  if (whatsapp && !/^(\+62|62|0)[0-9]{8,14}$/.test(whatsapp)) {
    return {
      error:
        "Nomor WhatsApp harus diawali 08, 62, atau +62 dan berisi 8–14 angka.",
    };
  }
  const payload: ProfileInput = {
    business_name: text(formData, "business_name"),
    owner_name: text(formData, "owner_name"),
    gender:
      gender === "male" || gender === "female" || gender === "undisclosed"
        ? gender
        : null,
    age: optionalNumber(formData, "age"),
    whatsapp,
    email: optionalText(formData, "email"),
    address: optionalText(formData, "address"),
    sector: text(formData, "sector") as ProfileInput["sector"],
    established_year: Number(text(formData, "established_year")),
    operation_months: Number(text(formData, "operation_months")),
    business_description: optionalText(formData, "business_description"),
  };

  try {
    await saveProfile(token, payload);
  } catch (error) {
    return { error: messageOf(error) };
  }
  if (text(formData, "intent") === "stay") {
    revalidatePath("/app/data-usaha");
    return { ok: true };
  }
  redirect("/app/asesmen");
}

export async function startAssessmentAction(): Promise<void> {
  const token = await requireToken();
  await createAssessment(token);
  redirect("/app/asesmen");
}

type AnswerInput = {
  criterion_id: number;
  raw_value: Record<string, unknown>;
};

function collectAnswers(
  formData: FormData,
  onlyAnswered: boolean,
): AnswerInput[] {
  const criterionIds = formData.getAll("criterion_id").map(Number);
  const answers: AnswerInput[] = [];

  for (const criterionId of criterionIds) {
    const inputType = String(formData.get(`type_${criterionId}`) ?? "");
    const field = `c_${criterionId}`;
    if (inputType === "multi_select") {
      const options = formData.getAll(field).map(String);
      if (onlyAnswered && options.length === 0) continue;
      answers.push({
        criterion_id: criterionId,
        raw_value: { options },
      });
    } else if (inputType === "number") {
      const raw = formData.get(field);
      const value = Number(raw);
      if (
        onlyAnswered &&
        (raw === null || String(raw).trim() === "" || !Number.isFinite(value))
      ) {
        continue;
      }
      answers.push({
        criterion_id: criterionId,
        raw_value: { value },
      });
    } else if (inputType === "boolean") {
      const raw = formData.get(field);
      if (onlyAnswered && (raw === null || String(raw) === "")) continue;
      answers.push({
        criterion_id: criterionId,
        raw_value: { value: String(raw) === "true" },
      });
    } else {
      const option = String(formData.get(field) ?? "");
      if (onlyAnswered && option === "") continue;
      answers.push({
        criterion_id: criterionId,
        raw_value: { option },
      });
    }
  }

  return answers;
}

export async function saveAnswersAction(
  assessmentId: string,
  dimensionCode: string,
  _state: FormState,
  formData: FormData,
): Promise<FormState> {
  const token = await requireToken();

  try {
    await saveAnswers(token, assessmentId, collectAnswers(formData, false));
  } catch (error) {
    return { error: messageOf(error) };
  }
  const nextAspect = nextAspectByCode(dimensionCode);
  redirect(
    nextAspect
      ? `/app/asesmen/${assessmentId}/${nextAspect.slug}`
      : `/app/asesmen/${assessmentId}/tinjau`,
  );
}

export async function autosaveAnswersAction(
  assessmentId: string,
  formData: FormData,
): Promise<FormState> {
  const token = await requireToken();
  const answers = collectAnswers(formData, true);
  if (answers.length === 0) return { ok: true };

  try {
    await saveAnswers(token, assessmentId, answers);
  } catch (error) {
    return { error: messageOf(error) };
  }
  return { ok: true };
}

export async function submitAssessmentAction(
  assessmentId: string,
): Promise<FormState> {
  const token = await requireToken();
  try {
    await submitAssessment(token, assessmentId);
  } catch (error) {
    return { error: messageOf(error) };
  }
  redirect(`/app/hasil/${assessmentId}`);
}

export async function updateMilestoneAction(
  assessmentId: string,
  _state: FormState,
  formData: FormData,
): Promise<FormState> {
  const token = await requireToken();
  const milestoneId = text(formData, "milestone_id");
  const status = text(formData, "status") as MilestoneStatus;
  try {
    await updateMilestone(token, milestoneId, status);
  } catch (error) {
    return { error: messageOf(error) };
  }
  revalidatePath(`/app/rencana/${assessmentId}`);
  return { ok: true };
}


export async function askConsultationAction(
  assessmentId: string,
  _state: FormState,
  formData: FormData,
): Promise<FormState> {
  const token = await requireToken();
  const question = text(formData, "question");
  let consultation;
  try {
    consultation = await createConsultation(token, assessmentId, question);
  } catch (error) {
    if (
      error instanceof ApiError &&
      error.problem.code === "AI_NOT_CONFIGURED"
    ) {
      return {
        error: "Layanan AI belum dikonfigurasi. Hubungi pengelola sistem.",
      };
    }
    if (error instanceof ApiError && error.status === 429) {
      return {
        error:
          error.problem.detail ??
          "Terlalu banyak pertanyaan. Tunggu satu menit lalu coba lagi.",
      };
    }
    return { error: messageOf(error) };
  }
  redirect(`/app/konsultasi/${consultation.id}`);
}

export async function feedbackAction(
  consultationId: string,
  value: FeedbackValue,
): Promise<void> {
  const token = await requireToken();
  await sendFeedback(token, consultationId, value);
  revalidatePath(`/app/konsultasi/${consultationId}`);
  revalidatePath("/app/log");
}
