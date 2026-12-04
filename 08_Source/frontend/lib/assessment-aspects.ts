export type AssessmentAspect = {
  code: string;
  slug: string;
  name: string;
  description: string;
};

export const ASSESSMENT_ASPECTS: AssessmentAspect[] = [
  {
    code: "PSY",
    slug: "psikografi",
    name: "Psikografi",
    description: "Motif, alasan memilih bidang usaha, dan sikap terhadap risiko.",
  },
  {
    code: "INT",
    slug: "proses-internal",
    name: "Proses Internal",
    description: "Tenaga kerja, bahan baku, metode produksi, dan pelatihan.",
  },
  {
    code: "PAS",
    slug: "pasar",
    name: "Pasar",
    description: "Branding, saluran penjualan, cakupan pasar, dan kesiapan bersaing.",
  },
  {
    code: "LIN",
    slug: "lingkungan",
    name: "Lingkungan",
    description: "Legalitas, sertifikasi, pajak, organisasi, limbah, dan energi.",
  },
  {
    code: "KEU",
    slug: "keuangan",
    name: "Keuangan",
    description: "Kepemilikan, pendanaan, pencatatan, omzet, aset, dan laba.",
  },
];

export function aspectBySlug(slug: string): AssessmentAspect | undefined {
  return ASSESSMENT_ASPECTS.find((aspect) => aspect.slug === slug);
}

export function aspectByCode(code: string): AssessmentAspect | undefined {
  return ASSESSMENT_ASPECTS.find((aspect) => aspect.code === code);
}

export function nextAspectByCode(code: string): AssessmentAspect | undefined {
  const index = ASSESSMENT_ASPECTS.findIndex((aspect) => aspect.code === code);
  return index >= 0 ? ASSESSMENT_ASPECTS[index + 1] : undefined;
}
