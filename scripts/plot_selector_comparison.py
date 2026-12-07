import pandas as pd
import matplotlib.pyplot as plt
import numpy as np
from pathlib import Path

df = pd.read_csv("results/selector_version_comparison.csv")

output = Path("graphs")
output.mkdir(exist_ok=True)

labels = [
    f"{device.upper()}\n{mode.capitalize()}"
    for device, mode in zip(df["device"], df["mode"])
]

x = np.arange(len(df))

def finish(fig, ax, filename):
    ax.set_xticks(x)
    ax.set_xticklabels(labels)
    ax.grid(axis="y", alpha=0.25)
    ax.set_axisbelow(True)
    fig.tight_layout()
    fig.savefig(output / filename, dpi=300, bbox_inches="tight")
    plt.close(fig)
    print(f"Saved: {filename}")

# Graph 1: Memory estimation comparison
fig, ax = plt.subplots(figsize=(11, 6))
width = 0.25

for offset, column, label in [
    (-width, "v1_predicted_ram_mib", "V1 Predicted"),
    (0, "actual_v1_ram_mib", "Actual Inference"),
    (width, "v2_adjusted_ram_mib", "V2 Adjusted")
]:
    bars = ax.bar(x + offset, df[column], width, label=label)
    ax.bar_label(bars, fmt="%.2f", padding=3, fontsize=9)

ax.set_title("V1 vs V2 Memory Estimation", fontweight="bold")
ax.set_ylabel("Peak RAM (MiB)")
ax.set_ylim(0, 190)
ax.legend()
finish(fig, ax, "selector_memory_comparison.png")

# Graph 2: Configuration selection comparison
fig, ax = plt.subplots(figsize=(10, 6))
width = 0.35

bars1 = ax.bar(x - width/2, df["v1_threads"],
               width, label="Version 1")
bars2 = ax.bar(x + width/2, df["v2_threads"],
               width, label="Version 2")

ax.bar_label(bars1, padding=3)
ax.bar_label(
    bars2,
    labels=[
        "Rejected" if n == 0 else str(n)
        for n in df["v2_threads"]
    ],
    padding=3
)

ax.set_title("V1 vs V2 Configuration Selection", fontweight="bold")
ax.set_ylabel("Recommended CPU Threads")
ax.set_ylim(0, 5)
ax.set_yticks(range(6))
ax.legend()
finish(fig, ax, "selector_configuration_comparison.png")

# Graph 3: Absolute memory estimation error
actual = df["actual_v1_ram_mib"]

v1_error = abs(df["v1_predicted_ram_mib"] - actual)
v2_error = abs(df["v2_adjusted_ram_mib"] - actual)

fig, ax = plt.subplots(figsize=(10, 6))

bars1 = ax.bar(x - width/2, v1_error,
               width, label="Version 1")
bars2 = ax.bar(x + width/2, v2_error,
               width, label="Version 2")

ax.bar_label(bars1, fmt="%.2f", padding=3)
ax.bar_label(bars2, fmt="%.2f", padding=3)

ax.set_title("Absolute Memory Estimation Error", fontweight="bold")
ax.set_ylabel("Absolute Error (MiB)")
ax.set_ylim(0, 16)
ax.legend()
finish(fig, ax, "selector_memory_error_comparison.png")

print("All three selector comparison graphs generated.")
