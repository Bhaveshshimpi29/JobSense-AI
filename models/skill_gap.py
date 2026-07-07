from __future__ import annotations

from typing import Iterable


def find_skill_gaps(required_skills: Iterable[str], candidate_skills: Iterable[str]) -> list[str]:
    """Return skills that appear in the requirement list but not the candidate list."""
    required = {skill.strip().lower() for skill in required_skills if str(skill).strip()}
    candidate = {skill.strip().lower() for skill in candidate_skills if str(skill).strip()}
    return sorted(required - candidate)
