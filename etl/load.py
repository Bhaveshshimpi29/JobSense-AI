import os
import pandas as pd


class DataLoader:
    """
    Saves the cleaned dataset.
    """

    def __init__(self, output_path: str):
        self.output_path = output_path

    def save_data(self, df: pd.DataFrame):

        try:
            # Create folder if it doesn't exist
            os.makedirs(os.path.dirname(self.output_path), exist_ok=True)

            # Save CSV
            df.to_csv(self.output_path, index=False)

            print("\n" + "=" * 60)
            print("DATASET SAVED SUCCESSFULLY")
            print("=" * 60)
            print(f"Saved to : {self.output_path}")

        except Exception as e:
            print(f"Error saving dataset: {e}")