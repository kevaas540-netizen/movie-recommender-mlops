from contextlib import asynccontextmanager

from fastapi import FastAPI, HTTPException, Query
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import FileResponse
from fastapi.staticfiles import StaticFiles

from src.models.recommender import MovieRecommender
from src.utils.config import MODEL_PATH
from src.utils.logger import get_logger


logger = get_logger(__name__)
recommender: MovieRecommender | None = None


@asynccontextmanager
async def lifespan(app: FastAPI):
    global recommender
    if not MODEL_PATH.exists():
        logger.warning("No existe el modelo en %s. Ejecuta el pipeline primero.", MODEL_PATH)
    else:
        recommender = MovieRecommender()
        logger.info("Recomendador cargado correctamente.")
    yield


app = FastAPI(
    title="Movie Recommender API",
    description="API sencilla para recomendar peliculas similares usando TF-IDF y cosine similarity.",
    version="1.0.0",
    lifespan=lifespan,
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.mount("/static", StaticFiles(directory="src/frontend/static"), name="static")


@app.get("/")
def home():
    return FileResponse("src/frontend/index.html")


@app.get("/health")
def health() -> dict:
    return {
        "status": "ok" if recommender is not None else "model_not_loaded",
        "model_path": str(MODEL_PATH),
    }


@app.get("/recommend")
def recommend(
    movie: str = Query(..., min_length=1, description="Nombre de pelicula, por ejemplo Batman"),
    top_k: int = Query(5, ge=1, le=10, description="Numero de recomendaciones"),
) -> dict:
    if recommender is None:
        raise HTTPException(
            status_code=503,
            detail="Modelo no cargado. Ejecuta python -m src.pipeline antes de iniciar la API.",
        )

    result = recommender.recommend(movie_name=movie, top_k=top_k)
    if not result["recommendations"]:
        raise HTTPException(status_code=404, detail=result["message"])

    return result


@app.get("/movies")
def list_movies(limit: int = Query(20, ge=1, le=100)) -> dict:
    if recommender is None:
        raise HTTPException(status_code=503, detail="Modelo no cargado.")

    movies = recommender.movies[["movieId", "title", "genres"]].head(limit)
    return {"movies": movies.to_dict(orient="records")}
