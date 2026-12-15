"""Pairwise image-prompt alignment, visual artifact penalty, and preference evaluator."""

from __future__ import annotations

from dataclasses import dataclass

SEVERITY_PENALTIES = {"minor": 0.4, "moderate": 1.0, "critical": 2.0}


@dataclass(frozen=True)
class ImageCandidate:
    model: str
    prompt_alignment: float  # 1..5
    aesthetics: float        # 1..5
    text_rendering: float    # 1..5
    artifacts: tuple[str, ...] = ()  # e.g. ("minor:blur", "critical:extra_hands")


def score_image_candidate(cand: ImageCandidate) -> float:
    for val in (cand.prompt_alignment, cand.aesthetics, cand.text_rendering):
        if not 1.0 <= val <= 5.0:
            raise ValueError("Scores must be within [1.0, 5.0]")
    base = 0.50 * cand.prompt_alignment + 0.30 * cand.aesthetics + 0.20 * cand.text_rendering
    penalty = 0.0
    for art in cand.artifacts:
        sev = art.split(":", 1)[0].strip().lower()
        penalty += SEVERITY_PENALTIES.get(sev, 0.5)
    return round(max(1.0, base - penalty), 3)


def compare_image_pair(prompt: str, a: ImageCandidate, b: ImageCandidate) -> dict:
    if not prompt.strip():
        raise ValueError("Prompt cannot be empty")
    sa = score_image_candidate(a)
    sb = score_image_candidate(b)
    winner = "TIE" if abs(sa - sb) < 0.05 else (a.model if sa > sb else b.model)
    return {"prompt": prompt, "scores": {a.model: sa, b.model: sb}, "winner": winner}
