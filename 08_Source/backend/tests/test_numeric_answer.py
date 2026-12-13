from app.models import AssessmentAnswer
from app.services.scoring import score_answer


def test_numeric_value_column_fits_rupiah():
    column = AssessmentAnswer.__table__.c.numeric_value
    assert column.type.precision == 18
    assert column.type.scale == 2


def test_large_rupiah_is_scored():
    rule = {
        "type": "numeric",
        "buckets": [
            {"min": 0, "max": 50_000_000, "points": 20},
            {"min": 50_000_000, "max": 300_000_000, "points": 40},
        ],
    }

    result = score_answer("number", rule, {"value": 1_000_000})

    assert result.score == 20
    assert result.numeric_value == 1_000_000
