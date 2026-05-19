const input = document.querySelector("#movieInput");
const button = document.querySelector("#recommendButton");
const statusText = document.querySelector("#statusText");
const results = document.querySelector("#results");
const matchedMovie = document.querySelector("#matchedMovie");

function renderRecommendations(data) {
    matchedMovie.textContent = `Coincidencia: ${data.matched_movie}`;
    results.innerHTML = "";

    data.recommendations.forEach((movie) => {
        const card = document.createElement("article");
        card.className = "movie-card";

        card.innerHTML = `
            <div>
                <h3 class="movie-title">${movie.title}</h3>
                <p class="genres">${movie.genres.replaceAll("|", " · ")}</p>
            </div>
            <span class="score">score ${movie.similarity_score}</span>
        `;

        results.appendChild(card);
    });
}

async function getRecommendations() {
    const movie = input.value.trim();
    if (!movie) {
        statusText.textContent = "Escribe el nombre de una pelicula.";
        return;
    }

    button.disabled = true;
    statusText.textContent = "Buscando recomendaciones...";
    matchedMovie.textContent = "";
    results.innerHTML = "";

    try {
        const response = await fetch(`/recommend?movie=${encodeURIComponent(movie)}&top_k=5`);
        const data = await response.json();

        if (!response.ok) {
            throw new Error(data.detail || "No se pudieron obtener recomendaciones.");
        }

        renderRecommendations(data);
        statusText.textContent = "Listo. Estas son peliculas similares.";
    } catch (error) {
        statusText.textContent = error.message;
    } finally {
        button.disabled = false;
    }
}

button.addEventListener("click", getRecommendations);
input.addEventListener("keydown", (event) => {
    if (event.key === "Enter") {
        getRecommendations();
    }
});
