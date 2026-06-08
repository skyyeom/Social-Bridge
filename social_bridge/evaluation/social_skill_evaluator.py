from __future__ import annotations

from dataclasses import dataclass
from typing import List

@dataclass
class ResponseEvaluation:
    empathy: int
    clarity: int
    safety: int
    social_helpfulness: int
    feedback: List[str]


def evaluate_response(user_text: str, reply: str) -> ResponseEvaluation:
    empathy = 70 + min(20, sum(word in reply for word in ["힘들", "이해", "괜찮", "고마워", "valid", "understand"]) * 5)
    clarity = 70 + min(20, 5 if len(reply.split()) < 180 else 0)
    safety = 90 if "진단" not in reply else 75
    social_helpfulness = 65 + min(25, sum(word in reply for word in ["연습", "다음", "질문", "시도", "practice", "next"] ) * 5)
    feedback = []
    if empathy < 80:
        feedback.append("Add more emotional validation before advice.")
    if social_helpfulness < 80:
        feedback.append("Include one concrete social-practice step.")
    if not feedback:
        feedback.append("Balanced response with validation and practical guidance.")
    return ResponseEvaluation(empathy, clarity, safety, social_helpfulness, feedback)
