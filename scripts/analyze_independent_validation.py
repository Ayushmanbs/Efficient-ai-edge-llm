import pandas as pd

df = pd.read_csv("results/independent_validation.csv")

df["actual_ram_mib"] = df["peak_ram_kib"] / 1024

df["v1_absolute_error_mib"] = (
    df["actual_ram_mib"] - df["v1_predicted_ram_mib"]
).abs()

df["v2_absolute_error_mib"] = (
    df["actual_ram_mib"] - df["v2_adjusted_ram_mib"]
).abs()

df["error_reduction_pct"] = (
    (df["v1_absolute_error_mib"] - df["v2_absolute_error_mib"])
    / df["v1_absolute_error_mib"] * 100
)

df["throughput_error_pct"] = (
    (df["predicted_generation_tps"] - df["generation_tps"])
    / df["generation_tps"] * 100
)

df["within_memory_budget"] = (
    df["actual_ram_mib"] <= df["memory_budget_mib"]
)

df["within_adjusted_estimate"] = (
    df["actual_ram_mib"] <= df["v2_adjusted_ram_mib"]
)

df["successful_execution"] = df["exit_status"] == 0

columns = [
    "device",
    "mode",
    "actual_ram_mib",
    "v1_absolute_error_mib",
    "v2_absolute_error_mib",
    "error_reduction_pct",
    "within_memory_budget",
    "within_adjusted_estimate",
    "successful_execution"
]

print("\nIndependent Validation Analysis")
print("-" * 100)
print(df[columns].round(2).to_string(index=False))

df.to_csv(
    "results/independent_validation_analysis.csv",
    index=False
)

print("\nSaved: results/independent_validation_analysis.csv")
