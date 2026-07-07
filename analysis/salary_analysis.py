from __future__ import annotations

import pandas as pd


def salary_insights(df: pd.DataFrame) -> dict[str, float | int]:
    """Provide basic salary-related insights from the dataframe."""
    if "salary" not in df.columns:
        return {"message": "No salary column available"}

    salary_series = pd.to_numeric(df["salary"], errors="coerce")
    return {
        "average_salary": round(float(salary_series.mean()), 2),
        "median_salary": round(float(salary_series.median()), 2),
        "max_salary": round(float(salary_series.max()), 2),
    }
