from pathlib import Path
from benchmark_parser import parse_benchmark
from hardware_detector import detect_hardware


def select_adaptive_configuration():
    hardware = detect_hardware()

    architecture = hardware["architecture"]
    cpu_threads = hardware["cpu_threads"]

    if architecture == "x86_64":
        device = "ubuntu"
    elif architecture == "aarch64":
        device = "pi"
    else:
        raise ValueError("Unsupported architecture")

    root = Path(__file__).resolve().parent.parent
    file_path = root / "results" / f"{device}_thread_scaling.txt"

    results = parse_benchmark(file_path)

    feasible = [
        row for row in results
        if row["test"] == "tg64"
        and row["threads"] <= cpu_threads
    ]

    if not feasible:
        raise ValueError("No feasible configuration found")

    best = max(
        feasible,
        key=lambda row: row["tokens_per_second"]
    )

    print("Hardware Detection")
    print("------------------")
    print(f"Device profile: {device}")
    print(f"Architecture: {architecture}")
    print(f"CPU threads: {cpu_threads}")
    print(f"Total RAM: {hardware['total_ram_mb']} MiB")
    print(f"Available RAM: {hardware['available_ram_mb']} MiB")

    print("\nRecommended Configuration")
    print("-------------------------")
    print(f"Threads: {best['threads']}")
    print(f"Expected throughput: {best['tokens_per_second']} tokens/s")
    print(f"Standard deviation: {best['std_dev']}")


if __name__ == "__main__":
    select_adaptive_configuration()
