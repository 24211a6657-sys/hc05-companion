"""BM25 search over protocol sections, with rapidfuzz spelling correction."""
import json
import re
from pathlib import Path
from rank_bm25 import BM25Okapi
from rapidfuzz import fuzz, process

STOP = set("a an the is are of for to and or in on with how what ko ka ki ke hai ho kya karu kaise se me mein about text replace sample placeholder official protocol section".split())


def tokens(text):
    return [w for w in re.findall(r"\w+", text.lower()) if w not in STOP]


class Index:
    def __init__(self, path="sample/protocols.json"):
        self.docs = json.loads(Path(path).read_text(encoding="utf-8"))
        corpus = [tokens(d["title"] + " " + d["text"]) for d in self.docs]
        self.vocab = sorted({w for c in corpus for w in c})
        self.sets = [set(c) for c in corpus]
        self.bm25 = BM25Okapi(corpus)

    def _fix(self, word):
        if len(word) <= 4:
            return word
        m = process.extractOne(word, self.vocab, scorer=fuzz.ratio, score_cutoff=80)
        return m[0] if m else word

    def search(self, query):
        q = [self._fix(w) for w in tokens(query)]
        scores = self.bm25.get_scores(q)
        best = max(range(len(scores)), key=lambda i: scores[i])
        if scores[best] <= 0 or not self.sets[best] & set(q):
            return None
        return self.docs[best]
