from etl.extract import DataExtractor
from etl.transform import DataTransformer
from etl.load import DataLoader

INPUT_PATH = "data/raw/jobs/postings.csv"
OUTPUT_PATH = "data/cleaned/cleaned_jobs.csv"


def main():

    print("\n" + "=" * 60)
    print("JOBSENSE-AI ETL PIPELINE")
    print("=" * 60)

    # -------------------
    # Extract
    # -------------------
    extractor = DataExtractor(INPUT_PATH)
    df = extractor.load_data()

    if df is None:
        return

    # -------------------
    # Transform
    # -------------------
    transformer = DataTransformer(df)
    clean_df = transformer.clean_data()

    # -------------------
    # Load
    # -------------------
    loader = DataLoader(OUTPUT_PATH)
    loader.save_data(clean_df)

    # -------------------
    # Preview
    # -------------------
    print("\n" + "=" * 60)
    print("CLEAN DATA PREVIEW")
    print("=" * 60)

    print(clean_df.head())

    print("\nDataset Shape:", clean_df.shape)


if __name__ == "__main__":
    main()