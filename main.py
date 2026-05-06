from data_loader import load_movie_records
from algorithms import (
    baseline_top_k_search,
    build_top_k_index,
    optimized_top_k_search
)


DEFAULT_LIMIT = 1000000
DEFAULT_TOP_K = 10


def print_results(results):
    if not results:
        print("No matching movies found.")
        return

    print("\nTop matching movies:")

    for position, movie in enumerate(results, start=1):
        print(
            f"{position}. {movie['primaryTitle']} "
            f"({movie['startYear']}) | "
            f"Rating: {movie['averageRating']} | "
            f"Votes: {movie['numVotes']} | "
            f"ID: {movie['tconst']}"
        )


def main():
    print("Loading IMDb movie and rating datasets...")
    records = load_movie_records(limit=DEFAULT_LIMIT)
    print(f"Loaded {len(records)} IMDb title records with ratings.")
    genre = input("Enter genre: ").strip()
    year = input("Enter year: ").strip()

    k_input = input(f"Enter Top-K value, or press Enter for {DEFAULT_TOP_K}: ").strip()

    if k_input == "":
        k = DEFAULT_TOP_K
    else:
        k = int(k_input)

    print(f"\nSearching for top {k} {genre} movies from {year}...")

    baseline_results = baseline_top_k_search(records, genre, year, k)

    print("Building optimized hash index...")
    index = build_top_k_index(records, top_k_capacity=max(50, k))

    optimized_results = optimized_top_k_search(index, genre, year, k)

    print(f"\nBaseline found: {len(baseline_results)} movies")
    print(f"Optimized found: {len(optimized_results)} movies")
    print(f"Results match: {baseline_results == optimized_results}")

    print_results(optimized_results)


if __name__ == "__main__":
    main()