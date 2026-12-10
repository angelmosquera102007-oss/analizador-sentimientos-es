"""Analizador de sentimientos en español basado en léxico de polaridad."""

from __future__ import annotations

import json
from dataclasses import dataclass
from importlib import resources
from typing import Dict

from .preprocessing import tokenize

NEGATORS = {"no", "nunca", "jamas", "tampoco", "ni"}
INTENSIFIERS = {"muy": 1.5, "demasiado": 1.6, "sumamente": 1.7, "bastante": 1.3}
ATTENUATORS = {"poco": 0.5, "algo": 0.6, "medio": 0.6}

POSITIVE_THRESHOLD = 0.15
NEGATIVE_THRESHOLD = -0.15


@dataclass
class SentimentResult:
    text: str
    score: float
    label: str


class SentimentAnalyzer:
    def __init__(self, lexicon_path: str | None = None) -> None:
        self.lexicon: Dict[str, float] = self._load_lexicon(lexicon_path)

    @staticmethod
    def _load_lexicon(lexicon_path: str | None) -> Dict[str, float]:
        if lexicon_path:
            with open(lexicon_path, "r", encoding="utf-8") as fh:
                return json.load(fh)
        with resources.files("sentiment_es.data").joinpath(
            "lexicon_es.json"
        ).open("r", encoding="utf-8") as fh:
            return json.load(fh)

    def analyze(self, text: str) -> SentimentResult:
        tokens = tokenize(text)
        score = 0.0
        negate = False
        modifier = 1.0

        for token in tokens:
            if token in NEGATORS:
                negate = True
                continue
            if token in INTENSIFIERS:
                modifier = INTENSIFIERS[token]
                continue
            if token in ATTENUATORS:
                modifier = ATTENUATORS[token]
                continue

            if token in self.lexicon:
                value = self.lexicon[token] * modifier
                if negate:
                    value = -value
                score += value
                negate = False
                modifier = 1.0

        token_count = max(len(tokens), 1)
        normalized_score = max(min(score / token_count * 3, 1.0), -1.0)

        if normalized_score >= POSITIVE_THRESHOLD:
            label = "positivo"
        elif normalized_score <= NEGATIVE_THRESHOLD:
            label = "negativo"
        else:
            label = "neutro"

        return SentimentResult(text=text, score=round(normalized_score, 2), label=label)
