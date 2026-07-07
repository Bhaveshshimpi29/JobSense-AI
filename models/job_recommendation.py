from __future__ import annotations

from typing import Iterable


def recommend_jobs(job_titles: Iterable[str], preferred_keywords: Iterable[str]) -> list[str]:
    """Return a simple ranked list of job titles matching preferred keywords."""
    keywords = {keyword.strip().lower() for keyword in preferred_keywords if str(keyword).strip()}
    scored = []
    for title in job_titles:
        title_text = str(title).lower()
        score = sum(1 for keyword in keywords if keyword in title_text)
        if score:
            scored.append((score, str(title)))
    scored.sort(reverse=True)
    return [title for _, title in scored]
