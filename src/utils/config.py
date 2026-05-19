from pathlib import Path


BASE_DIR = Path(__file__).resolve().parents[2]

DATA_DIR = BASE_DIR / "data"
RAW_DIR = DATA_DIR / "raw"
PROCESSED_DIR = DATA_DIR / "processed"
ARTIFACTS_DIR = BASE_DIR / "artifacts"

MOVIELENS_URL = "https://files.grouplens.org/datasets/movielens/ml-latest-small.zip"
MOVIELENS_ZIP = RAW_DIR / "ml-latest-small.zip"
RAW_MOVIES_PATH = RAW_DIR / "ml-latest-small" / "movies.csv"
PROCESSED_MOVIES_PATH = PROCESSED_DIR / "movies_clean.csv"

MODEL_PATH = ARTIFACTS_DIR / "recommender.joblib"

DEFAULT_TOP_K = 5
