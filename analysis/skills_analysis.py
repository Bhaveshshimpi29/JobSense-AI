from __future__ import annotations

from collections import Counter

import pandas as pd


def top_skills(df: pd.DataFrame, column: str = "skills", top_n: int = 10) -> list[tuple[str, int]]:
    """Extract and rank the most common skills from a skills column."""
    if column not in df.columns:
        return []

    skill_counter: Counter[str] = Counter()
    for value in df[column].dropna():
        if isinstance(value, str):
            for skill in value.split(","):
                cleaned = skill.strip().lower()
                if cleaned:
                    skill_counter[cleaned] += 1

    return skill_counter.most_common(top_n)
