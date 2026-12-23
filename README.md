# sensor-monitor
Python tool that plots simulated light and temperature data and flags alarm conditions.
Supports configurable thresholds and sample plotting.

## Setup
Install the required plotting library:
```bash
pip install matplotlib
```

## Usage
Run with simulated demo data:
```bash
python sensor_monitor.py
```

## CSV Format
Input CSV files must include these columns:
```
time_s,light,temp_c
```

## Alarm Thresholds
Default thresholds are set at the top of `sensor_monitor.py`:
- `light_limit = 30` - alarm if light (%) falls below this
- `temp_limit = 25` - alarm if temperature (°C) rises above this 
