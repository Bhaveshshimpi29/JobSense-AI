from __future__ import annotations

from analysis.eda import summarize_jobs
from utils.helper import load_jobs_data


def build_dashboard() -> dict[str, int | float]:
    df = load_jobs_data()
    return summarize_jobs(df)


if __name__ == "__main__":
    print(build_dashboard())
