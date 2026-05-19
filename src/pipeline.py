from src.data.ingest import download_movielens
from src.data.preprocess import preprocess_movies
from src.models.train import train_recommender
from src.utils.logger import get_logger


logger = get_logger(__name__)


def main() -> None:
    logger.info("Iniciando pipeline de recomendacion...")
    download_movielens()
    preprocess_movies()
    train_recommender()
    logger.info("Pipeline terminado.")


if __name__ == "__main__":
    main()
