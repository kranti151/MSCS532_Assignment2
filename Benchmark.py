#Name : Komalben Suthar

import csv
import random
import time

import matplotlib.pyplot as plt

from merge_sort import merge_sort
from quick_sort import quick_sort


def benchmark(sort_func, data):
    start = time.perf_counter()
    sort_func(list(data))
    return time.perf_counter() - start


def run_benchmarks(sizes, trials=5, seed=42):
    random.seed(seed)
    dataset_types = ["Random", "Sorted", "Reverse"]
    algorithms = {
        "Merge Sort": merge_sort,
        "Quick Sort": quick_sort,
    }
    results = []

    for size in sizes:
        base_random = random.sample(range(size * 10), size)
        base_sorted = sorted(base_random)
        base_reverse = list(reversed(base_sorted))
        datasets = {
            "Random": base_random,
            "Sorted": base_sorted,
            "Reverse": base_reverse,
        }

        for dataset_name in dataset_types:
            data = datasets[dataset_name]
            for alg_name, alg_func in algorithms.items():
                times = [benchmark(alg_func, data) for _ in range(trials)]
                avg_time = sum(times) / trials
                results.append(
                    {
                        "size": size,
                        "dataset": dataset_name,
                        "algorithm": alg_name,
                        "avg_time_sec": avg_time,
                    }
                )

    return results


def save_csv(results, path):
    with open(path, "w", newline="") as csvfile:
        writer = csv.DictWriter(
            csvfile, fieldnames=["size", "dataset", "algorithm", "avg_time_sec"]
        )
        writer.writeheader()
        writer.writerows(results)


def plot_results(results, path):
    dataset_types = ["Random", "Sorted", "Reverse"]
    algorithms = ["Merge Sort", "Quick Sort"]

    fig, axes = plt.subplots(1, 3, figsize=(14, 4), sharey=True)

    for ax, dataset in zip(axes, dataset_types):
        for alg in algorithms:
            sizes = sorted({r["size"] for r in results})
            times = [
                r["avg_time_sec"]
                for r in results
                if r["dataset"] == dataset and r["algorithm"] == alg
            ]
            ax.plot(sizes, times, marker="o", label=alg)
        ax.set_title(f"{dataset} Input")
        ax.set_xlabel("Input Size (n)")
        ax.grid(True, linestyle="--", alpha=0.4)

    axes[0].set_ylabel("Average Time (sec)")
    axes[-1].legend()
    fig.suptitle("Merge Sort vs Quick Sort Performance")
    fig.tight_layout()
    fig.savefig(path, dpi=200)


if __name__ == "__main__":
    sizes = [1000, 5000, 10000, 20000]
    results = run_benchmarks(sizes, trials=5)
    save_csv(results, "benchmark_results.csv")
    plot_results(results, "benchmark_plot.png")

    print("Benchmark complete. Results saved to benchmark_results.csv")
