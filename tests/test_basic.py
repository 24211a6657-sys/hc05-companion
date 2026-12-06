from app.gate import check
from app.prioritizer import rank


def test_bleeding():
    assert check("7th month pregnant lady ko heavy bleeding ho rahi hai, kya karu?")


def test_typo():
    assert check("pregnent lady bleding")


def test_non_urgent():
    assert check("ORS kaise banaye?") is None


def test_rank():
    r = rank([{"id": 1}, {"id": 2, "high_risk_pregnancy": True}])
    assert r[0]["id"] == 2
