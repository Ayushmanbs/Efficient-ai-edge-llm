import platform
import os


def detect_hardware():
    architecture = platform.machine()
    cpu_count = os.cpu_count()

    with open("/proc/meminfo") as file:
        memory = file.readlines()

    total_ram = int(memory[0].split()[1]) / 1024

    available_ram = next(
        int(line.split()[1]) / 1024
        for line in memory
        if line.startswith("MemAvailable:")
    )

    return {
        "architecture": architecture,
        "cpu_threads": cpu_count,
        "total_ram_mb": round(total_ram, 2),
        "available_ram_mb": round(available_ram, 2)
    }


if __name__ == "__main__":
    hardware = detect_hardware()

    for key, value in hardware.items():
        print(f"{key}: {value}")
