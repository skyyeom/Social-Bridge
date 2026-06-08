from __future__ import annotations

from dataclasses import dataclass
from typing import List

from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

@dataclass
class Resource:
    title: str
    content: str
    tags: List[str]

DEFAULT_RESOURCES = [
    Resource(
        "Gentle Small Talk Ladder",
        "Start with low-risk comments, ask one follow-up question, share one small personal detail, then close politely.",
        ["small talk", "conversation", "social anxiety"],
    ),
    Resource(
        "Loneliness Reframe",
        "Loneliness is a signal for connection, not evidence that the person is unwanted. Focus on one reachable interaction.",
        ["loneliness", "reframing"],
    ),
    Resource(
        "Role-play Feedback Rule",
        "Feedback should validate effort first, identify one strength, then suggest one concrete next step.",
        ["role play", "feedback"],
    ),
    Resource(
        "Safe Support Boundary",
        "The agent should not diagnose. It can encourage professional help, emergency support, and trusted people for high-risk situations.",
        ["safety", "mental health"],
    ),
    Resource(
        "Friendship Initiation Plan",
        "Choose a repeated low-pressure setting, prepare two context-based questions, and follow up within 24 hours if the interaction went well.",
        ["friendship", "planning"],
    ),
]

class KnowledgeBase:
    def __init__(self, resources: List[Resource] | None = None) -> None:
        self.resources = resources or DEFAULT_RESOURCES
        self.vectorizer = TfidfVectorizer(stop_words="english")
        self.matrix = self.vectorizer.fit_transform([r.content + " " + " ".join(r.tags) for r in self.resources])

    def retrieve(self, query: str, top_k: int = 2) -> List[Resource]:
        q = self.vectorizer.transform([query])
        sims = cosine_similarity(q, self.matrix).flatten()
        idxs = sims.argsort()[::-1][:top_k]
        return [self.resources[i] for i in idxs if sims[i] > 0]
