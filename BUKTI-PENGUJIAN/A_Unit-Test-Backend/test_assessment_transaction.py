"""Uji batas transaksi submit asesmen.

Submit asesmen menulis skor, segmen, dan roadmap. Semua penulisan memakai
`commit=False`; hanya ada satu `session.commit()` di akhir. Berkas ini
membuktikan bahwa kegagalan di tengah tidak meninggalkan data setengah jadi.

Tidak memakai database: sesi dan repository diganti tiruan.
"""

from types import SimpleNamespace

import pytest

from app.core.errors import ApiError
from app.services import assessment as service


class FakeSession:
    def __init__(self) -> None:
        self.commits = 0
        self.rollbacks = 0

    def commit(self) -> None:
        self.commits += 1

    def rollback(self) -> None:
        self.rollbacks += 1


def make_criteria() -> list[tuple[SimpleNamespace, SimpleNamespace]]:
    dimension_a = SimpleNamespace(id=1, name="Psikografi")
    dimension_b = SimpleNamespace(id=2, name="Pasar")
    rows = []
    for index in range(1, 4):
        criterion = SimpleNamespace(
            id=index,
            code=f"PSY-0{index}",
            question=f"Pertanyaan psikografi {index}",
            weight=1.0,
            order_no=index,
        )
        rows.append((criterion, dimension_a))
    for index in range(1, 4):
        criterion = SimpleNamespace(
            id=10 + index,
            code=f"PAS-0{index}",
            question=f"Pertanyaan pasar {index}",
            weight=1.0,
            order_no=index,
        )
        rows.append((criterion, dimension_b))
    return rows


def make_assessment() -> SimpleNamespace:
    return SimpleNamespace(id=99, tenant_id="tenant-uji", status="draft", segment_id=None)


def make_answers(criteria_rows) -> dict[int, SimpleNamespace]:
    return {criterion.id: SimpleNamespace(score=3.0) for criterion, _ in criteria_rows}


@pytest.fixture
def fake_repos(monkeypatch):
    calls: list[str] = []

    def list_segments(session):
        calls.append("list_segments")
        return [SimpleNamespace(id=2, code="SEG-2", min_score=0.0, max_score=55.0)]

    def clear_scores(session, assessment_id):
        calls.append("clear_scores")

    def save_scores(session, assessment, dimension_scores, total, segment_id, commit=True):
        calls.append("save_scores")
        assert commit is False, "save_scores harus dipanggil dengan commit=False"

    def get_active_roadmap(session, assessment_id):
        calls.append("get_active_roadmap")

    def create_roadmap(session, tenant_id, assessment_id, **kwargs):
        calls.append("create_roadmap")
        assert kwargs.get("commit") is False, "create_roadmap harus dipanggil dengan commit=False"

    monkeypatch.setattr(service.assessment_repo, "list_segments", list_segments)
    monkeypatch.setattr(service.assessment_repo, "clear_scores", clear_scores)
    monkeypatch.setattr(service.assessment_repo, "save_scores", save_scores)
    monkeypatch.setattr(service.plan_repo, "get_active_roadmap", get_active_roadmap)
    monkeypatch.setattr(service.plan_repo, "create_roadmap", create_roadmap)
    return calls


def test_kegagalan_saat_simpan_skor_tidak_commit(fake_repos, monkeypatch):
    def boom(*args, **kwargs):
        raise RuntimeError("gagal menulis skor")

    monkeypatch.setattr(service.assessment_repo, "save_scores", boom)

    session = FakeSession()
    criteria_rows = make_criteria()

    with pytest.raises(RuntimeError):
        service.submit_assessment(
            session, make_assessment(), criteria_rows, make_answers(criteria_rows)
        )

    assert session.commits == 0, "skor tidak boleh ter-commit saat penulisan gagal"


def test_kegagalan_saat_simpan_roadmap_tidak_commit(fake_repos, monkeypatch):
    def boom(*args, **kwargs):
        raise RuntimeError("gagal menulis roadmap")

    monkeypatch.setattr(service.plan_repo, "create_roadmap", boom)

    session = FakeSession()
    criteria_rows = make_criteria()

    with pytest.raises(RuntimeError):
        service.submit_assessment(
            session, make_assessment(), criteria_rows, make_answers(criteria_rows)
        )

    assert session.commits == 0, "skor tidak boleh ter-commit saat roadmap gagal"
    assert "save_scores" in fake_repos, "skor sudah ditulis sebelum roadmap dibuat"
    assert "get_active_roadmap" in fake_repos


def test_asesmen_tidak_lengkap_ditolak_sebelum_menulis(fake_repos):
    session = FakeSession()
    criteria_rows = make_criteria()
    answers = make_answers(criteria_rows)
    answers.pop(criteria_rows[0][0].id)

    with pytest.raises(ApiError) as excinfo:
        service.submit_assessment(session, make_assessment(), criteria_rows, answers)

    assert excinfo.value.status == 422
    assert "belum dijawab" in excinfo.value.detail
    assert session.commits == 0
    assert "clear_scores" not in fake_repos, "tidak boleh ada penulisan sebelum validasi lolos"
