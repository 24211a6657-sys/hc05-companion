"""Rule-based danger-sign check that runs before any model. Starter terms only."""
import re
import sys
from rapidfuzz import fuzz

PREG = ["pregnant", "pregnancy", "garbhvati", "garbhavati", "garbh"]
BLEED = ["bleeding", "khoon"]
FITS = ["convulsion", "convulsions", "fits", "jhatke", "seizure", "seizures"]
NEWB = ["newborn", "navjat", "nawjat"]

# Order matters: the first matching rule is shown. Each rule needs one term from every group.
RULES = {
    "heavy bleeding after delivery": [["delivery", "delivered", "postpartum", "prasav"], BLEED],
    "bleeding in pregnancy": [PREG, BLEED],
    "fits, severe headache or blurred vision in pregnancy": [PREG, FITS + ["headache", "sirdard", "blurred", "dhundhla"]],
    "reduced baby movement in pregnancy": [PREG, ["movement", "hilna", "hilta", "hilti", "kick"]],
    "water leaking in pregnancy": [PREG, ["leaking", "leakage", "leak", "waterbag", "amniotic"]],
    "fever in pregnancy": [PREG, ["fever", "bukhar", "jwar"]],
    "newborn convulsions": [NEWB + ["baby", "bachcha"], FITS],
    "newborn danger signs": [NEWB, ["breathing", "saans", "grunting", "drowsy", "lethargic", "unconscious", "behosh",
                                    "jaundice", "peeliya", "vomiting", "bukhar", "fever"]],
}


def _has(words, term):
    # short words must match exactly, to limit false fuzzy hits
    return any(w == term or (len(term) > 4 and fuzz.ratio(w, term) >= 85) for w in words)


def check(query):
    words = re.findall(r"\w+", query.lower())
    for name, groups in RULES.items():
        if all(any(_has(words, t) for t in g) for g in groups):
            return name
    return None


if __name__ == "__main__":
    hit = check(" ".join(sys.argv[1:]))
    print(f"URGENT: possible {hit}. Refer to a PHC/CHC doctor now." if hit
          else "No rule matched. This does NOT mean the patient is safe.")
