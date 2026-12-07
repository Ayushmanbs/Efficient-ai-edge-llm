import pandas as pd
import matplotlib.pyplot as plt
import re
from pathlib import Path

run = Path("results/pi_stability_20261207_164807")
df = pd.read_csv(run / "hardware.csv")

metrics = [
    ("temp_c", "CPU Temperature (°C)",
     "pi_thermal_stability.png"),
    ("cpu_mhz", "CPU Frequency (MHz)",
     "pi_frequency_stability.png"),
    ("available_ram_mib", "Available RAM (MiB)",
     "pi_memory_stability.png")
]

for column, label, filename in metrics:
    plt.figure(figsize=(10, 5))
    plt.plot(df["elapsed_seconds"], df[column],
             marker=".", linewidth=1.8)
    plt.xlabel("Elapsed Time (seconds)")
    plt.ylabel(label)
    plt.title("Raspberry Pi Sustained Inference: " + label)
    plt.grid(alpha=0.3)
    plt.tight_layout()
    plt.savefig("graphs/" + filename, dpi=300)
    plt.close()

# Extract throughput from actual benchmark logs
rows = []
current_run = 0

for line in (run / "benchmark.log").read_text().splitlines():
    match = re.search(r"Benchmark run (\d+)", line)

    if match:
        current_run = int(match.group(1))

    if "|" in line:
        parts = [p.strip() for p in line.strip().strip("|").split("|")]

        if len(parts) >= 7 and parts[-2] in ("pp128", "tg64"):
            rows.append({
                "run": current_run,
                "test": parts[-2],
                "tokens_per_second": float(parts[-1].split("±")[0])
            })

perf = pd.DataFrame(rows)
perf.to_csv(run / "throughput.csv", index=False)

plt.figure(figsize=(10, 5))

for test, label in [
    ("pp128", "Prompt Processing"),
    ("tg64", "Token Generation")
]:
    subset = perf[perf["test"] == test]
    plt.plot(subset["run"], subset["tokens_per_second"],
             marker="o", label=label)

plt.xlabel("Benchmark Run")
plt.ylabel("Tokens per Second")
plt.title("Raspberry Pi Inference Stability")
plt.legend()
plt.grid(alpha=0.3)
plt.tight_layout()
plt.savefig("graphs/pi_throughput_stability.png", dpi=300)
plt.close()

print("\nHardware statistics:")
print(df.describe().to_string())

print("\nThroughput statistics:")
print(perf.groupby("test")["tokens_per_second"].agg(
    ["count", "mean", "min", "max", "std"]
))

print("\nThrottling status:")
print(df["throttled"].value_counts())

print("\nAll four stability graphs saved.")
