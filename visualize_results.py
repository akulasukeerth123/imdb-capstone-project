import csv
import os
import matplotlib.pyplot as plt


RESULTS_CSV = "results/benchmark_results.csv"
RESULTS_DIR = "results"


def load_results():
    if not os.path.exists(RESULTS_CSV):
        raise FileNotFoundError(
            "results/benchmark_results.csv not found. Run python3 benchmark.py first."
        )

    rows = []

    with open(RESULTS_CSV, "r", encoding="utf-8") as file:
        reader = csv.DictReader(file)

        for row in reader:
            rows.append({
                "input_size": int(float(row["input_size"])),
                "baseline_time": float(row["baseline_time"]),
                "baseline_memory_mb": float(row["baseline_memory_mb"]),
                "index_build_time": float(row["index_build_time"]),
                "index_build_memory_mb": float(row["index_build_memory_mb"]),
                "optimized_query_time": float(row["optimized_query_time"]),
                "optimized_query_memory_mb": float(row["optimized_query_memory_mb"]),
                "query_speedup": float(row["query_speedup"])
            })

    return rows


def create_time_chart(rows):
    sizes = [row["input_size"] for row in rows]
    baseline_times = [row["baseline_time"] for row in rows]
    index_build_times = [row["index_build_time"] for row in rows]
    optimized_times = [row["optimized_query_time"] for row in rows]

    plt.figure(figsize=(10, 6))
    plt.plot(sizes, baseline_times, marker="o", label="Baseline: Linear Scan + Sort")
    plt.plot(sizes, index_build_times, marker="o", label="Optimized: Index Build")
    plt.plot(sizes, optimized_times, marker="o", label="Optimized: Hash Lookup")

    plt.xlabel("Input Size")
    plt.ylabel("Time in Seconds")
    plt.title("Runtime Scaling: Baseline vs Optimized IMDb Search")
    plt.legend()
    plt.grid(True)
    plt.tight_layout()

    plt.savefig(os.path.join(RESULTS_DIR, "time_scaling.png"))
    plt.savefig(os.path.join(RESULTS_DIR, "time_scaling_chart.png"))
    plt.close()


def create_memory_chart(rows):
    sizes = [row["input_size"] for row in rows]
    baseline_memory = [row["baseline_memory_mb"] for row in rows]
    index_memory = [row["index_build_memory_mb"] for row in rows]
    optimized_memory = [row["optimized_query_memory_mb"] for row in rows]

    plt.figure(figsize=(10, 6))
    plt.plot(sizes, baseline_memory, marker="o", label="Baseline Memory")
    plt.plot(sizes, index_memory, marker="o", label="Index Build Memory")
    plt.plot(sizes, optimized_memory, marker="o", label="Optimized Query Memory")

    plt.xlabel("Input Size")
    plt.ylabel("Memory in MB")
    plt.title("Memory Scaling: Baseline vs Optimized IMDb Search")
    plt.legend()
    plt.grid(True)
    plt.tight_layout()

    plt.savefig(os.path.join(RESULTS_DIR, "memory_scaling.png"))
    plt.savefig(os.path.join(RESULTS_DIR, "memory_scaling_chart.png"))
    plt.close()


def create_speedup_chart(rows):
    sizes = [row["input_size"] for row in rows]
    speedups = [row["query_speedup"] for row in rows]

    plt.figure(figsize=(10, 6))
    plt.plot(sizes, speedups, marker="o", label="Query Speedup")

    plt.xlabel("Input Size")
    plt.ylabel("Speedup Factor")
    plt.title("Optimized Query Speedup Over Baseline")
    plt.legend()
    plt.grid(True)
    plt.tight_layout()

    plt.savefig(os.path.join(RESULTS_DIR, "speedup_scaling.png"))
    plt.close()


def main():
    os.makedirs(RESULTS_DIR, exist_ok=True)

    rows = load_results()

    create_time_chart(rows)
    create_memory_chart(rows)
    create_speedup_chart(rows)

    print("Charts generated successfully:")
    print("results/time_scaling.png")
    print("results/time_scaling_chart.png")
    print("results/memory_scaling.png")
    print("results/memory_scaling_chart.png")
    print("results/speedup_scaling.png")


if __name__ == "__main__":
    main()