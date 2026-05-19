# Movie Recommender - Proyecto ML Engineering

Proyecto completo de sistema de recomendacion de peliculas. Es una implementacion sencilla pero realista: descarga datos de MovieLens, limpia la informacion, entrena un recomendador content-based, guarda el artefacto con `joblib`, expone una API con FastAPI y ofrece un frontend web simple.

## Stack

- Python
- Pandas
- Scikit-learn
- FastAPI
- HTML/CSS/JS
- Docker

## Que recomienda

El sistema recomienda peliculas similares usando:

- titulo limpio de la pelicula
- generos de MovieLens
- `TfidfVectorizer`
- `cosine_similarity`
- busqueda aproximada con `difflib`

No usa deep learning porque la idea es que sea facil de explicar en una entrevista.

## Estructura

```text
movie-recommender-mlops/
│
├── data/
│   ├── raw/                 # Dataset original descargado
│   └── processed/           # Dataset limpio
├── notebooks/               # Espacio para analisis exploratorio
├── artifacts/               # Modelo y matriz de similitud
├── src/
│   ├── data/
│   │   ├── ingest.py        # Descarga MovieLens o crea fallback
│   │   └── preprocess.py    # Limpieza de titulos y generos
│   ├── models/
│   │   ├── train.py         # Entrena TF-IDF + similitud coseno
│   │   └── recommender.py   # Logica para recomendar peliculas
│   ├── api/
│   │   └── main.py          # Endpoints FastAPI
│   ├── frontend/
│   │   ├── index.html       # Interfaz web
│   │   └── static/
│   │       ├── app.js       # Llamadas al backend
│   │       └── styles.css   # Estilos sencillos
│   └── utils/
│       ├── config.py        # Rutas del proyecto
│       └── logger.py        # Logs basicos
│
├── requirements.txt
├── Dockerfile
├── docker-compose.yml
└── README.md
```

## Como correr localmente

Recomendado: Python 3.11.

```powershell
cd movie-recommender-mlops
py -3.11 -m venv .venv
.\.venv\Scripts\Activate.ps1
pip install -r requirements.txt
```

Ejecutar pipeline:

```powershell
python -m src.pipeline
```

Levantar API:

```powershell
uvicorn src.api.main:app --host 127.0.0.1 --port 8000
```

Abrir frontend:

```powershell
start http://127.0.0.1:8000
```

Abrir documentacion de API:

```powershell
start http://127.0.0.1:8000/docs
```

## Docker

Con Docker Compose:

```powershell
docker compose up --build
```

El contenedor ejecuta el pipeline y luego levanta la API. Esto permite que `data/` y `artifacts/` se regeneren si estan vacios.

Despues abre:

```text
http://127.0.0.1:8000
```

## Endpoints

### Health

```http
GET /health
```

Respuesta:

```json
{
  "status": "ok",
  "model_path": "/app/artifacts/recommender.joblib"
}
```

### Recomendaciones

```http
GET /recommend?movie=Batman&top_k=5
```

Ejemplo con PowerShell:

```powershell
Invoke-RestMethod "http://127.0.0.1:8000/recommend?movie=Batman&top_k=5"
```

Respuesta esperada:

```json
{
  "query": "Batman",
  "matched_movie": "Batman Begins",
  "recommendations": [
    {
      "movieId": 58559,
      "title": "Dark Knight, The (2008)",
      "clean_title": "Dark Knight, The",
      "genres": "Action|Crime|Drama|IMAX",
      "similarity_score": 0.77
    }
  ],
  "message": "ok"
}
```

### Lista de peliculas

```http
GET /movies?limit=20
```

## Flujo del proyecto

1. `src/data/ingest.py` descarga MovieLens small desde GroupLens. Si no hay internet, crea un dataset pequeno de respaldo.
2. `src/data/preprocess.py` limpia titulos, prepara generos y crea una columna `content`.
3. `src/models/train.py` entrena el vectorizador TF-IDF y calcula la matriz de similitud.
4. `src/models/recommender.py` carga el artefacto y devuelve peliculas similares.
5. `src/api/main.py` expone endpoints REST y sirve el frontend.
6. `src/frontend/` permite escribir una pelicula y ver recomendaciones en una UI sencilla.

## Ideas para mejorar despues

- combinar contenido con ratings reales
- agregar posters usando una API externa
- guardar metricas simples de consultas
- agregar tests unitarios
- desplegar en Render, Railway o Fly.io
