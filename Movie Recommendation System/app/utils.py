import requests
import os
from urllib.parse import quote_plus
import streamlit as st

# OMDB API Base URL
BASE_URL = "http://www.omdbapi.com/"
DEFAULT_POSTER = "https://via.placeholder.com/500x750/111111/FFFFFF/?text=No+Poster+Available"


def get_omdb_key():
    """Get OMDB API key from Streamlit secrets or environment variables."""
    try:
        return st.secrets.get("OMDB_API_KEY", os.environ.get("OMDB_API_KEY", ""))
    except Exception:
        return os.environ.get("OMDB_API_KEY", "")


def fetch_poster(movie_title, imdb_id=None):
    """
    Fetches the poster for a movie from OMDB API.
    Uses movie_title to search if imdb_id is not provided or invalid.
    Falls back to a default poster if API fails or key is missing.
    """
    OMDB_API_KEY = get_omdb_key()
    if not OMDB_API_KEY:
        return DEFAULT_POSTER

    try:
        # Convert to string and strip if present
        imdb_id_str = str(imdb_id).strip() if imdb_id is not None else ""
        
        # Only query OMDB by ID if it looks like a valid IMDb ID (starts with 'tt')
        if imdb_id_str.startswith("tt"):
            url = f"{BASE_URL}?apikey={OMDB_API_KEY}&i={quote_plus(imdb_id_str)}"
            response = requests.get(url, timeout=5)
            if response.status_code == 200:
                data = response.json()
                poster = data.get("Poster")
                if poster and poster != "N/A":
                    return poster

        # Fallback to search by title
        search_url = f"{BASE_URL}?apikey={OMDB_API_KEY}&t={quote_plus(str(movie_title))}"
        response = requests.get(search_url, timeout=5)
        if response.status_code == 200:
            data = response.json()
            if data.get("Response", "False") == "True":
                poster = data.get("Poster")
                if poster and poster != "N/A":
                    return poster
    except Exception as e:
        print(f"Error fetching poster: {e}")

    return DEFAULT_POSTER


def get_trending_movies(time_window="week"):
    """
    Returns trending movies list with actual posters fetched from OMDB.
    """
    trending = _mock_trending_movies()
    for movie in trending:
        poster = fetch_poster(movie["title"])
        if poster and poster != DEFAULT_POSTER:
            movie["poster"] = poster
    return trending

def _mock_trending_movies():
    """Mock trending movies when a real trending feed is not available."""
    return [
        {"title": "The Dark Knight", "poster": DEFAULT_POSTER, "rating": 9.0, "overview": "Batman faces the Joker."},
        {"title": "Inception", "poster": DEFAULT_POSTER, "rating": 8.8, "overview": "A thief who steals corporate secrets through the use of dream-sharing technology."},
        {"title": "Interstellar", "poster": DEFAULT_POSTER, "rating": 8.6, "overview": "A team of explorers travel through a wormhole in space."},
        {"title": "The Matrix", "poster": DEFAULT_POSTER, "rating": 8.7, "overview": "A computer hacker learns from mysterious rebels about the true nature of his reality."}
    ]

