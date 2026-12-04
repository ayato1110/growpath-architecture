import json
from datetime import UTC, datetime
from types import SimpleNamespace
from uuid import uuid4

import pytest

from app.core.config import Settings
from app.core.errors import ApiError, problem_response
from app.models import UmkmProfile
from app.repositories import profiles
from app.services import consultation


def test_consultation_quota_accepts_default_settings(monkeypatch):
    monkeypatch.setattr(consultation.consultation_repo, "count_since", lambda *args: 0)
    consultation._check_quota(
        None, SimpleNamespace(id=uuid4()), Settings(_env_file=None), datetime.now(UTC)
    )


def test_gemini_settings_load_from_environment(monkeypatch):
    monkeypatch.setenv("GEMINI_API_KEY", "test-key-not-a-secret")
    monkeypatch.setenv("GEMINI_MODEL", "test-model")
    settings = Settings(_env_file=None)
    assert settings.gemini_api_key == "test-key-not-a-secret"
    assert settings.gemini_model == "test-model"
    assert settings.ai_burst_limit == 3
    assert settings.ai_daily_quota == 10


def test_quota_error_keeps_reset_time(monkeypatch):
    monkeypatch.setattr(consultation.consultation_repo, "count_since", lambda *args: 10)
    with pytest.raises(ApiError) as caught:
        consultation._check_quota(
            None, SimpleNamespace(id=uuid4()), Settings(_env_file=None),
            datetime(2026, 12, 2, 3, tzinfo=UTC),
        )
    error = caught.value
    response = problem_response(
        error.status, error.code, error.title, error.detail, extra=error.extra
    )
    body = json.loads(response.body)
    assert response.status_code == 429
    assert body["code"] == "AI_QUOTA_EXCEEDED"
    assert body["reset_at"] == "2026-12-03T00:00:00+07:00"


def test_consultation_error_accepts_metadata():
    error = ApiError(
        503, "AI_NOT_CONFIGURED", "Layanan AI belum dikonfigurasi",
        "Kunci belum tersedia.", {"consultation_id": "test-consultation"},
    )
    assert error.extra == {"consultation_id": "test-consultation"}


def test_consultation_context_loads_profile_by_id():
    profile = UmkmProfile(id=uuid4(), business_name="Usaha uji")

    class ProfileSession:
        def get(self, model, row_id):
            assert model is UmkmProfile
            return profile if row_id == profile.id else None

    assert profiles.get_by_id(ProfileSession(), profile.id) is profile
    assert profiles.get_by_id(ProfileSession(), uuid4()) is None
