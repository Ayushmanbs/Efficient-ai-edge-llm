import pandas as pd
import matplotlib.pyplot as plt
from pathlib import Path

root = Path(__file__).resolve().parents[1]
df = pd.read_csv(root / "results/inference_validation.csv")

output = root / "graphs"
output.mkdir(exist_ok=True)

df["peak_ram_mib"] = df["peak_ram_kib"] / 1024

labels = [
    f"{device.upper()}\n{mode.capitalize()}\n({threads} threads)"
    for device, mode, threads in zip(
        df["device"], df["mode"], df["threads"]
    )
]

metrics = [
    ("generation_tps", "Token Generation Throughput",
     "Tokens/second", "inference_generation_throughput"),
    ("prompt_tps", "Prompt Processing Throughput",
     "Tokens/second", "inference_prompt_throughput"),
    ("peak_ram_mib", "Peak RAM Consumption",
     "Memory (MiB)", "inference_peak_ram"),
    ("elapsed_seconds", "End-to-End Execution Time",
     "Time (seconds)", "inference_execution_time"),
    ("cpu_percent", "Process CPU Utilization",
     "CPU utilization (%)", "inference_cpu_utilization")
]

for column, title, ylabel, filename in metrics:
    fig, ax = plt.subplots(figsize=(9, 6))

    bars = ax.bar(labels, df[column], width=0.6)

    ax.set_title(title, fontsize=15, fontweight="bold")
    ax.set_ylabel(ylabel)
    ax.set_ylim(0, df[column].max() * 1.2)
    ax.grid(axis="y", linestyle="--", alpha=0.3)
    ax.set_axisbelow(True)

    ax.bar_label(bars, fmt="%.2f", padding=4)

    fig.tight_layout()
    fig.savefig(output / f"{filename}.png", dpi=300)
    plt.close(fig)

    print(f"Saved: {filename}.png")

print("All five inference validation graphs generated.")
