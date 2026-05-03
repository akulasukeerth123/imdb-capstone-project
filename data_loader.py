import csv
import gzip
import os
import urllib.request


DATA_DIR = "data"

TITLE_BASICS_URL = "https://datasets.imdbws.com/title.basics.tsv.gz"
TITLE_RATINGS_URL = "https://datasets.imdbws.com/title.ratings.tsv.gz"

TITLE_BASICS_PATH = os.path.join(DATA_DIR, "title.basics.tsv.gz")
TITLE_RATINGS_PATH = os.path.join(DATA_DIR, "title.ratings.tsv.gz")


_ratings_cache = None


def download_file(url, path):
    os.makedirs(DATA_DIR, exist_ok=True)

    if os.path.exists(path):
        print(f"Dataset already exists: {path}")
        return

    print(f"Downloading {url}...")
    urllib.request.urlretrieve(url, path)
    print(f"Download complete: {path}")


def download_datasets():
    """
    Downloads the IMDb title basics and ratings datasets if they are missing.
    """
    download_file(TITLE_BASICS_URL, TITLE_BASICS_PATH)
    download_file(TITLE_RATINGS_URL, TITLE_RATINGS_PATH)


def load_ratings_map():
    """
    Loads IMDb title ratings into a dictionary.

    Key:
        tconst

    Value:
        {
            averageRating: float,
            numVotes: int
        }
    """
    global _ratings_cache

    if _ratings_cache is not None:
        return _ratings_cache

    download_datasets()

    ratings = {}

    with gzip.open(TITLE_RATINGS_PATH, "rt", encoding="utf-8") as file:
        reader = csv.DictReader(file, delimiter="\t")

        for row in reader:
            try:
                ratings[row["tconst"]] = {
                    "averageRating": float(row["averageRating"]),
                    "numVotes": int(row["numVotes"])
                }
            except ValueError:
                continue

    _ratings_cache = ratings
    return ratings


def load_movie_records(limit=None):
    """
    Loads IMDb movie records and joins title data with rating data.

    Only records that satisfy the following conditions are kept:
    - titleType is movie
    - startYear is known
    - genres are known
    - rating information exists

    Each returned record contains:
    - tconst
    - primaryTitle
    - startYear
    - genres
    - averageRating
    - numVotes
    """
    download_datasets()

    ratings = load_ratings_map()
    records = []

    with gzip.open(TITLE_BASICS_PATH, "rt", encoding="utf-8") as file:
        reader = csv.DictReader(file, delimiter="\t")

        for row in reader:
            tconst = row["tconst"]

            if row["titleType"] != "movie":
                continue

            if row["startYear"] == "\\N":
                continue

            if row["genres"] == "\\N":
                continue

            if tconst not in ratings:
                continue

            record = {
                "tconst": tconst,
                "primaryTitle": row["primaryTitle"],
                "startYear": row["startYear"],
                "genres": [genre.strip() for genre in row["genres"].split(",")],
                "averageRating": ratings[tconst]["averageRating"],
                "numVotes": ratings[tconst]["numVotes"]
            }

            records.append(record)

            if limit is not None and len(records) >= limit:
                break

    return records