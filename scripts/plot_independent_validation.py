import pandas as pd
import matplotlib.pyplot as plt
import numpy as np

df = pd.read_csv("results/independent_validation_analysis.csv")

labels = [
    f"{d.upper()}\n{m.title()}"
    for d, m in zip(df["device"], df["mode"])
]

x = np.arange(len(df))
w = 0.25

# Graph 1: Memory prediction accuracy
fig, ax = plt.subplots(figsize=(10, 6))

ax.bar(x-w, df["v1_predicted_ram_mib"], w,
       label="V1 Prediction")
ax.bar(x, df["v2_adjusted_ram_mib"], w,
       label="V2 Prediction")
ax.bar(x+w, df["actual_ram_mib"], w,
       label="Actual Peak RAM")

ax.set_xticks(x, labels)
ax.set_ylabel("Memory (MiB)")
ax.set_title("Independent Validation: Memory Prediction")
ax.legend()
ax.grid(axis="y", alpha=0.3)

plt.tight_layout()
plt.savefig("graphs/independent_memory_validation.png", dpi=300)
plt.close()

# Graph 2: Error reduction
fig, ax = plt.subplots(figsize=(10, 6))

bars = ax.bar(x, df["error_reduction_pct"])

ax.bar_label(bars, fmt="%.2f%%", padding=4)
ax.set_xticks(x, labels)
ax.set_ylim(0, 100)
ax.set_ylabel("Error Reduction (%)")
ax.set_title("V2 Memory Prediction Improvement over V1")
ax.grid(axis="y", alpha=0.3)

plt.tight_layout()
plt.savefig("graphs/independent_error_reduction.png", dpi=300)
plt.close()

# Graph 3: Throughput prediction
fig, ax = plt.subplots(figsize=(10, 6))

ax.bar(x-0.18, df["predicted_generation_tps"],
       0.36, label="Predicted")
ax.bar(x+0.18, df["generation_tps"],
       0.36, label="Actual")

ax.set_xticks(x, labels)
ax.set_ylabel("Tokens per Second")
ax.set_title("Independent Validation: Generation Throughput")
ax.legend()
ax.grid(axis="y", alpha=0.3)

plt.tight_layout()
plt.savefig("graphs/independent_throughput_validation.png", dpi=300)
plt.close()

print("All three independent validation graphs saved.")
