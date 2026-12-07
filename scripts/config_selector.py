from pathlib import Path
from benchmark_parser import parse_benchmark


def select_configuration(device):
    root = Path(__file__).resolve().parent.parent
    file_path = root / "results" / f"{device}_thread_scaling.txt"

    results = parse_benchmark(file_path)

    generation_results = [
        row for row in results
        if row["test"] == "tg64"
    ]

    if not generation_results:
        raise ValueError("No generation results found")

    best = max(
        generation_results,
        key=lambda row: row["tokens_per_second"]
    )

    return best


if __name__ == "__main__":
    for device in ["ubuntu", "pi"]:
        best = select_configuration(device)

        print(f"\nDevice: {device}")
        print(f"Recommended threads: {best['threads']}")
        print(f"Generation speed: {best['tokens_per_second']} tokens/s")
        print(f"Standard deviation: {best['std_dev']}")
