import joblib
import pandas as pd
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

from src.utils.config import MODEL_PATH, PROCESSED_MOVIES_PATH
from src.utils.logger import get_logger


logger = get_logger(__name__)


def train_recommender() -> dict:
    movies = pd.read_csv(PROCESSED_MOVIES_PATH)

    vectorizer = TfidfVectorizer(stop_words="english", ngram_range=(1, 2))
    tfidf_matrix = vectorizer.fit_transform(movies["content"])
    similarity_matrix = cosine_similarity(tfidf_matrix)

    artifact = {
        "movies": movies,
        "vectorizer": vectorizer,
        "similarity_matrix": similarity_matrix,
    }

    MODEL_PATH.parent.mkdir(parents=True, exist_ok=True)
    joblib.dump(artifact, MODEL_PATH)

    logger.info("Modelo guardado en: %s", MODEL_PATH)
    logger.info("Peliculas disponibles: %s", len(movies))
    return artifact


def main() -> None:
    train_recommender()


if __name__ == "__main__":
    main()
