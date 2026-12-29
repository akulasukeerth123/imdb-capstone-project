# IMDb Search and Ranking

A Python command-line app that ranks IMDb titles by genre and release year. The capstone compares a scan-and-sort baseline with a hash index that uses bounded heaps to prepare the top results for repeated queries.

## Quick start

```bash
git clone https://github.com/akulasukeerth123/imdb-capstone-project.git
cd imdb-capstone-project

python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
python main.py
```

On Windows PowerShell, create the environment with `py -m venv .venv` and activate it with `.venv\Scripts\Activate.ps1`.

When prompted, enter `Drama` for the genre and `1932` for the year, then press Enter for the default top 10. The app reports whether the two algorithms agree and prints the indexed results. Use IMDb’s capitalization for genres.

The first run downloads [IMDb’s non-commercial datasets](https://developer.imdb.com/non-commercial-datasets/) into `data/`. The loader joins `title.basics.tsv.gz` and `title.ratings.tsv.gz` by title ID. It includes rated movies, TV series, episodes, shorts, and other titles with a release year and genre.

## How ranking works

| Approach | What it does |
| --- | --- |
| Scan and sort | Scans the input for matches, sorts them, and takes the top results. |
| Hash index and heaps | Builds a dictionary keyed by genre and year, keeps a bounded heap in each bucket, and sorts the retained entries before serving queries. |

Both display results by rating, then vote count, then title. The index trades build time and memory for faster lookups, which makes it useful when several queries reuse the same dataset.

## Benchmark

The [saved benchmark](results/benchmark_results.csv) found the same 10 results with both approaches for `Drama` in `1932` at all five sizes. The indexed lookup column measures query time after the index has been built. The index build reached a peak of 12.19 MiB of traced allocations at one million records.

| Input records | Scan and sort (ms) | Build index (ms) | Indexed lookup (ms) |
| ---: | ---: | ---: | ---: |
| 10,000 | 0.49 | 12.09 | 0.011 |
| 50,000 | 2.04 | 60.09 | 0.014 |
| 100,000 | 3.57 | 108.69 | 0.015 |
| 500,000 | 18.99 | 438.40 | 0.018 |
| 1,000,000 | 37.66 | 851.16 | 0.019 |

To rerun the benchmark and regenerate the summary and charts, run these from the project directory:

```bash
python benchmark.py
python organize_results.py
python visualize_results.py
```

The benchmark chooses a common genre and year from its smallest sample. The selected query can change as IMDb updates its dataset, and timings vary by machine. See the [runtime chart](results/time_scaling.png), [memory chart](results/memory_scaling.png), and [course report](results/Report.pdf).

## Team

CS 5329 Algorithm Design and Analysis, Texas State University, Spring 2026.

- **Sukeerth Akula** implemented the baseline and indexed ranking algorithms and verified that their benchmark results agreed.
- **Shivani Guda** developed the benchmarks, charts, and empirical analysis.
- **Adekola Aderinko** developed the data-loading and cleaning pipeline and contributed to the report and presentation.
