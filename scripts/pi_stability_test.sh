#!/bin/bash

cd ~/Efficient-ai-edge-llm
mkdir -p results

BENCH="$HOME/llama.cpp/build/bin/llama-bench"
MODEL="$HOME/llama.cpp/models/SmolLM2-135M-Instruct-Q4_K_M.gguf"

RUN="results/pi_stability_$(date +%Y%m%d_%H%M%S)"
mkdir -p "$RUN"

CSV="$RUN/hardware.csv"
LOG="$RUN/benchmark.log"

echo "elapsed_seconds,temp_c,cpu_mhz,available_ram_mib,throttled" > "$CSV"

START=$(date +%s)

monitor() {
    while true; do
        NOW=$(date +%s)
        ELAPSED=$((NOW-START))

        TEMP=$(vcgencmd measure_temp | grep -oE '[0-9]+\.[0-9]+')
        FREQ=$(vcgencmd measure_clock arm | cut -d= -f2)
        MHZ=$((FREQ/1000000))
        RAM=$(free -m | awk '/^Mem:/ {print $7}')
        THROTTLED=$(vcgencmd get_throttled | cut -d= -f2)

        echo "$ELAPSED,$TEMP,$MHZ,$RAM,$THROTTLED" >> "$CSV"

        sleep 5
    done
}

monitor &
MONITOR_PID=$!

trap 'kill "$MONITOR_PID" 2>/dev/null; wait "$MONITOR_PID" 2>/dev/null' EXIT
trap 'exit 130' INT TERM

RUNS=0
FAILED=0

while [ $(($(date +%s)-START)) -lt 300 ]; do

    RUNS=$((RUNS+1))

    echo "=== Benchmark run $RUNS ===" | tee -a "$LOG"

    timeout 120 "$BENCH" \
        -m "$MODEL" \
        -t 4 \
        -p 128 \
        -n 64 \
        -r 1 2>&1 | tee -a "$LOG"

    STATUS=${PIPESTATUS[0]}

    echo "Exit status: $STATUS" | tee -a "$LOG"

    if [ "$STATUS" -ne 0 ]; then
        FAILED=$((FAILED+1))
        break
    fi

done

{
    echo "Total runs: $RUNS"
    echo "Successful runs: $((RUNS-FAILED))"
    echo "Failed runs: $FAILED"
    echo "Elapsed seconds: $(($(date +%s)-START))"
    vcgencmd measure_temp
    vcgencmd get_throttled
    vcgencmd measure_clock arm
} | tee "$RUN/summary.txt"

echo "Results saved in $RUN"
