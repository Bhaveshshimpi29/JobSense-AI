import pandas as pd

# Load cleaned dataset
def load_data():
    return pd.read_csv("data/cleaned/cleaned_jobs.csv")


# -------------------------------------------------
# DATASET OVERVIEW
# -------------------------------------------------
def dataset_overview(df):
    print("=" * 60)
    print("DATASET OVERVIEW")
    print("=" * 60)

    print(f"Rows    : {df.shape[0]}")
    print(f"Columns : {df.shape[1]}")

    print("\nColumn Names:")
    print(df.columns.tolist())

    print("\nData Types:")
    print(df.dtypes)


# -------------------------------------------------
# MISSING VALUE ANALYSIS
# -------------------------------------------------
def missing_values(df):
    print("\n" + "=" * 60)
    print("MISSING VALUE ANALYSIS")
    print("=" * 60)

    missing = df.isnull().sum()
    missing = missing[missing > 0]

    if len(missing) == 0:
        print("No Missing Values Found.")
        return

    missing_percent = (missing / len(df)) * 100

    summary = pd.DataFrame({
        "Missing Values": missing,
        "Percentage": missing_percent.round(2)
    })

    print(summary.sort_values("Missing Values", ascending=False))


# -------------------------------------------------
# SUMMARY STATISTICS
# -------------------------------------------------
def summary_statistics(df):
    print("\n" + "=" * 60)
    print("SUMMARY STATISTICS")
    print("=" * 60)

    print(f"Total Jobs        : {len(df):,}")
    print(f"Unique Companies  : {df['company_name'].nunique():,}")
    print(f"Unique Job Titles : {df['title'].nunique():,}")

    salary = df["normalized_salary"].dropna()

    if len(salary) > 0:
        print(f"\nAverage Salary : ${salary.mean():,.2f}")
        print(f"Median Salary  : ${salary.median():,.2f}")
        print(f"Minimum Salary : ${salary.min():,.2f}")
        print(f"Maximum Salary : ${salary.max():,.2f}")
    else:
        print("\nSalary data not available.")


# -------------------------------------------------
# MAIN
# -------------------------------------------------
def main():
    df = load_data()

    dataset_overview(df)
    missing_values(df)
    summary_statistics(df)


if __name__ == "__main__":
    main()