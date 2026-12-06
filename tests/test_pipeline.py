from app.pipeline import answer
from app.retrieval import Index

I = Index()


def test_urgent_beats_dose():
    assert answer("pregnant lady bleeding, which tablet?", I)["type"] == "urgent"


def test_dose_refused():
    assert answer("fever ki dawai ka dose?", I)["type"] == "refer"


def test_ors_cited_with_typo():
    r = answer("ORS kaise banaye", I)
    assert r["type"] == "answer" and "WHO-ORS" in r["text"]


def test_immunisation_with_typo():
    r = answer("immunisaton schedule", I)
    assert r["type"] == "answer" and "IMM-SCHEDULE" in r["text"]


def test_vaccine_injection_not_refused():
    assert answer("TT injection kab lagta hai", I)["type"] == "answer"


def test_out_of_scope():
    assert answer("cricket score", I)["type"] == "refer"


def test_new_emergencies():
    for q in ["pregnant lady ko fits", "delivery ke baad khoon", "newborn ko saans me dikkat"]:
        r = answer(q, I)
        assert r["type"] == "urgent" and r["plan"]["steps"]
