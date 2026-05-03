import heapq
from collections import defaultdict


def normalize_genre(genre):
    return genre.strip()


def normalize_year(year):
    return str(year).strip()


def movie_sort_key(movie):
    """
    Sorts movies by:
    1. Higher rating
    2. Higher vote count
    3. Title alphabetically
    """
    return (
        -movie["averageRating"],
        -movie["numVotes"],
        movie["primaryTitle"]
    )


def format_movie(movie):
    """
    Keeps only the fields needed for output comparison and display.
    """
    return {
        "tconst": movie["tconst"],
        "primaryTitle": movie["primaryTitle"],
        "startYear": movie["startYear"],
        "averageRating": movie["averageRating"],
        "numVotes": movie["numVotes"]
    }


def baseline_top_k_search(records, genre, year, k=10):
    """
    Baseline approach:
    - Scan every movie record.
    - Filter by genre and year.
    - Sort all matching movies by rating.
    - Return the top K.

    Time complexity:
    O(n + m log m)

    n = total number of records
    m = number of matching records
    """
    genre = normalize_genre(genre)
    year = normalize_year(year)

    matches = []

    for record in records:
        if record["startYear"] == year and genre in record["genres"]:
            matches.append(record)

    matches.sort(key=movie_sort_key)

    return [format_movie(movie) for movie in matches[:k]]


def build_top_k_index(records, top_k_capacity=50):
    """
    Optimized approach:
    Builds a hash-based index where each key is:

        (genre, year)

    Each key stores a heap containing the best movies for that genre-year pair.

    The heap keeps only the top_k_capacity movies for each key, which avoids
    storing and sorting every matching movie during query time.

    Time complexity:
    O(n * g * log K)

    n = total records
    g = number of genres per movie
    K = top_k_capacity
    """
    heap_index = defaultdict(list)

    for record in records:
        year = record["startYear"]

        for genre in record["genres"]:
            key = (genre, year)

            heap_item = (
                record["averageRating"],
                record["numVotes"],
                record["tconst"],
                record
            )

            heap = heap_index[key]

            if len(heap) < top_k_capacity:
                heapq.heappush(heap, heap_item)
            else:
                if heap_item > heap[0]:
                    heapq.heapreplace(heap, heap_item)

    sorted_index = {}

    for key, heap in heap_index.items():
        movies = [item[3] for item in heap]
        movies.sort(key=movie_sort_key)
        sorted_index[key] = movies

    return sorted_index


def optimized_top_k_search(index, genre, year, k=10):
    """
    Optimized query:
    - Directly lookup the genre-year key in the index.
    - Return the top K movies.

    Average query complexity:
    O(1 + k)
    """
    genre = normalize_genre(genre)
    year = normalize_year(year)

    key = (genre, year)
    movies = index.get(key, [])

    return [format_movie(movie) for movie in movies[:k]]