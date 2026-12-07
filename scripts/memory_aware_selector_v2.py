import argparse
import math
from pathlib import Path
from hardware_detector import detect_hardware
from benchmark_parser import parse_benchmark
from memory_parser import parse_memory


def select_configuration(simulated_budget=None):
    hardware = detect_hardware()
    architecture = hardware["architecture"]
    cpu_threads = hardware["cpu_threads"]
    available_ram = hardware["available_ram_mb"]

    if architecture == "x86_64":
        device = "ubuntu"
    elif architecture == "aarch64":
        device = "pi"
    else:
        raise ValueError("Unsupported architecture")

    safety_margin = 15.0
    memory_budget = available_ram * 0.80

    if simulated_budget is not None:
        memory_budget = min(memory_budget, simulated_budget)
        print("Mode: Simulated memory constraint")
    else:
        print("Mode: Automatic hardware detection")

    root = Path(__file__).resolve().parent.parent
    results_dir = root / "results"

    results = parse_benchmark(
        results_dir / f"{device}_thread_scaling.txt"
    )

    feasible = []

    print(f"Device profile: {device}")
    print(f"CPU threads: {cpu_threads}")
    print(f"Available RAM: {available_ram:.2f} MiB")
    print(f"Memory budget: {memory_budget:.2f} MiB")
    print(f"Safety margin: {safety_margin:.2f} MiB")

    print("\nConfiguration Evaluation")
    print("------------------------")

    for row in results:
        if row["test"] != "tg64":
            continue

        threads = row["threads"]

        memory_file = (
            results_dir /
            f"{device}_memory_{threads}threads.txt"
        )

        peak_ram = parse_memory(memory_file)
        adjusted_ram = peak_ram + safety_margin

        if threads <= cpu_threads and adjusted_ram <= memory_budget:
            row["peak_ram_mib"] = peak_ram
            row["adjusted_ram_mib"] = adjusted_ram
            feasible.append(row)
            status = "Feasible"
        else:
            status = "Rejected"

        print(
            f"{threads} threads | "
            f"Predicted: {peak_ram:.2f} MiB | "
            f"Adjusted: {adjusted_ram:.2f} MiB | "
            f"{row['tokens_per_second']:.2f} tokens/s | "
            f"{status}"
        )

    if not feasible:
        print("\nNo feasible configuration found.")
        return

    best = max(
        feasible,
        key=lambda row: row["tokens_per_second"]
    )

    print("\nRecommended Configuration")
    print("-------------------------")
    print(f"Threads: {best['threads']}")
    print(f"Peak RAM: {best['peak_ram_mib']:.2f} MiB")
    print(f"Adjusted RAM: {best['adjusted_ram_mib']:.2f} MiB")
    print(f"Expected throughput: {best['tokens_per_second']:.2f} tokens/s")


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--memory-budget", type=float)
    args = parser.parse_args()

    if args.memory_budget is not None:
        if not math.isfinite(args.memory_budget) or args.memory_budget <= 0:
            parser.error("Memory budget must be positive and finite")

    select_configuration(args.memory_budget)
