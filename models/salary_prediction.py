from __future__ import annotations


def predict_salary_experience(experience_years: float) -> float:
    """Return a simple heuristic salary estimate based on years of experience."""
    return round(50000 + (experience_years * 4000), 2)
