import re
from datetime import date
from pathlib import Path

from app.services.recommendation import ACTIONS, CriterionScore, build_plan

SEED_PATH = Path(__file__).resolve().parents[2] / "db" / "seed" / "seed.sql"
CRITERION_CODE = re.compile(r"'((?:PSY|INT|PAS|LIN|KEU)-\d{2})'")


def seeded_codes() -> set[str]:
    return set(CRITERION_CODE.findall(SEED_PATH.read_text(encoding="utf-8")))


def test_actions_cover_all_31_seeded_criteria():
    codes = seeded_codes()
    assert len(codes) == 31
    assert set(ACTIONS) == codes


def test_plan_uses_specific_action_for_finance_criterion():
    plan = build_plan(
        [
            CriterionScore(
                criterion_id=1,
                code="KEU-04",
                question="Bagaimana pencatatan transaksi keuangan Anda?",
                dimension_name="Keuangan",
                score=20,
                order_no=4,
            )
        ],
        scored_on=date(2026, 12, 7),
    )

    assert plan[0].title == "Catat transaksi harian"
    assert len(plan[0].action_items) == 3
    assert "Keuangan" in plan[0].description
