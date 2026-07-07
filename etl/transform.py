import pandas as pd


class DataTransformer:
    """
    Cleans and prepares the LinkedIn job postings dataset.
    """

    def __init__(self, df: pd.DataFrame):
        self.df = df.copy()

    def clean_data(self) -> pd.DataFrame:

        print("\nCleaning Dataset...\n")

        # Keep only important columns
        columns = [
            "job_id",
            "company_name",
            "title",
            "description",
            "location",
            "formatted_work_type",
            "formatted_experience_level",
            "work_type",
            "remote_allowed",
            "min_salary",
            "med_salary",
            "max_salary",
            "normalized_salary",
            "skills_desc"
        ]

        self.df = self.df[columns]

        # Remove duplicate jobs
        self.df.drop_duplicates(subset="job_id", inplace=True)

        # Remove rows without title
        self.df.dropna(subset=["title"], inplace=True)

        # Fill missing values
        self.df["company_name"] = self.df["company_name"].fillna("Unknown")
        self.df["location"] = self.df["location"].fillna("Unknown")
        self.df["skills_desc"] = self.df["skills_desc"].fillna("Not Available")

        print("Cleaning Completed")
        print(f"Remaining Rows : {len(self.df):,}")

        return self.df