import pandas as pd
from pathlib import Path

root = Path(__file__).resolve().parents[1]

pred = pd.read_csv(root / "results/selector_predictions.csv")
actual = pd.read_csv(root / "results/inference_validation.csv")

df = pred.merge(
    actual,
    on=["device", "mode", "threads"],
    validate="one_to_one"
)

df["actual_ram_mib"] = df["peak_ram_kib"] / 1024

df["throughput_error_pct"] = (
    (df["predicted_generation_tps"] - df["generation_tps"])
    / df["generation_tps"] * 100
)

df["ram_overhead_mib"] = (
    df["actual_ram_mib"] - df["predicted_ram_mib"]
)

df["ram_error_pct"] = (
    df["ram_overhead_mib"] / df["actual_ram_mib"] * 100
)

df["within_memory_budget"] = (
    df["actual_ram_mib"] <= df["memory_budget_mib"]
)

df = df.round(2)

df.to_csv(
    root / "results/prediction_accuracy.csv",
    index=False
)

columns = [
    "device",
    "mode",
    "threads",
    "throughput_error_pct",
    "ram_overhead_mib",
    "ram_error_pct",
    "within_memory_budget"
]

print("\nPrediction Accuracy Analysis")
print("-" * 80)
print(df[columns].to_string(index=False))

print("\nSaved: results/prediction_accuracy.csv")
