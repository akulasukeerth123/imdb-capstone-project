import csv
import os


INPUT_FILE = "results/benchmark_results.csv"
CLEAN_CSV = "results/benchmark_results_clean.csv"
SUMMARY_TXT = "results/benchmark_summary.txt"


def format_size(value):
    value = int(float(value))

    if value >= 1_000_000:
        return f"{value // 1_000_000}M"
    if value >= 1_000:
        return f"{value // 1_000}K"

    return str(value)


def main():
    if not os.path.exists(INPUT_FILE):
        raise FileNotFoundError("Run python3 benchmark.py first.")

    rows = []

    with open(INPUT_FILE, "r", encoding="utf-8") as file:
        reader = csv.DictReader(file)

        for row in reader:
            clean_row = {
                "Input Size": format_size(row["input_size"]),
                "Query": f'{row["query_genre"]} {row["query_year"]}',
                "Top K": row["top_k"],
                "Baseline Time (s)": f'{float(row["baseline_time"]):.6f}',
                "Index Build Time (s)": f'{float(row["index_build_time"]):.6f}',
                "Optimized Query Time (s)": f'{float(row["optimized_query_time"]):.6f}',
                "Results Found": row["optimized_result_count"],
                "Correct": row["results_match"],
                "Query Speedup": f'{float(row["query_speedup"]):.2f}x'
            }

            rows.append(clean_row)

    with open(CLEAN_CSV, "w", newline="", encoding="utf-8") as file:
        fieldnames = list(rows[0].keys())
        writer = csv.DictWriter(file, fieldnames=fieldnames)

        writer.writeheader()
        writer.writerows(rows)

    with open(SUMMARY_TXT, "w", encoding="utf-8") as file:
        file.write("Organized Benchmark Results\n")
        file.write("===========================\n\n")

        header = (
            f"{'Input Size':<12}"
            f"{'Baseline':<14}"
            f"{'Index Build':<14}"
            f"{'Optimized':<14}"
            f"{'Results':<10}"
            f"{'Correct':<10}"
            f"{'Speedup':<10}\n"
        )

        file.write(header)
        file.write("-" * len(header) + "\n")

        for row in rows:
            line = (
                f"{row['Input Size']:<12}"
                f"{row['Baseline Time (s)']:<14}"
                f"{row['Index Build Time (s)']:<14}"
                f"{row['Optimized Query Time (s)']:<14}"
                f"{row['Results Found']:<10}"
                f"{row['Correct']:<10}"
                f"{row['Query Speedup']:<10}\n"
            )

            file.write(line)

    print("Organized results created successfully:")
    print(CLEAN_CSV)
    print(SUMMARY_TXT)

    print("\nClean Benchmark Table:")
    print("Input Size | Baseline Time | Index Build | Optimized Query | Results | Correct | Speedup")
    print("-" * 90)

    for row in rows:
        print(
            f"{row['Input Size']} | "
            f"{row['Baseline Time (s)']}s | "
            f"{row['Index Build Time (s)']}s | "
            f"{row['Optimized Query Time (s)']}s | "
            f"{row['Results Found']} | "
            f"{row['Correct']} | "
            f"{row['Query Speedup']}"
        )


if __name__ == "__main__":
    main()