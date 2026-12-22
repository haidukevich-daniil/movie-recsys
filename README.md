# Movie Data Analysis

An analysis of MovieLens ratings combined with movie data from TMDB.

## What I did
- Explored 100,836 ratings from 610 users (`notebooks/csv_exploration.ipynb`)
- Collected data for 9,620 movies from the TMDB API into SQLite (`src/`)
- Analysed genres, people and profit (`notebooks/api_exploration.ipynb`)
- Compared MovieLens and TMDB ratings (`notebooks/full_exploration.ipynb`)

## Key findings
- MovieLens and TMDB ratings mostly agree (correlation 0.83, 1,294 movies)
- Longer movies tend to be rated somewhat higher (correlation about 0.33)
- Budget and revenue have very weak relationships with rating
- War, History and Documentary have the highest vote-weighted TMDB ratings,
  and Horror is among the lowest

## Project structure
- `src/` - TMDB API client, database functions and data collection
- `notebooks/` - analysis
- `data/raw/` - MovieLens dataset

## How to run
1. `pip install -r requirements.txt`
2. Create a `.env` file with `TMDB_READ_ACCESS_TOKEN=your_token`
3. `python -m src.main` (downloads only missing movies; the first run takes a while)
4. Open the notebooks with `jupyter lab`

## Limitations
- MovieLens is a small dataset with older ratings than the TMDB data
- Budget and revenue are not adjusted for inflation
- Only the director and top 5 actors are stored, and a director who also
  acts is counted only as director

## Next step
A movie recommendation system.

## Data
MovieLens ml-latest-small from GroupLens (Harper & Konstan, 2015).
This product uses the TMDB API but is not endorsed or certified by TMDB.