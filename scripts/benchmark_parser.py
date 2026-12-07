from pathlib import Path


def parse_benchmark(file_path):
    results = []

    for line in Path(file_path).read_text().splitlines():
        if not line.startswith("|"):
            continue

        columns = [
            value.strip()
            for value in line.strip().strip("|").split("|")
        ]

        if len(columns) != 7:
            continue

        if not columns[4].isdigit():
            continue

        threads = int(columns[4])
        test = columns[5]
        speed = columns[6].split("\u00b1")

        results.append({
            "threads": threads,
            "test": test,
            "tokens_per_second": float(speed[0].strip()),
            "std_dev": float(speed[1].strip())
        })

    return results


if __name__ == "__main__":
    root = Path(__file__).resolve().parent.parent

    for device in ["ubuntu", "pi"]:
        file_path = root / "results" / f"{device}_thread_scaling.txt"

        print(f"\nDevice: {device}")

        for result in parse_benchmark(file_path):
            print(result)
