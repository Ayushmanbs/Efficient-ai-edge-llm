# Profiling and Optimizing LLMs on Edge Devices

## Authors

- Ayushman Baliarsingh
- Om Swaroop Udumula

Georgia State University
Efficient AI - Fall 2026

## Project Overview

This project investigates the performance and resource
requirements of large language models on resource-constrained
edge devices.

We compare LLM inference on an Ubuntu desktop and a Raspberry
Pi 3 B+ using llama.cpp and quantized GGUF models.

The project extends traditional performance benchmarking
by implementing a resource-aware configuration selector
that recommends suitable inference configurations based
on available CPU threads, memory and measured throughput.

## Research Objective

The objective is to identify efficient LLM inference
configurations while respecting hardware limitations.

The project investigates:

- CPU thread scaling
- Model size and inference throughput
- Peak memory consumption
- Model weight quantization
- Prompt and generation length scaling
- Cross-device performance differences
- KV-cache quantization
- Sustained inference stability
- Resource-aware configuration selection
- Independent validation of memory and throughput predictions

## Hardware

| Component | Ubuntu Desktop | Raspberry Pi 3 B+ |
|---|---|---|
| Processor | Intel Core i7-7700 | ARM Cortex-A53 |
| Architecture | x86_64 | aarch64 |
| Installed RAM | 8 GB | 1 GB |
| Inference backend | CPU | CPU |
| Operating system | Ubuntu | Raspberry Pi OS |

The Raspberry Pi reported approximately 905 MiB of usable RAM.

## Software and Tools

- Python 3
- llama.cpp
- llama-bench
- llama-cli
- GGUF quantized models
- NumPy
- Pandas
- Matplotlib
- GNU time
- Linux hardware monitoring utilities
- Git and GitHub

## Controlled Cross-Device Model

SmolLM2-135M-Instruct-Q4_K_M.gguf

The controlled cross-device experiments use the same
quantized model to evaluate inference performance under
different hardware constraints.

## Main Contribution

The resource-aware configuration selector:

1. Detects the CPU architecture.
2. Identifies available CPU threads.
3. Reads available system memory.
4. Loads previously measured benchmark results.
5. Estimates memory requirements for each configuration.
6. Rejects configurations exceeding resource constraints.
7. Recommends the feasible configuration with the highest
   measured token-generation throughput.

The improved selector (V2) uses 80 percent of currently
available RAM as its default memory budget and adds a
15 MiB safety margin to profiled peak memory requirements.

A simulated memory budget can also be supplied to evaluate
configuration selection under restricted conditions.

The selector recommends a configuration. Inference is
executed separately using llama.cpp.

## Repository Structure

- scripts/ : Implementation, parsers and analysis scripts
- results/ : Raw benchmark logs, validation data and summaries
- graphs/  : 21 experimental visualizations
- README.md : Project documentation

Model weights and compiled llama.cpp binaries are excluded
from the repository.

## Reproducibility

### 1. Clone the Repository

```bash
git clone https://github.com/Ayushmanbs/Efficient-ai-edge-llm.git
cd Efficient-ai-edge-llm
```

### 2. Install Python Dependencies

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install numpy pandas matplotlib
```

### 3. Detect Hardware

```bash
python3 scripts/hardware_detector.py
```

### 4. Run the Resource-Aware Selector

Automatic hardware-based selection:

```bash
python3 scripts/memory_aware_selector_v2.py
```

Simulated memory constraint:

```bash
python3 scripts/memory_aware_selector_v2.py --memory-budget 162
```

Restrictive memory budget:

```bash
python3 scripts/memory_aware_selector_v2.py --memory-budget 100
```

The selector uses stored device-specific benchmark profiles.
Results may vary depending on currently available memory
and CPU resources.

### 5. Analyze Independent Validation Results

```bash
python3 scripts/analyze_independent_validation.py
python3 scripts/plot_independent_validation.py
```

### 6. Generate Experimental Graphs

```bash
mkdir -p graphs
python3 scripts/plot_inference_validation.py
python3 scripts/plot_prediction_accuracy.py
python3 scripts/plot_selector_comparison.py
python3 scripts/plot_pi_stability.py
python3 scripts/plot_final_experiments.py
```

### 7. Reproduce Inference Benchmarks

Install llama.cpp separately:

```bash
git clone https://github.com/ggml-org/llama.cpp.git ~/llama.cpp
cmake -S ~/llama.cpp -B ~/llama.cpp/build
cmake --build ~/llama.cpp/build --config Release -j 2
```

Obtain the SmolLM2-135M-Instruct Q4_K_M GGUF model
and place it in the llama.cpp models directory.

Example benchmark:

```bash
~/llama.cpp/build/bin/llama-bench -m ~/llama.cpp/models/SmolLM2-135M-Instruct-Q4_K_M.gguf -t 4 -p 128 -n 64 -r 3
```

Sequence-length benchmark:

```bash
~/llama.cpp/build/bin/llama-bench -m ~/llama.cpp/models/SmolLM2-135M-Instruct-Q4_K_M.gguf -t 4 -p 256,1024,2048 -n 128,512 -r 3
```

Peak memory measurement:

```bash
/usr/bin/time -v ~/llama.cpp/build/bin/llama-bench -m ~/llama.cpp/models/SmolLM2-135M-Instruct-Q4_K_M.gguf -t 4 -p 128 -n 64 -r 1
```

The original benchmark builds were:

- Ubuntu: cd4ed902e
- Raspberry Pi: 9183a55

Different llama.cpp versions may produce different results
or require changes to benchmark arguments and parsers.

### 8. Raspberry Pi Stability Test

On the Raspberry Pi, with llama.cpp and the model installed
at the expected paths:

```bash
bash scripts/pi_stability_test.sh
```

The stability script records temperature, CPU frequency,
available memory, throttling status and benchmark throughput.

## Key Experimental Findings

- All four independent validation configurations completed
  within their respective memory budgets.
- The improved memory estimate reduced absolute prediction
  error by approximately 73 to 81 percent across the four
  independent validation cases.
- The Raspberry Pi completed 13 consecutive benchmark runs
  over 319 seconds without benchmark failures.
- Raspberry Pi average generation throughput during the
  stability experiment was approximately 9.71 tokens/second.
- Maximum sampled Raspberry Pi temperature was 54.8 C.
- Increasing prompt and generation lengths reduced
  throughput on both tested devices.
- KV-cache key quantization reduced measured peak process
  memory on Ubuntu, but reduced prompt-processing throughput.
- The Ubuntu desktop achieved higher inference throughput
  than the Raspberry Pi.

## Limitations

- Only two hardware platforms were evaluated.
- Configuration recommendations depend on stored benchmark
  profiles and are not universally applicable to other devices.
- The 15 MiB safety margin is an empirical adjustment,
  not a guaranteed upper bound on memory consumption.
- Throughput predictions overestimated actual inference
  throughput in some validation experiments.
- The Raspberry Pi reported undervoltage and throttling
  throughout the stability experiment, with sampled CPU
  frequency remaining at approximately 600 MHz.
- Different llama.cpp builds were used across devices.
- Direct electrical power and energy consumption were
  not measured.
- Response quality was not formally evaluated.
- KV-cache quantization was evaluated on Ubuntu only.

## Conclusion

The results demonstrate that small quantized language models
can execute on resource-constrained edge devices.

Hardware-aware configuration selection can help balance
memory constraints and inference performance. However,
device-specific profiling, hardware operating conditions
and independent validation remain important for reliable
deployment.

## Project Status

Implementation and experimental evaluation completed.\n