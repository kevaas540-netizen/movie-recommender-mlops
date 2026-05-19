from difflib import get_close_matches

import joblib
import pandas as pd

from src.utils.config import DEFAULT_TOP_K, MODEL_PATH
from src.utils.logger import get_logger


logger = get_logger(__name__)


class MovieRecommender:
    def __init__(self, model_path=MODEL_PATH):
        artifact = joblib.load(model_path)
        self.movies: pd.DataFrame = artifact["movies"]
        self.similarity_matrix = artifact["similarity_matrix"]
        self.title_lookup = self.movies["clean_title"].str.lower().tolist()

    def find_movie_index(self, movie_name: str) -> tuple[int | None, str | None]:
        query = movie_name.strip().lower()

        exact_matches = self.movies[self.movies["clean_title"].str.lower() == query]
        if not exact_matches.empty:
            index = int(exact_matches.index[0])
            return index, None

        # Busqueda aproximada para cuando el usuario escribe solo una parte o con typo.
        close_matches = get_close_matches(query, self.title_lookup, n=1, cutoff=0.45)
        if close_matches:
            matched_title = close_matches[0]
            index = int(self.movies[self.movies["clean_title"].str.lower() == matched_title].index[0])
            return index, self.movies.loc[index, "clean_title"]

        partial_matches = self.movies[
            self.movies["clean_title"].str.lower().str.contains(query, regex=False, na=False)
        ]
        if not partial_matches.empty:
            index = int(partial_matches.index[0])
            return index, self.movies.loc[index, "clean_title"]

        return None, None

    def recommend(self, movie_name: str, top_k: int = DEFAULT_TOP_K) -> dict:
        index, matched_title = self.find_movie_index(movie_name)

        if index is None:
            logger.info("No se encontro pelicula para query: %s", movie_name)
            return {
                "query": movie_name,
                "matched_movie": None,
                "recommendations": [],
                "message": "No encontre esa pelicula. Prueba con Batman, Toy Story o Matrix.",
            }

        similarity_scores = list(enumerate(self.similarity_matrix[index]))
        similarity_scores = sorted(similarity_scores, key=lambda item: item[1], reverse=True)

        recommendations = []
        for movie_index, score in similarity_scores[1 : top_k + 1]:
            movie = self.movies.iloc[movie_index]
            recommendations.append(
                {
                    "movieId": int(movie["movieId"]),
                    "title": movie["title"],
                    "clean_title": movie["clean_title"],
                    "genres": movie["genres"],
                    "similarity_score": round(float(score), 4),
                }
            )

        return {
            "query": movie_name,
            "matched_movie": matched_title or self.movies.loc[index, "clean_title"],
            "recommendations": recommendations,
            "message": "ok",
        }
