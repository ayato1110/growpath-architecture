-- ============================================================================
-- GROWPATH P15
-- Perlebar numeric_value agar jawaban rupiah di atas Rp999.999,99 tersimpan.
-- Jalankan setelah 001_init.sql dan 002_p14.sql. Idempoten.
-- ============================================================================

BEGIN;

ALTER TABLE assessment_answer
  ALTER COLUMN numeric_value TYPE numeric(18, 2);

COMMENT ON COLUMN assessment_answer.numeric_value IS
  'Nilai numerik jawaban. Lebar 18,2 agar omzet, aset, dan laba rupiah muat.';

COMMIT;
