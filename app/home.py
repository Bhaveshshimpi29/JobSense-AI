from __future__ import annotations

from utils.helper import load_jobs_data
from utils.logger import logger


def main() -> None:
    df = load_jobs_data()
    logger.info("Loaded %s jobs for the home screen", len(df))
    print(f"Loaded {len(df)} jobs successfully.")


if __name__ == "__main__":
    main()
