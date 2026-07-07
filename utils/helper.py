from __future__ import annotations

import pandas as pd

from .config import JOBS_CSV_PATH


def load_jobs_data() -> pd.DataFrame:
    """Load the primary jobs dataset from disk, falling back to a small sample if needed."""
    if not JOBS_CSV_PATH.exists() or JOBS_CSV_PATH.stat().st_size == 0:
        return pd.DataFrame(
            [
                {"title": "Data Analyst", "company": "Acme Corp", "location": "New York", "salary": 75000, "skills": "python,sql"},
                {"title": "Data Scientist", "company": "Globex", "location": "Remote", "salary": 95000, "skills": "python,statistics,machine learning"},
                {"title": "Software Engineer", "company": "Initech", "location": "Chicago", "salary": 110000, "skills": "python,java,aws"},
            ]
        )
    return pd.read_csv(JOBS_CSV_PATH)
