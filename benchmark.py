import csv
import os
import time
import tracemalloc
from collections import Counter

from data_loader import load_movie_records
from algorithms import (
    baseline_top_k_search,
    build_top_k_index,
    optimized_top_k_search
)


INPUT_SIZES = [10000, 50000, 100000, 500000, 1000000]
TOP_K = 10
TOP_K_CAPACITY = 50


def measure_memory_and_time(function, *args):
    tracemalloc.start()
    start_time = time.perf_counter()

    result = function(*args)

    end_time = time.perf_counter()
    current, peak = tracemalloc.get_traced_memory()
    tracemalloc.stop()

    elapsed_time = end_time - start_time
    peak_memory_mb = peak / (1024 * 1024)

    return result, elapsed_time, peak_memory_mb


def choose_best_query(records, sample_size=10000):
    """
    Automatically chooses a genre-year query that appears frequently
    in the smallest benchmark sample.

    This avoids benchmark rows with zero results.
    """
    counter = Counter()

    sample_records = records[:sample_size]

    for record in sample_records:
        year = record["startYear"]

        for genre in record["genres"]:
            counter[(genre, year)] += 1

    best_query, count = counter.most_common(1)[0]

    genre, year = best_query

    print(f"Auto-selected benchmark query: {genre} {year}")
    print(f"Matches in first {sample_size} records: {count}")

    return genre, year


def run_benchmark():
    os.makedirs("results", exist_ok=True)

    output_file = "results/benchmark_results.csv"

    print("Loading maximum dataset once for benchmark...")
    all_records = load_movie_records(limit=max(INPUT_SIZES))
    print(f"Loaded {len(all_records)} records.")

    query_genre, query_year = choose_best_query(all_records, sample_size=min(INPUT_SIZES))

    with open(output_file, "w", newline="", encoding="utf-8") as file:
        writer = csv.writer(file)

        writer.writerow([
            "input_size",
            "query_genre",
            "query_year",
            "top_k",
            "baseline_time",
            "baseline_memory_mb",
            "index_build_time",
            "index_build_memory_mb",
            "optimized_query_time",
            "optimized_query_memory_mb",
            "baseline_result_count",
            "optimized_result_count",
            "results_match",
            "query_speedup"
        ])

        for size in INPUT_SIZES:
            print(f"\nRunning benchmark for {size} records...")

            records = all_records[:size]

            baseline_result, baseline_time, baseline_memory = measure_memory_and_time(
                baseline_top_k_search,
                records,
                query_genre,
                query_year,
                TOP_K
            )

            index, build_time, build_memory = measure_memory_and_time(
                build_top_k_index,
                records,
                TOP_K_CAPACITY
            )

            optimized_result, optimized_time, optimized_memory = measure_memory_and_time(
                optimized_top_k_search,
                index,
                query_genre,
                query_year,
                TOP_K
            )

            results_match = baseline_result == optimized_result

            if optimized_time > 0:
                query_speedup = baseline_time / optimized_time
            else:
                query_speedup = 0

            writer.writerow([
                size,
                query_genre,
                query_year,
                TOP_K,
                baseline_time,
                baseline_memory,
                build_time,
                build_memory,
                optimized_time,
                optimized_memory,
                len(baseline_result),
                len(optimized_result),
                results_match,
                query_speedup
            ])

            print(f"Query: {query_genre} {query_year}")
            print(f"Baseline time: {baseline_time:.6f} seconds")
            print(f"Index build time: {build_time:.6f} seconds")
            print(f"Optimized query time: {optimized_time:.6f} seconds")
            print(f"Baseline result count: {len(baseline_result)}")
            print(f"Optimized result count: {len(optimized_result)}")
            print(f"Results match: {results_match}")
            print(f"Query speedup: {query_speedup:.2f}x")

    print(f"\nBenchmark complete. Results saved to {output_file}")


if __name__ == "__main__":
    run_benchmark()