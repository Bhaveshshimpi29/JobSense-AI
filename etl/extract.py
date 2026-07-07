import pandas as pd


class DataExtractor:
    """
    Loads the LinkedIn job postings dataset.
    """

    def __init__(self, file_path: str):
        self.file_path = file_path

    def load_data(self) -> pd.DataFrame:

        try:
            df = pd.read_csv(self.file_path)

            print("=" * 60)
            print("DATASET LOADED SUCCESSFULLY")
            print("=" * 60)

            print(f"Rows    : {df.shape[0]:,}")
            print(f"Columns : {df.shape[1]}")

            return df

        except Exception as e:
            print(e)
            return None