from __future__ import annotations

from models.skill_gap import find_skill_gaps


def match_resume(required_skills: list[str], candidate_skills: list[str]) -> list[str]:
    return find_skill_gaps(required_skills, candidate_skills)


if __name__ == "__main__":
    print(match_resume(["python", "sql"], ["python"]))
