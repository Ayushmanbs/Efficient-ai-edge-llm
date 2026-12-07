from pathlib import Path
import re


def parse_memory(file_path):
    content = Path(file_path).read_text()

    memory = re.search(
        r"Maximum resident set size \(kbytes\):\s*(\d+)",
        content
    )

    status = re.search(r"Exit status:\s*(\d+)", content)

    if not memory or not status:
        raise ValueError(f"Incomplete results: {file_path}")

    if int(status.group(1)) != 0:
        raise ValueError(f"Benchmark failed: {file_path}")

    return int(memory.group(1)) / 1024


if __name__ == "__main__":
    root = Path(__file__).resolve().parent.parent

    for device in ["ubuntu", "pi"]:
        print(f"\nDevice: {device}")

        files = sorted(
            (root / "results").glob(f"{device}_memory_*.txt")
        )

        for file in files:
            threads = file.stem.split("_")[-1].replace("threads", "")
            memory = parse_memory(file)

            print(f"Threads: {threads} | Peak RAM: {memory:.2f} MiB")
