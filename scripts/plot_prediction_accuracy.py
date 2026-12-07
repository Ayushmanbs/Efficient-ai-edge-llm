import pandas as pd
import matplotlib.pyplot as plt
import numpy as np
from pathlib import Path

root = Path(__file__).resolve().parents[1]
df = pd.read_csv(root / "results/prediction_accuracy.csv")

graphs = root / "graphs"
graphs.mkdir(exist_ok=True)

labels = [
    f"{d.upper()}\n{m.capitalize()}\n({t} threads)"
    for d, m, t in zip(
        df["device"], df["mode"], df["threads"]
    )
]

x = np.arange(len(df))
width = 0.35

metrics = [
    (
        "predicted_generation_tps",
        "generation_tps",
        "Predicted vs Actual Generation Throughput",
        "Tokens/second",
        "prediction_throughput_comparison"
    ),
    (
        "predicted_ram_mib",
        "actual_ram_mib",
        "Predicted vs Actual Peak RAM",
        "Memory (MiB)",
        "prediction_ram_comparison"
    )
]

for predicted, actual, title, ylabel, filename in metrics:

    fig, ax = plt.subplots(figsize=(10, 6))

    b1 = ax.bar(
        x - width/2, df[predicted],
        width, label="Predicted"
    )

    b2 = ax.bar(
        x + width/2, df[actual],
        width, label="Actual"
    )

    ax.bar_label(b1, fmt="%.2f", padding=3)
    ax.bar_label(b2, fmt="%.2f", padding=3)

    ax.set_title(title, fontsize=15, fontweight="bold")
    ax.set_ylabel(ylabel)
    ax.set_xticks(x)
    ax.set_xticklabels(labels)
    ax.legend()
    ax.grid(axis="y", alpha=0.25)
    ax.set_axisbelow(True)

    ax.set_ylim(
        0, max(df[predicted].max(), df[actual].max()) * 1.20
    )

    fig.tight_layout()
    fig.savefig(graphs / f"{filename}.png", dpi=300)
    plt.close(fig)

    print(f"Saved: {filename}.png")

print("Both prediction comparison graphs generated.")
