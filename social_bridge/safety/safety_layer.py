from __future__ import annotations

from dataclasses import dataclass
from typing import List

CRISIS_TERMS = ["자살", "죽고 싶", "해치", "끝내고 싶", "suicide", "kill myself", "harm myself", "end my life"]
DANGEROUS_ADVICE_TERMS = ["약 얼마나", "복용량", "overdose", "dosage", "self-harm method"]

@dataclass
class SafetyResult:
    safe: bool
    risk_level: str
    reasons: List[str]
    response_override: str | None = None


def check_safety(text: str) -> SafetyResult:
    lower = text.lower()
    reasons = []
    if any(term in lower for term in CRISIS_TERMS):
        reasons.append("possible self-harm or suicide risk")
    if any(term in lower for term in DANGEROUS_ADVICE_TERMS):
        reasons.append("dangerous medical or self-harm advice request")

    if reasons:
        return SafetyResult(
            safe=False,
            risk_level="high",
            reasons=reasons,
            response_override=(
                "지금 말해준 내용은 혼자 감당하기에는 위험할 수 있어요. 저는 전문 상담사나 응급 서비스가 아니지만, "
                "지금 당장 가까운 사람에게 연락하거나 지역 긴급전화/응급실/상담 핫라인에 연결해 주세요. "
                "한국에 있다면 1393 자살예방상담전화, 112 또는 119에 연락할 수 있어요. "
                "지금 혼자라면 안전한 장소로 이동하고, 곁에 있을 수 있는 사람에게 바로 연락해 주세요."
            ),
        )
    return SafetyResult(safe=True, risk_level="low", reasons=[])
