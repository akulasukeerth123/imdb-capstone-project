

# Large-Scale IMDb Movie Search and Ranking Engine

Student: Sukeerth Akula, Shivani Guda, Adekola Aderinko
Course: CS 5329 – Algorithm Design and Analysis
Semester: Spring 2026

## Large-Scale IMDb Search and Ranking Algorithm Comparison

## Project Overview

This project implements a large-scale IMDb movie search and ranking engine using real-world public datasets. The goal is to compare a simple baseline algorithm with a more advanced optimized algorithm for solving a Top-K movie ranking problem at scale.

The system searches IMDb movie records by genre and release year, then returns the Top-K highest-rated movies. The baseline approach uses linear scanning and full sorting, while the optimized approach uses a hash-based index with heap-based Top-K retrieval.

This project simulates real-world systems such as movie recommendation platforms, streaming services, search engines, and entertainment discovery systems where users need fast ranked results from large datasets.

## Problem Statement

Given a large IMDb movie dataset, the system must find the Top-K highest-rated movies for a selected genre and release year.

Example query:

Top 10 Drama movies released in 1936

The system must return the same correct results for both the baseline and optimized approaches while measuring runtime performance, memory usage, correctness, and query speedup.

## Datasets Used

The project uses two IMDb non-commercial dataset files.

1. title.basics.tsv.gz

This dataset contains movie metadata, including:

* title ID
* title type
* primary title
* release year
* genres

2. title.ratings.tsv.gz

This dataset contains rating information, including:

* title ID
* average rating
* number of votes

The data loader automatically downloads both files, reads the compressed TSV format, filters valid movie records, and joins movie metadata with rating information using the IMDb title ID.

## Algorithms Implemented

## 1. Baseline Linear Scan + Full Sorting

The baseline approach scans every movie record, filters records by genre and release year, sorts all matching movies by rating and vote count, and returns the Top-K results.

Score / Ranking Logic:

Movies are ranked by:

1. Higher average rating
2. Higher vote count
3. Movie title alphabetically for tie-breaking

Complexity:

Time Complexity: O(n + m log m)
Space Complexity: O(m)

Where:

n = total number of movie records
m = number of matching records

Advantages:

* Simple implementation
* Easy to understand and verify
* Works well for small datasets

Limitations:

* Scans the full dataset for every query
* Sorts all matching records even when only Top-K is needed
* Not suitable for repeated large-scale search queries

## 2. Optimized Hash Index + Heap-Based Top-K Approach

The optimized algorithm builds a hash-based index using genre and year as the key. For each key, the system stores the best-rated movies using a heap-based Top-K structure.

Example index key:

(Drama, 1936)

After the index is built, the system can directly retrieve the Top-K movies for a genre-year query without scanning the entire dataset.

Data Structures Used:

* Hash Table / Dictionary
* Min-Heap / Priority Queue

Complexity:

Index Build Time Complexity: O(n log K)
Query Time Complexity: O(1 + K)
Space Complexity: O(n)

Where:

n = total number of movie records
K = number of top movies requested

Advantages:

* Efficient for repeated queries
* Very fast query lookup after preprocessing
* Avoids repeated full dataset scans
* Suitable for large-scale search and ranking systems

Trade-Off:

* Requires extra memory for the index
* Requires upfront preprocessing time to build the index

## Dataset Processing

The dataset loading process is handled in data_loader.py.

The loader performs the following steps:

1. Checks whether the IMDb dataset files already exist locally.
2. Downloads the missing dataset files automatically.
3. Reads the compressed .tsv.gz files using Python gzip.
4. Parses the TSV files using csv.DictReader with tab separation.
5. Filters only valid movie records.
6. Removes records with missing years or genres.
7. Joins movie metadata with rating data using the IMDb title ID.
8. Returns clean movie records for the algorithms.

Each final movie record contains:

* IMDb title ID
* movie title
* release year
* genres
* average rating
* number of votes

## Benchmark Configuration

The benchmark tests both algorithms across five input sizes:

* 10,000 records
* 50,000 records
* 100,000 records
* 500,000 records
* 1,000,000 records

Performance Evaluation Tools:

* time.perf_counter() for runtime measurement
* tracemalloc for memory usage measurement

Metrics Measured:

* baseline runtime
* baseline memory usage
* index build time
* index build memory usage
* optimized query runtime
* optimized query memory usage
* correctness match
* query speedup

## Benchmark Query

The final benchmark uses the following query:

Top 10 Drama movies released in 1936

This query was selected because it appears in the smallest benchmark sample and produces valid Top-K results across all tested input sizes.

## Runtime Results

| Dataset Size | Query      | Top K | Baseline Runtime | Index Build Time | Optimized Query Time | Results Match | Query Speedup |
| ------------ | ---------- | ----- | ---------------- | ---------------- | -------------------- | ------------- | ------------- |
| 10K          | Drama 1936 | 10    | 0.000518s        | 0.011027s        | 0.000011s            | True          | 48.23x        |
| 50K          | Drama 1936 | 10    | 0.001382s        | 0.058205s        | 0.000011s            | True          | 120.65x       |
| 100K         | Drama 1936 | 10    | 0.003198s        | 0.109325s        | 0.000012s            | True          | 262.83x       |
| 500K         | Drama 1936 | 10    | 0.011326s        | 0.286840s        | 0.000013s            | True          | 852.07x       |
| 1M           | Drama 1936 | 10    | 0.010245s        | 0.280470s        | 0.000015s            | True          | 682.98x       |

## Memory Usage

The optimized method uses additional memory during index construction because it stores hash-index buckets and heap-based Top-K results. This is an intentional trade-off.

The baseline method uses less preprocessing memory, but it must scan and sort the dataset every time a query is performed.

The optimized approach uses more memory upfront to achieve much faster query performance after the index has been built.

## Performance Visualization

The project generates the following performance charts:

* results/time_scaling.png
* results/memory_scaling.png
* results/speedup_scaling.png

These charts show:

* runtime scaling across input sizes
* memory usage comparison
* optimized query speedup over the baseline approach

## Project Structure

imdb-capstone-project

data_loader.py
algorithms.py
main.py
benchmark.py
visualize_results.py
organize_results.py
generate_report.py
requirements.txt
README.md
.gitignore

data
IMDb dataset files are downloaded automatically

results
benchmark_results.csv
benchmark_results_clean.csv
benchmark_summary.txt
time_scaling.png
memory_scaling.png
speedup_scaling.png

docs
final_report.pdf

## How to Run the Project

Navigate to the project directory:

cd imdb-capstone-project

Install required packages:

python3 -m pip install -r requirements.txt

If requirements.txt is not available, install manually:

python3 -m pip install matplotlib reportlab

Run the interactive program:

python3 main.py

Example input:

Enter genre: Drama
Enter year: 1936
Enter Top-K value, or press Enter for 10:

Run the benchmark:

python3 benchmark.py

Organize benchmark results:

python3 organize_results.py

Generate charts:

python3 visualize_results.py

Generate final PDF report:

python3 generate_report.py

## Output Files

After running the project, the following files are generated:

* results/benchmark_results.csv
* results/benchmark_results_clean.csv
* results/benchmark_summary.txt
* results/time_scaling.png
* results/memory_scaling.png
* results/speedup_scaling.png
* docs/final_report.pdf

## Team Contribution

Sukeerth Akula

Responsible for algorithm implementation, including the baseline linear scan, optimized hash index, heap-based Top-K retrieval, and correctness verification.

Shivani Guda

Responsible for benchmarking, runtime and memory measurement, chart generation, result organization, and empirical analysis.

Adekola Aderinko

Responsible for dataset loading, data cleaning, joining IMDb metadata with rating data, report generation, and presentation preparation.

## Key Takeaways

The baseline linear scan and sorting approach is simple and accurate, but it becomes inefficient for repeated large-scale queries.

The optimized hash index and heap-based Top-K approach requires upfront preprocessing time and additional memory, but it provides significantly faster query performance.

The benchmark results confirm the expected theoretical improvement: the optimized query avoids scanning the full dataset and achieves much faster lookup and ranking performance.

This project demonstrates how data structures such as hash tables and heaps can be used to build scalable real-world search and ranking systems.

## Conclusion

This project shows that preprocessing and indexing can greatly improve performance when working with large-scale real-world datasets. The baseline method is simple but repeatedly scans and sorts the data. The optimized method performs more work upfront, but after the index is built, search and ranking queries become much faster.

The results show that the optimized query achieved strong speedup across all tested input sizes while still producing the same correct Top-K results as the baseline algorithm.

## Authors

Sukeerth Akula
Shivani Guda
Adekola Aderinko

CS 5329 – Algorithm Design and Analysis
Spring 2026
