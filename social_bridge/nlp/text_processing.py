from __future__ import annotations

import re
from collections import Counter
from typing import List, Tuple

try:
    from kiwipiepy import Kiwi
except Exception:  # pragma: no cover
    Kiwi = None

_KIWI = Kiwi() if Kiwi else None

STOPWORDS = {
    "그리고", "하지만", "그래서", "저는", "나는", "너무", "정말", "그냥", "좀", "것", "수", "있어요", "합니다",
    "the", "and", "but", "that", "this", "with", "just", "really", "very", "like", "feel", "feeling"
}


def normalize_text(text: str) -> str:
    return re.sub(r"\s+", " ", text.strip())


def tokenize(text: str) -> List[str]:
    text = normalize_text(text)
    if not text:
        return []
    if _KIWI:
        try:
            return [tok.form for tok in _KIWI.tokenize(text) if tok.form.strip()]
        except Exception:
            pass
    return re.findall(r"[A-Za-z가-힣0-9']+", text.lower())


def salient_terms(text: str, top_k: int = 6) -> List[Tuple[str, float]]:
    """Lightweight attention-like salience: term frequency weighted by length and emotional markers."""
    toks = [t for t in tokenize(text) if t.lower() not in STOPWORDS and len(t) > 1]
    if not toks:
        return []
    counts = Counter(toks)
    max_count = max(counts.values())
    scores = []
    for term, count in counts.items():
        length_bonus = min(len(term) / 8, 1.0)
        score = 0.7 * (count / max_count) + 0.3 * length_bonus
        scores.append((term, round(score, 3)))
    return sorted(scores, key=lambda x: x[1], reverse=True)[:top_k]
