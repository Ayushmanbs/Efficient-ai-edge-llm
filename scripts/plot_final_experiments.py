import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np

def save(name):
    plt.tight_layout()
    plt.savefig("graphs/" + name, dpi=300)
    plt.close()

# 1. Prompt length scaling
plt.figure(figsize=(8, 5))
tokens = [256, 1024, 2048]
plt.plot(tokens, [803.05, 687.01, 579.15],
         marker="o", label="Ubuntu")
plt.plot(tokens, [15.81, 14.29, 12.68],
         marker="s", label="Raspberry Pi")
plt.yscale("log")
plt.xticks(tokens)
plt.xlabel("Prompt length (tokens)")
plt.ylabel("Throughput (tokens/s, log scale)")
plt.title("Cross-Device Prompt Length Scaling")
plt.legend()
plt.grid(alpha=0.3)
save("prompt_length_scaling.png")

# 2. Generation length scaling
plt.figure(figsize=(8, 5))
tokens = [128, 512]
plt.plot(tokens, [141.40, 127.41],
         marker="o", label="Ubuntu")
plt.plot(tokens, [9.53, 8.00],
         marker="s", label="Raspberry Pi")
plt.yscale("log")
plt.xticks(tokens)
plt.xlabel("Generation length (tokens)")
plt.ylabel("Throughput (tokens/s, log scale)")
plt.title("Cross-Device Generation Length Scaling")
plt.legend()
plt.grid(alpha=0.3)
save("generation_length_scaling.png")

# 3. Key-cache quantization throughput
plt.figure(figsize=(8, 5))
x = np.arange(2)
plt.bar(x - 0.18, [686.61, 140.89],
        0.36, label="F16 keys")
plt.bar(x + 0.18, [426.83, 141.10],
        0.36, label="Q8_0 keys")
plt.xticks(x, ["Prompt processing", "Generation"])
plt.ylabel("Throughput (tokens/s)")
plt.title("Key-Cache Quantization Performance - Ubuntu")
plt.legend()
plt.grid(axis="y", alpha=0.3)
save("kv_cache_throughput.png")

# 4. Key-cache quantization memory
plt.figure(figsize=(7, 5))
values = [181360/1024, 176972/1024]
bars = plt.bar(["F16 keys", "Q8_0 keys"], values)
plt.bar_label(bars, fmt="%.2f MiB")
plt.ylim(0, 200)
plt.ylabel("Peak process RAM (MiB)")
plt.title("Key-Cache Quantization Memory - Ubuntu")
plt.grid(axis="y", alpha=0.3)
save("kv_cache_memory.png")

print("All four final graphs saved successfully.")
