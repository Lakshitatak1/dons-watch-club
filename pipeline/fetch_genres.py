import os

import httpx
from dotenv import load_dotenv

load_dotenv()

API_KEY = os.getenv("TMDB_API_KEY")
BASE_URL = "https://api.themoviedb.org/3"


def get_genres(media_type: str) -> list[dict]:
    """Fetch the genre list for 'movie' or 'tv' from TMDB."""
    response = httpx.get(
        f"{BASE_URL}/genre/{media_type}/list",
        params={"api_key": API_KEY},
        timeout=10,
    )
    response.raise_for_status()
    return response.json()["genres"]

def get_genre_map(media_type: str) -> dict[int, str]:
    """Fetch the genre list for 'movie' or 'tv' from TMDB and return a mapping of genre IDs to names."""
    genres = get_genres(media_type)
    return {genre["id"]: genre["name"] for genre in genres}


if __name__ == "__main__":
    if not API_KEY:
        raise SystemExit("TMDB_API_KEY is missing. Check your .env file.")

    for media_type in ("movie", "tv"):
        genres = get_genres(media_type)
        print(f"\n{media_type.upper()} genres ({len(genres)}):")
        for genre in genres:
            print(f"  {genre['id']:>6}  {genre['name']}")
        movie_map = get_genre_map("movie")
        print("\nGenre 27 is:", movie_map[27])
