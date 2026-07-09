import pandas as pd
import matplotlib.pyplot as plt
from pathlib import Path
from collections import Counter
import re
import numpy as np 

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



def top_job_titles(df):
    print("\nGenerating Top Job Titles chart...")

    top_titles = (
        df["title"]
        .value_counts()
        .head(10)
        .sort_values()
    )

    Path("visuals").mkdir(exist_ok=True)

    plt.figure(figsize=(10, 6))

    top_titles.plot(kind="barh")

    plt.title("Top 10 Most Common Job Titles")
    plt.xlabel("Number of Job Postings")
    plt.ylabel("Job Title")

    plt.tight_layout()

    plt.savefig("visuals/top_job_titles.png")

    plt.show()

    print("Saved: visuals/top_job_titles.png")  


def salary_distribution(df):
    print("\nGenerating Salary Distribution chart...")

    salary = df["normalized_salary"].dropna()

    # Remove unrealistic salaries
    salary = salary[(salary > 0) & (salary < 300000)]

    plt.figure(figsize=(10,6))

    plt.hist(
    salary,
    bins=40,
    edgecolor="black",
    linewidth=1,
    rwidth=0.95
)

    plt.title("Salary Distribution")
    plt.xlabel("Salary (USD)")
    plt.ylabel("Number of Jobs")

    plt.tight_layout()

    plt.savefig("visuals/salary_distribution.png")

    plt.show()

    print("Saved: visuals/salary_distribution.png")   

def top_companies(df):
    print("\nGenerating Top Companies chart...")

    top = df["company_name"].value_counts().head(10)

    plt.figure(figsize=(10,6))
    top.sort_values().plot(kind="barh")

    plt.title("Top 10 Hiring Companies")
    plt.xlabel("Number of Job Postings")
    plt.ylabel("Company")

    plt.tight_layout()
    plt.savefig("visuals/top_companies.png")
    plt.show()

    print("Saved: visuals/top_companies.png")


def remote_jobs(df):
    print("\nGenerating Remote vs On-site chart...")

    remote = df["remote_allowed"].fillna(0)

    # Replace numeric values with labels
    remote = remote.map({
        0: "On-site",
        1: "Remote"
    })

    counts = remote.value_counts()

    plt.figure(figsize=(7,7))

    plt.pie(
    counts,
    labels=counts.index,
    autopct="%1.1f%%",
    startangle=90,
    colors=["#4E79A7", "#F28E2B"]
)

    plt.title("Remote vs On-site Jobs")

    plt.tight_layout()

    plt.savefig("visuals/remote_jobs.png")

    plt.show()

    print("Saved: visuals/remote_jobs.png")

def experience_level(df):
    exp = df["formatted_experience_level"].dropna()

    exp.value_counts().plot(
        kind="bar",
        figsize=(10,5)
    )

    plt.title("Experience Level Distribution")
    plt.xlabel("Experience Level")
    plt.ylabel("Jobs")

    plt.tight_layout()
    plt.savefig("visuals/experience_level.png")
    plt.show()    

def salary_by_experience(df):
    print("\nGenerating Average Salary by Experience chart...")

    data = df.dropna(subset=[
        "formatted_experience_level",
        "normalized_salary"
    ])

    # Remove unrealistic salaries
    data = data[
        (data["normalized_salary"] > 0) &
        (data["normalized_salary"] < 300000)
    ]

    avg_salary = (
        data.groupby("formatted_experience_level")["normalized_salary"]
        .mean()
        .sort_values()
    )

    plt.figure(figsize=(10,6))

    plt.barh(
        avg_salary.index,
        avg_salary.values
    )

    plt.title("Average Salary by Experience Level")
    plt.xlabel("Average Salary (USD)")
    plt.ylabel("Experience Level")

    offset = avg_salary.max() * 0.01

    for i, value in enumerate(avg_salary.values):
        plt.text(
        value + offset,
        i,
        f"${value:,.0f}",
        va="center",
        fontsize=10
    )

    plt.xlim(0, avg_salary.max() * 1.15)

    plt.tight_layout()

    plt.savefig("visuals/salary_by_experience.png")

    plt.show()

    print("Saved: visuals/salary_by_experience.png")


def top_skills(df):
    print("\nGenerating Top Technical Skills chart...")

    TECH_SKILLS = [
        "Python", "SQL", "Power BI", "Excel", "Tableau",
        "Pandas", "NumPy", "AWS", "Azure", "Spark",
        "Hadoop", "Git", "Docker", "Kubernetes",
        "TensorFlow", "PyTorch", "Scikit-learn",
        "Machine Learning", "Deep Learning",
        "Oracle", "MySQL", "PostgreSQL", "MongoDB",
        "Java", "C++", "C#", "R", "Linux",
        "ETL", "Data Analysis", "Data Visualization",
        "Business Analysis", "Statistics",
        "Power Query", "DAX",
        "Snowflake", "Databricks",
        "Apache Spark", "Hive",
        "Scala", "Kafka", "Airflow",
        "Excel VBA", "Matplotlib",
        "Seaborn", "Plotly"
    ]

    # -------------------------------------
    # Combine text from all useful columns
    # -------------------------------------

    text = ""

    text_columns = [
        "title",
        "description",
        "skills_desc"
    ]

    for col in text_columns:
        if col in df.columns:
            text += " ".join(
                df[col]
                .fillna("")
                .astype(str)
                .tolist()
            ).lower()

    # -------------------------------------
    # Count skill occurrences
    # -------------------------------------

    skill_counter = Counter()

    for skill in TECH_SKILLS:

        pattern = r"\b" + re.escape(skill.lower()) + r"\b"

        count = len(re.findall(pattern, text))

        if count > 0:
            skill_counter[skill] = count

    top = skill_counter.most_common(20)

    skills = [item[0] for item in top]
    counts = [item[1] for item in top]

    # -------------------------------------
    # Plot
    # -------------------------------------

    plt.figure(figsize=(15, 9))

    colors = plt.cm.Blues(np.linspace(0.25, 1.0, len(skills)))

    

    bars = plt.barh(
        skills[::-1],
        counts[::-1],
        color=colors,
        edgecolor="black",
        linewidth=0.8
    )

    plt.title(
        "Top 20 Technical Skills Required by Employers",
        fontsize=20,
        fontweight="bold",
        pad=20
    )

    plt.suptitle(
        f"Based on {len(df):,} Job Postings",
        fontsize=13,
        color="#4F4F4F",
        y=0.89
    )

    plt.xlabel(
        "Number of Job Mentions",
        fontsize=13,
        fontweight="bold"
    )

    plt.ylabel("")

    plt.xticks(fontsize=11)
    plt.yticks(fontsize=12)

    plt.grid(
        axis="x",
        linestyle="--",
        alpha=0.3
    )

    ax = plt.gca()

    ax.spines["top"].set_visible(False)
    ax.spines["right"].set_visible(False)

    max_count = max(counts)

    for bar in bars:

        width = bar.get_width()

        percentage = (width / len(df)) * 100

        plt.text(
            width + max_count * 0.01,
            bar.get_y() + bar.get_height() / 2,
            f"{width:,} ({percentage:.1f}%)",
            va="center",
            fontsize=10,
            fontweight="bold"
        )

    plt.xlim(0, max_count * 1.20)

    plt.subplots_adjust(
        left=0.28,
        right=0.95,
        top=0.88,
        bottom=0.08
    )

    plt.savefig(
        "visuals/top_skills.png",
        dpi=300,
        bbox_inches="tight"
    )

    print("Saved: visuals/top_skills.png")

    plt.show()
def filter_data_jobs(df):
    keywords = (
        "Data|Analyst|Analytics|Business Analyst|"
        "Data Scientist|Data Engineer|BI|Power BI|SQL"
    )

    filtered = df[
        df["title"].str.contains(
            keywords,
            case=False,
            na=False
        )
    ]

    print(f"\nFiltered Jobs: {len(filtered):,}")

    return filtered    
def main():
    df = load_data()
    df = filter_data_jobs(df)

    print("\nNumber of filtered jobs:", len(df))

    print("\nFirst 20 Job Titles:")
    print(df["title"].head(20).tolist())

    print("\nFirst 5 Skills:")
    print(df["skills_desc"].head(5).tolist())

    dataset_overview(df)
    missing_values(df)
    summary_statistics(df)
    top_job_titles(df)
    salary_distribution(df)
    top_companies(df)
    remote_jobs(df)
    experience_level(df)
    top_skills(df)
    salary_by_experience(df)
    df = load_data()
    df = filter_data_jobs(df)
    


if __name__ == "__main__":
    main()