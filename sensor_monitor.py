"""Sensor monitor: reads light and temperature readings, flags alarms, plots them.

Run:  python sensor_monitor.py               (uses made-up demo data)
      python sensor_monitor.py readings.csv  (columns: time_s,light,temp_c)
"""
import csv
import random
import sys

import matplotlib.pyplot as plt

LIGHT_LIMIT = 30  # alarm if light (%) falls below this
TEMP_LIMIT = 25   # alarm if temperature (C) rises above this


def demo_data(n=60):
    """Make fake readings: light slowly falls, temperature slowly rises."""
    return [(t,
             80 - t + random.uniform(-4, 4),
             20 + t * 0.18 + random.uniform(-0.5, 0.5))
            for t in range(n)]


def load_csv(path):
    with open(path, newline="") as file:
        return [(float(r["time_s"]), float(r["light"]), float(r["temp_c"]))
                for r in csv.DictReader(file)]


def is_alarm(light, temp):
    return light < LIGHT_LIMIT or temp > TEMP_LIMIT


def main():
    data = load_csv(sys.argv[1]) if len(sys.argv) > 1 else demo_data()
    if not data:
        sys.exit("No readings found.")

    times, lights, temps = zip(*data)
    alarms = [t for t, light, temp in data if is_alarm(light, temp)]

    print(f"Readings: {len(data)}")
    print(f"Average temperature: {sum(temps) / len(temps):.1f} C")
    print(f"Alarm readings: {len(alarms)}")
    if alarms:
        print(f"First alarm at {alarms[0]:.0f} s")

    fig, (top, bottom) = plt.subplots(2, 1, sharex=True)
    top.plot(times, lights)
    top.axhline(LIGHT_LIMIT, color="red", linestyle="--")
    top.set_ylabel("Light (%)")
    bottom.plot(times, temps)
    bottom.axhline(TEMP_LIMIT, color="red", linestyle="--")
    bottom.set_ylabel("Temperature (°C)")
    bottom.set_xlabel("Time (s)")
    fig.suptitle("Sensor readings and alarm limits")
    fig.savefig("sensor_plot.png", dpi=150)
    plt.show()


if __name__ == "__main__":
    main()
