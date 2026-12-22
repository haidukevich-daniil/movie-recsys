import os
import sqlite3
import time

import requests as rq
import pandas as pd
from dotenv import load_dotenv

from src.tmdb_client import TMDBClient
from src.database import create_tables, save_movie, save_not_found

BASE_URL = "https://api.themoviedb.org/3"


def get_missing_ids():
    links = pd.read_csv("data/raw/ml-latest-small/links.csv")
    all_ids = set(links["tmdbId"].dropna().astype(int))

    connection = sqlite3.connect("data/movies.db")
    rows = connection.execute("""
        SELECT tmdb_id FROM movies
        UNION
        SELECT tmdb_id FROM not_found
    """).fetchall()
    connection.close()
    saved_ids = {row[0] for row in rows}

    return sorted(all_ids - saved_ids)


def is_404(tmdb_id, client):
    try:
        response = rq.get(
            f"{client.BASE_URL}/movie/{tmdb_id}",
            headers=client.headers,
            timeout=15,
        )
    except rq.exceptions.RequestException:
        return False  # couldn't reach TMDB, so we don't know

    return response.status_code == 404


def load_movie(tmdb_id, client):
    result = client.get_movie_details(tmdb_id)
    if result is None:
        return False
    details, genres = result

    cast = client.get_movie_credits(tmdb_id)
    if cast is None:
        return False

    save_movie(details, genres, cast)
    return True


def load_movies(tmdb_ids, client):
    saved = 0
    not_found = 0
    failed = 0

    for i, tmdb_id in enumerate(tmdb_ids, start=1):
        try:
            if load_movie(tmdb_id, client):
                saved += 1
            elif is_404(tmdb_id, client):
                save_not_found(tmdb_id)
                not_found += 1
            else:
                failed += 1
        except Exception as e:
            print(f"Unexpected error for {tmdb_id}: {e}")
            failed += 1

        if i % 100 == 0:
            print(f"Processed {i}/{len(tmdb_ids)} movies")

        time.sleep(0.25)

    print(f"Saved: {saved}, not found (404): {not_found}, other errors: {failed}")


def main():
    load_dotenv()
    token = os.getenv("TMDB_READ_ACCESS_TOKEN")
    if not token:
        raise SystemExit("TMDB_READ_ACCESS_TOKEN is missing in .env")

    create_tables()

    missing_ids = get_missing_ids()
    print(f"Movies to download: {len(missing_ids)}")

    if missing_ids:
        load_movies(missing_ids, TMDBClient(token, BASE_URL))


if __name__ == "__main__":
    main()